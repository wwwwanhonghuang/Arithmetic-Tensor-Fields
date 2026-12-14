"""Rebuild the Round 4 modules in isolation and check public theorem dependencies."""
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
ADVANCED = HERE / "advanced"
MANIFEST = json.loads((ADVANCED / "lake-manifest.json").read_text())
PACKAGES = ADVANCED / ".lake" / "packages"
FLAGS = ["lean", "--trust=0", "-DwarningAsError=true"]
ALLOWED = {"propext", "Classical.choice", "Quot.sound"}


def run(args, cwd, env, *, reject=None):
    result = subprocess.run(args, cwd=cwd, env=env, stdout=subprocess.PIPE,
                            stderr=subprocess.STDOUT, text=True)
    if reject is not None:
        if result.returncode == 1 and reject in result.stdout:
            return
    elif result.returncode == 0:
        return result.stdout.strip()
    raise SystemExit(f"Unexpected exit {result.returncode} for {args}\n{result.stdout}")


def dependencies(modules, env):
    def lake(*args):
        subprocess.run(["lake", *args], cwd=ADVANCED, env=env, check=True, stdout=sys.stderr)

    # Use the committed lock file, and fetch only the transitive imports in this project.
    if any(not (PACKAGES / p["name"]).is_dir() for p in MANIFEST["packages"]):
        lake("env", "lean", "--version")
    for p in MANIFEST["packages"]:
        revision = run(["git", "rev-parse", "HEAD"], PACKAGES / p["name"], env)
        if revision != p["rev"]:
            raise SystemExit(f"Unexpected revision of {p['name']}")
    base = PACKAGES / "mathlib" / ".lake" / "build" / "lib" / "lean"
    if any(not (base / name.replace(".", "/")).with_suffix(".olean").is_file()
           for name in modules):
        lake("exe", "cache", "get", *sorted(modules))
    return run(["lake", "env", "printenv", "LEAN_PATH"], ADVANCED, env)


def declarations(source):
    # Project convention: one named namespace per line and unindented theorem headers.
    names, stack = [], []
    if re.search(r"\b(sorry|admit|axiom|native_decide|sorryAx|ofReduceBool|ofReduceNat)\b", source):
        raise SystemExit("Unexpected proof escape or local axiom")
    for line in source.splitlines():
        if line.startswith("namespace "):
            stack.append(line.split()[1])
        if line.startswith("end "):
            if stack.pop() != line.split()[1]:
                raise SystemExit("Namespace mismatch")
        match = re.match(r"^(?:@\[[^]]+\] )?(?:theorem|lemma) ([\w.']+)", line)
        if match:
            names.append(".".join(stack + [match[1]]))
    if stack:
        raise SystemExit("Unclosed namespace")
    return names


def audit(tmp, modules, names, env):
    file = tmp / "Audit.lean"
    file.write_text("".join(f"import {m}\n" for m in modules) + "set_option format.width 4096\n" +
                    "".join(f"#print axioms {n}\n" for n in names))
    log = run([*FLAGS, file], HERE, env)
    seen, used = set(), set()
    for line in log.splitlines():
        m = re.fullmatch(r"'([^']+)' (?:depends on axioms: \[([^]]*)\]|does not depend on any axioms)", line)
        if not m or m[1] in seen:
            raise SystemExit(f"Unexpected audit output {line!r}")
        seen.add(m[1])
        used.update(a.strip() for a in (m[2] or "").split(",") if a)
    if len(names) != len(seen) or set(names) != seen or not used <= ALLOWED:
        raise SystemExit(f"Incomplete audit or unexpected dependencies {used - ALLOWED}")
    print(f"Checked {len(names)} public theorem dependencies. Union = {', '.join(sorted(used))}.")


def verify(tmp):
    env = dict(os.environ, MATHLIB_NO_CACHE_ON_UPDATE="1")
    env.pop("LEAN_PATH", None)
    if not run(["lean", "--version"], HERE, env).startswith("Lean (version 4.36.0,"):
        raise SystemExit("Use the release in lean-toolchain")
    print("Lean 4.36.0 with trust level 0 and warnings treated as errors.")
    modules = {"P00": HERE / "P00.lean"}
    for folder in [HERE / "ATF", ADVANCED / "ATFProofs"]:
        modules.update({f"{folder.name}.{p.stem}": p for p in sorted(folder.glob("*.lean"))})
    imports = {m: re.findall(r"^import ([\w.]+)", p.read_text(), re.M)
               for m, p in modules.items()}
    math = {i for items in imports.values() for i in items if i.startswith("Mathlib.")}
    path = dependencies(math, env)
    print("Mathlib", next(p["rev"] for p in MANIFEST["packages"] if p["name"] == "mathlib"))
    env["LEAN_PATH"] = str(tmp)
    done, names = [], []
    while len(done) < len(modules):
        ready = [m for m in modules if m not in done and
                 all(i in done or i in math or i == "Std" for i in imports[m])]
        if not ready:
            raise SystemExit("Unknown or cyclic import")
        m = ready[0]
        p = modules[m]
        cwd = ADVANCED if ADVANCED in p.parents else HERE
        if cwd == ADVANCED:
            env["LEAN_PATH"] = os.pathsep.join([str(tmp), path])
        obj = (tmp / m.replace(".", "/")).with_suffix(".olean")
        obj.parent.mkdir(exist_ok=True)
        run([*FLAGS, "-o", obj, p.relative_to(cwd)], cwd, env)
        done.append(m)
        if m != "P00":
            found = declarations(p.read_text())
            if not found:
                raise SystemExit("Empty proof module " + m)
            print(f"{m} ({len(found)})", " ".join(x.split(".")[-1] for x in found), flush=True)
            names.extend(found)
    audit(tmp, done, names, env)
    bad = tmp / "FalseClaim.lean"
    for label, proposition in [
        ("Empty boundary has no assignments", "(indices .empty).length = 0"),
        ("Second decoded return follows in the cycle",
         "(glue natOps Cycle.decode (glue natOps (steps natOps Cycle.shift 2) "
         "Cycle.encode)) (0 : Fin 2) (0 : Fin 2) = 1"),
    ]:
        bad.write_text("import ATF.Return\nopen ATF.P00\nexample : " + proposition + " := by decide\n")
        run([*FLAGS, bad], HERE, env, reject="is false")
        print("Rejected:", label + ".")


if __name__ == "__main__":
    with TemporaryDirectory() as output:
        verify(Path(output))
