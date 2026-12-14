"""Replay the earlier inventory, then check the named Round 7 supplements in the same clean build."""
from argparse import ArgumentParser
import os
from pathlib import Path
import re
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE.parent / "05"))
import replay

prior = replay.prior


def supplement(tmp, use_external, record=False):
    env = dict(os.environ, MATHLIB_NO_CACHE_ON_UPDATE="1")
    paths = {"Review7." + p.stem: p for p in sorted((HERE / "Review7").glob("*.lean"))}
    env.pop("LEAN_PATH", None)
    math = {mod for f in paths.values() for mod in re.findall(r"^import (Mathlib\.[\w.]+)", f.read_text(), re.M)}
    env["LEAN_PATH"] = os.pathsep.join([str(tmp), prior.dependencies(math, env)])
    (tmp / "Review7").mkdir(exist_ok=True)
    names = []
    for mod, file in paths.items():
        obj = (tmp / mod.replace(".", "/")).with_suffix(".olean")
        names.extend(prior.declarations(file.read_text()))
        prior.run([*prior.FLAGS, "-o", obj, file.relative_to(HERE)], HERE, env)
    replay.require(len(set(names)) == len(names) == 16, "Review theorem count")
    prior.audit(tmp, paths, names, env)
    probe = tmp / "ReviewStatements.lean"
    probe.write_text("".join(f"import {m}\n" for m in paths) +
                     "set_option format.width 110\n" + "".join(f"#check @{n}\n" for n in names))
    observed = prior.run([*prior.FLAGS, probe], HERE, env) + "\n"
    if record:
        (HERE / "Statements.txt").write_text(observed)
    replay.snapshot(HERE / "Statements.txt", observed)
    print("Round 7 matched all 16 named Lean statements.", flush=True)
    if use_external:
        data = replay.export(tmp, env, paths, names, "review.ndjson")
        count = replay.check_export(tmp, env, data, names)
        print(f"Lean and Nanoda accepted all 16 Round 7 names. {count} declarations including dependencies.")


if __name__ == "__main__":
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("--external", action="store_true", help="replay proof terms in Lean and Nanoda")
    cli.add_argument("--record", action="store_true", help="regenerate only the new statement snapshot")
    args = cli.parse_args()
    with TemporaryDirectory() as scratch:
        tmp = Path(scratch).resolve()
        replay.check(tmp, args.external)
        supplement(tmp, args.external, args.record)
