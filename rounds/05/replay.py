"""Replay the registered proofs, inspect Lean's environment, optionally export all public theorems."""
from argparse import ArgumentParser
import contextlib
import csv
from difflib import unified_diff
import io
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OLD = HERE.parent / "04"
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / "lean"))
import check_proofs as prior


def require(test, msg):
    if not test:
        raise SystemExit(msg)


def snapshot(path, actual):
    expected = path.read_text()
    if actual != expected:
        changes = unified_diff(expected.splitlines(True), actual.splitlines(True),
                               fromfile=path.name, tofile="observed")
        raise SystemExit("".join(changes)[:3500])


def modules():
    ret = {"P00": ROOT / "lean/P00.lean"}
    for folder in (ROOT / "lean/ATF", ROOT / "lean/advanced/ATFProofs", HERE / "Audit5"):
        ret.update({folder.name + "." + p.stem: p for p in sorted(folder.glob("*.lean"))})
    return ret


def inventory(tmp, env, paths):
    imports = "".join(f"import {m}\n" for m in paths)
    wanted = ", ".join(chr(96) + m for m in paths)
    probe = tmp / "Inventory.lean"
    probe.write_text("import Lean\n" + imports + """
open Lean
run_cmd do
  let env ← getEnv
  let keep : List Name := [""" + wanted + """]
  for mod in env.header.moduleNames, data in env.header.moduleData do
    if mod ∈ keep then
      for c in data.constants do
        if c.isTheorem && !isPrivateName c.name && !c.name.isInternal then
          IO.println s!"{mod} {c.name}"
""")
    raw = prior.run([*prior.FLAGS, probe], HERE, env)
    objects = {}
    for line in raw.splitlines():
        mod, name = line.split()
        require(mod in paths and name not in objects, line)
        objects[name] = mod
    with (OLD / "ProofIndex.csv").open() as f:
        indexed = {r["lean_name"]: ROOT / r["source"] for r in csv.DictReader(f)}
    require(len(indexed) == 147, "Round 4 index size changed")
    names = {"ATF.P00.natLaws": paths["P00"], **indexed}
    for mod, file in paths.items():
        if mod.startswith("Audit5."):
            for n in prior.declarations(file.read_text()):
                require(n not in names, n)
                names[n] = file
    for name, path in names.items():
        require(name in objects and paths[objects[name]] == path, "Missing or moved " + name)
    extra = sorted(set(objects) - set(names))
    snapshot(HERE / "Generated.txt", "".join(f"{n}\n" for n in extra))
    print(f"Environment matched {len(names)} named and {len(extra)} generated/structure theorems.")
    prior.audit(tmp, paths, sorted(objects), env)
    probe.write_text(imports + "set_option format.width 110\n" +
                     "".join(f'#check @{n}\n' for n in names))
    statements = prior.run([*prior.FLAGS, probe], HERE, env)
    snapshot(HERE / "Statements.txt", statements + "\n")
    print("Named theorem types matched Statements.txt.", flush=True)
    return sorted(objects)


def export(tmp, env, mods, names, filename):
    dest = tmp / filename
    with dest.open("wb") as out:
        subprocess.run(["leanexport", *mods, "--", *names], cwd=tmp, env=env, stdout=out, check=True)
    require(dest.stat().st_size > 0, "Empty export")
    return dest


def check_export(tmp, env, path, names, invalid=False):
    cfg = tmp / "nanoda.json"
    cfg.write_text(json.dumps({
        "pp_declars": names, "pp_to_stdout": True, "use_stdin": True,
        "permitted_axioms": sorted(prior.ALLOWED), "unpermitted_axiom_hard_error": True,
        "nat_extension": True, "string_extension": True, "print_success_message": True,
    }))
    lean = subprocess.run(["leanchecker", "--from-export", path], cwd=tmp, env=env,
                          text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    with path.open("rb") as data:
        rust = subprocess.run(["nanoda_bin", cfg], cwd=tmp, env=env, stdin=data,
                              text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    if invalid:
        require(lean.returncode != 0 and "declaration type mismatch" in lean.stdout, lean.stdout)
        require(rust.returncode != 0 and "self.def_eq(u, v)" in rust.stdout, rust.stdout[-500:])
        return
    require(lean.returncode == 0 and "accepts the solution" in lean.stdout, lean.stdout[-500:])
    ok = re.search(r"Checked (\d+) declarations with no errors", rust.stdout)
    require(rust.returncode == 0 and ok, rust.stdout[-500:])
    found = [n.split(".{")[0] for n in re.findall(r"^theorem (\S+)", rust.stdout, re.M)]
    require(sorted(found) == sorted(names), "Nanoda theorem inventory differs")
    return int(ok[1])


def external(tmp, env, paths, names):
    control = tmp / "Control.lean"
    control.write_text("theorem atfAuditControl : True := True.intro\n")
    prior.run([*prior.FLAGS, "-o", "Control.olean", control.name], tmp, env)
    selected = ["atfAuditControl"]
    valid = export(tmp, env, ["Control"], selected, "valid.ndjson")
    check_export(tmp, env, valid, selected)
    lines = valid.read_text().splitlines(True)
    entry = json.loads(lines[-1])
    entry["thm"]["value"] = entry["thm"]["type"]
    invalid = tmp / "invalid.ndjson"
    invalid.write_text("".join(lines[:-1]) + json.dumps(entry) + "\n")
    check_export(tmp, env, invalid, selected, invalid=True)
    print("Both checkers accepted the control and rejected its replacement proof term.", flush=True)
    data = export(tmp, env, paths, names, "proofs.ndjson")
    count = check_export(tmp, env, data, names)
    require(count == 29627, f"Export dependency count changed to {count}")
    print(f"Lean and Nanoda accepted {len(names)} selected theorems. {count} declarations with dependencies.")


def check(tmp, use_external):
    log = io.StringIO()
    with contextlib.redirect_stdout(log):
        prior.verify(tmp)
    snapshot(OLD / "Checks.txt", log.getvalue())
    print(log.getvalue(), end="", flush=True)
    env = dict(os.environ, MATHLIB_NO_CACHE_ON_UPDATE="1")
    env.pop("LEAN_PATH", None)
    paths = modules()
    math = {i for p in paths.values() for i in re.findall(r"^import (Mathlib\.[\w.]+)", p.read_text(), re.M)}
    env["LEAN_PATH"] = os.pathsep.join([str(tmp), prior.dependencies(math, env)])
    (tmp / "Audit5").mkdir()
    for mod, file in paths.items():
        if mod.startswith("Audit5."):
            obj = (tmp / mod.replace(".", "/")).with_suffix(".olean")
            prior.run([*prior.FLAGS, "-o", obj, file.relative_to(HERE)], HERE, env)
    public = inventory(tmp, env, paths)
    if use_external:
        external(tmp, env, paths, public)


if __name__ == "__main__":
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("--external", action="store_true", help="recheck exported terms in Lean and Nanoda")
    args = cli.parse_args()
    with TemporaryDirectory() as scratch:
        check(Path(scratch).resolve(), args.external)
