"""Regenerate the integrated mathematical review with Pandoc and XeLaTeX."""
from pathlib import Path
import re
import os
import subprocess as sp

ROOT = Path(__file__).resolve().parent
OUT = ROOT.parents[1] / "build" / "round03"
REPO = "https://github.com/wwwwanhonghuang/Arithmetic-Tensor-Fields/blob/main/"
NOTES = [
    ("A", "P00", "Common Formal Obligations", "foundations/Obligations.md"),
    ("B", "Paper I", "Partial Gauge Boundaries and Geometric Cost", "tensor/BoundaryRows.md"),
    ("C", "Papers II and IV", "Shared Randomness and Coefficient Precision", "physics/physics.md"),
    ("D", "Papers III and IV", "Full Return and Compatible Refinements", "refine/refinement.md"),
    ("E", "Paper III", "Observation Horizon and Repeated Refinement", "reuse/Horizon.md"),
    ("F", "Papers III and IV", "Compatible Rational Refinements and Continuous Time", "refine/ContinuousTime.md"),
    ("G", "Papers V and VI", "Connected Diagrams and Discrete Subdivisions", "spin/V_VI.md"),
    ("H", "Papers VII and VIII", "Reconstruction from Boundary Observations", "inverse/reconstruction.md"),
    ("I", "Paper IX", "Derivation Multiplicity and Arithmetic Precision", "language/Language.md"),
]


def section(code, subject, title, path):
    src = ROOT / path
    md = src.read_text(encoding="utf-8").split("\n", 1)[1]
    def link(match):
        p = (src.parent / match[1]).resolve()
        assert p.is_file(), p
        return "](" + REPO + p.relative_to(ROOT.parents[1]).as_posix() + ")"
    md = re.sub(r"\]\((?!https?://)([^)\s]+)\)", link, md)
    md = md.replace(r"\mathbf1",r"\mathbf{1}")
    md = md.replace("∎", r"$\mdlgwhtsquare$")
    out = sp.check_output(["pandoc", "-f", "markdown-raw_tex", "-t", "latex",
                           "--wrap=none"], input=md, text=True)
    out = re.sub(r"\\label\{[^}]*\}", "", out)
    # Section-specific equation numbers keep references local to each research note.
    i = 0

    def equation(match):
        nonlocal i
        i += 1
        formula = re.sub(r"\\tag\{[^}]*\}", "", match[1]).strip()
        tag = "IX." if code == "I" else ("" if code in "EF" else code + ".")
        return "\\begin{equation}\n" + formula + "\n\\tag{" + tag + str(i) + "}\n\\end{equation}"

    out = re.sub(r"\\\[(.*?)\\\]", equation, out, flags=re.S)
    out = out.replace(r"\begin{longtable}",r"\begingroup\small\begin{longtable}")
    out = out.replace(r"\end{longtable}",r"\end{longtable}\endgroup")
    if code == "D":
        for old, new in [("0.2727", "0.51"), ("0.3636", "0.245")]:
            out = out.replace(old, new)
    leading = dict(A="1.18", B="1.12", C="0.946", D="1.11", E="1.12", F="1.047", G="1.018", H="1.056", I="1.033")
    return "\\unit{" + code + "}{" + subject + "}{" + title + "}{" + leading[code] + "}\n" + out


def main():
    OUT.mkdir(exist_ok=True, parents=True)
    intro = (ROOT / "Review.tex").read_text(encoding="utf-8")
    body = "\n".join(section(*entry) for entry in NOTES)
    (OUT / "Round_3.tex").write_text(intro + "\n" + body + "\n\\end{document}\n", encoding="utf-8")
    env = dict(os.environ, SOURCE_DATE_EPOCH="1797206400", FORCE_SOURCE_DATE="1")
    for rep in [1, 2]:
        result = sp.run(["xelatex", "-no-shell-escape", "-halt-on-error", "-interaction=nonstopmode",
                         "Round_3.tex"], cwd=OUT, env=env, text=True, stdout=sp.PIPE,
                        stderr=sp.STDOUT)
        (OUT / f"pass-{rep}.log").write_text(result.stdout, encoding="utf-8")
        if result.returncode:
            raise SystemExit(result.stdout[-1400:])
    log = (OUT / "Round_3.log").read_text(encoding="utf-8")
    for line in log.splitlines():
        if any(word in line for word in ("Overfull", "Missing character", "undefined references")):
            print(line)
    print(OUT / "Round_3.pdf")


if __name__ == "__main__":
    main()
