"""Render the Round 7B mathematical dossier with Pandoc 3 and XeLaTeX."""
from pathlib import Path
import argparse
import posixpath
import re
import shutil
import subprocess

HERE = Path(__file__).resolve().parent
OUT = HERE.parents[1] / "build/round07B"
BASE = "https://github.com/wwwwanhonghuang/Arithmetic-Tensor-Fields/blob/main/"
NOTES = [
    ("realization","Paper I", "Compatible Realizations","Free State Dimensions across Precisions"),
    ("closure","Papers I and III", "Open and Closed Tests","The Cost of Closing a Line"),
    ("rank","Papers I and V","Binary Tensor Rank","The Projected Tetrahedral Vertex"),
    ("rank_audit","Papers I and V","Verification of Rank Bounds","The Price of Separate Flow Pairs"),
    ("complexes","Papers V and VI","Face Refinement","Face Refinement and Closed Strands"),
    ("graphs","Papers V and VI","Connected Diagrams","Line Subdivision in Connected Wick Diagrams"),
    ("quantum","Papers V and VI","Quantum Measurements","Quantum Operations for a Fixed Position Law"),
    ("language","Paper IX","Language and Interpretation","Recursive Counts and Periodic Interpretation"),
]


def convert(number, name, group, tag, title):
    md = (HERE/f"7b_{name}.md").read_text().split("\n",1)[1]
    md = re.sub(r"^## \d+\. ", "## ", md, flags=re.M)
    def fix(m):
        target=m[1]
        if "://" not in target and not target.endswith((".md",".py",".tex",".pdf")):
            return m[0]
        if "://" not in target:
            local=posixpath.normpath("rounds/07B/"+target)
            assert (HERE.parents[1]/local.split("#")[0]).is_file(), local
            target=BASE+local
        return "]("+target+")"
    md=re.sub(r"\]\(([^()\n ]+)\)",fix,md)
    # Replace explicit tags in the channel note with the corresponding local automatic numbers.
    mapping={m[1]:i for i,eq in enumerate(re.findall(r"\$\$(.*?)\$\$",md,re.S),1)
             if (m:=re.search(r"\\tag\{(\d)\}",eq))}
    if mapping:
        md=re.sub(r"\s*\\tag\{\d\}", "", md)
        md=re.sub(r"(?<=\s)\(([1-6])\)",lambda x:f"({number}.{mapping[x[1]]})",md)
    part=subprocess.check_output(["pandoc","-f","markdown+tex_math_dollars-raw_tex-smart","-t",
                                  "latex","--wrap=none"],text=True,input=md)
    assert r"\$" not in part and r"\textbackslash" not in part, (name,[a[:210] for a in part.splitlines() if r"\$" in a or "textbackslash" in a])
    assert md.count("$$")==2*part.count(r"\[")
    part=part.replace(r"\[",r"\begin{equation}").replace(r"\]",r"\end{equation}")
    part=part.replace(r"\subsection{",r"\section{").replace(r"\subsubsection{",r"\subsection{")
    part=part.replace(r"\begin{longtable}",r"\begingroup\small\begin{longtable}").replace(
        r"\end{longtable}",r"\end{longtable}\endgroup")
    return rf"\startnote{{{number}}}{{{group}}}{{{tag}}}{{{title}}}{{7b_{name}}}"+"\n"+part


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--install",action="store_true")
    args=parser.parse_args()
    OUT.mkdir(exist_ok=True,parents=True)
    source=(HERE.parent/"06/tex/format.tex").read_text()
    source+="\n"+(HERE/"opening.tex").read_text()
    source+="\n".join(convert(i,*note) for i,note in enumerate(NOTES,1))
    source+="\n"+(HERE/"closing.tex").read_text()
    (OUT/"Round_7B.tex").write_text(source)
    for i in range(4):
        r=subprocess.run(["xelatex","-no-shell-escape","-halt-on-error","-interaction=nonstopmode",
                          "Round_7B.tex"],cwd=OUT,text=True,stdout=subprocess.PIPE,
                         stderr=subprocess.STDOUT)
        if r.returncode:
            raise SystemExit(r.stdout[-1950:])
        if i and "rerun" not in r.stdout.lower():
            break
    issues=[l for l in r.stdout.splitlines() if any(s in l for s in
            ["Overfull","Underfull","Warning","Missing character"])]
    print(*issues,sep="\n")
    print(re.search(r"Output written on .*? \(\d+ pages?\)",r.stdout.replace("\n"," "))[0])
    if args.install:
        if issues:
            raise SystemExit("Inspect the layout before installing")
        shutil.copyfile(OUT/"Round_7B.pdf", HERE/"Round_7B.pdf")


if __name__ == "__main__":
    main()
