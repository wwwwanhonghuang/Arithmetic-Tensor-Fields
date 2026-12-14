"""Rebuild and inventory the 7A, 7B and 7C supplements in a clean directory."""
from argparse import ArgumentParser
import csv
import io
import os
from pathlib import Path
import re
import shutil
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE.parent / "05"))
import replay
from replay import prior, require


def inventory(tmp, files, env, names):
    imports = "".join(f"import {mod}\n" for mod in files)
    wanted = ", ".join(chr(96) + mod for mod in files)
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
    objects = {}
    for line in prior.run([*prior.FLAGS, probe], tmp, env).splitlines():
        mod, name = line.split()
        require(mod in files and name not in objects, "Unexpected inventory row " + line)
        objects[name] = mod
    for name, mod in names.items():
        require(objects.get(name) == mod, "Missing theorem or module mismatch " + name)
    return objects


def check(tmp, external, record):
    env = dict(os.environ, MATHLIB_NO_CACHE_ON_UPDATE="1")
    env.pop("LEAN_PATH", None)
    require(prior.run(["lean", "--version"], HERE, env).startswith("Lean (version 4.36.0,"),
            "Use the release in lean-toolchain")
    files = {"Review7C.Controls": HERE.parent / "07A/Controls.lean",
             "Review7C.Closure": HERE.parent / "07B/Closure.lean"}
    for f in sorted((HERE / "Review7C").glob("*.lean")):
        mod = "Review7C." + f.stem
        require(mod not in files, "Duplicate source " + mod)
        files[mod] = f
    imports = {m: re.findall(r"^import ([\w.]+)", p.read_text(), re.M) for m, p in files.items()}
    math = {i for items in imports.values() for i in items if i.startswith("Mathlib.")}
    env["LEAN_PATH"] = os.pathsep.join([str(tmp), prior.dependencies(math, env)]) if math else str(tmp)
    (tmp / "Review7C").mkdir()
    done, names = [], {}
    while len(done) < len(files):
        ready = [m for m in files if m not in done and
                 all(i in done or i in math or i == "Std" for i in imports[m])]
        require(ready, "Unknown or cyclic import")
        mod = ready[0]
        src = Path(mod.replace(".", "/") + ".lean")
        shutil.copyfile(files[mod], tmp / src)
        found = prior.declarations((tmp / src).read_text())
        require(found, "Empty proof module " + mod)
        for name in found:
            require(name not in names, "Duplicate theorem " + name)
            names[name] = mod
        prior.run([*prior.FLAGS, "-o", src.with_suffix(".olean"), src], tmp, env)
        done.append(mod)
        print(f"{mod} compiled, {len(found)} named theorems.", flush=True)
    old = sum(1 for m in names.values() if m in {"Review7C.Controls", "Review7C.Closure"})
    require(old == 11, "Controls changed")
    objects = inventory(tmp, files, env, names)
    public = sorted(objects)
    prior.audit(tmp, files, public, env)
    index = io.StringIO()
    writer = csv.writer(index, lineterminator="\n")
    writer.writerow(("source", "kind", "theorem"))
    for n in public:
        writer.writerow((files[objects[n]].relative_to(HERE.parent), "named" if n in names else "generated", n))
    probe = tmp / "Statements.lean"
    probe.write_text("".join(f"import {m}\n" for m in files) + "set_option format.width 110\n" +
                     "".join(f"#check @{n}\n" for n in names))
    observed = prior.run([*prior.FLAGS, probe], tmp, env) + "\n"
    for file, data in [("ProofIndex.csv", index.getvalue()), ("Statements.txt", observed)]:
        if record:
            (HERE / file).write_text(data)
        replay.snapshot(HERE / file, data)
    print(f"Round 7C matched {len(names)-old} new names, {old} earlier names "
          f"and {len(public)-len(names)} generated theorems.", flush=True)
    bad = tmp / "FalseClaim.lean"
    for module, label, claim in [
        ("Windows", "The first derivative test can be dropped",
         "(2 : Int) ∣ traceCoeff 1 (fun _ => 1) (fun _ => 0) 1"),
        ("Graphs", "Five normalized bits for the constant line at doubling",
         "32 ∣ cross (sixth 1 0 (fun _ _ _ => 0)) (sixth 0 0 (fun _ _ _ => 0)) 17 23"),
    ]:
        bad.write_text(f"import Review7C.{module}\nopen ATF.Round7C.{module}\n"
                       f"set_option maxRecDepth 4096\nexample : {claim} := by decide +kernel\n")
        prior.run([*prior.FLAGS, bad], tmp, env, reject="is false")
        print("Rejected:", label + ".", flush=True)
    if external:
        data = replay.export(tmp, env, files, public, "round7c.ndjson")
        count = replay.check_export(tmp, env, data, public)
        print(f"Lean and Nanoda accepted {len(public)} public theorems, "
              f"{count} declarations including dependencies.", flush=True)


if __name__ == "__main__":
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("--external", action="store_true", help="also replay in Lean and Nanoda")
    cli.add_argument("--record", action="store_true", help="refresh inventory and statements for review")
    args = cli.parse_args()
    with TemporaryDirectory() as scratch:
        check(Path(scratch).resolve(), args.external, args.record)
