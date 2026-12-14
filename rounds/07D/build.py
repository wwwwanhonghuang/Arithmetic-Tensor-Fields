"""Render the Round 7D research review with Pandoc 3 and XeLaTeX."""
from pathlib import Path
import argparse
import csv
import posixpath
import re
import shutil
import subprocess

HERE = Path(__file__).resolve().parent
OUT = HERE.parents[1] / "build/round07D"
BASE = "https://github.com/wwwwanhonghuang/Arithmetic-Tensor-Fields/blob/main/"
NOTES = [
    ("d_foundation", "Papers I and III", "State Costs", "State Costs Under a Change of Observation", "readout_test"),
    ("d_rank", "Papers I and V", "The Projected Vertex", "Tensor Geometry and the Projected Vertex", "rank_test"),
    ("d_gravity", "Papers V and VI", "Finite Group Fields", "Finite Group Fields and Spacetime Claims", "mixture_test"),
    ("d_quantum", "Papers V and VI", "Quantum Reconstruction", "Quantum Probes Under a Fixed Position Law", "probe_test"),
    ("d_language", "Paper IX", "Periodic Interpretation", "Periodic Interpretation and Output Size", "height_test"),
    ("tree_experiment", "Paper IX", "Ordered Trees", "Attachment and Arithmetic Width in Trees", "tree_experiment"),
    ("d_attachment", "Paper IX", "Indexed Interpretation", "Generating Histories and Interpreting Attachments", "attachment"),
]


def convert(number, name, group, tag, title, script):
    md = (HERE/f"{name}.md").read_text().split("\n",1)[1]
    md = re.sub(r"^## \d+\. ", "## ", md, flags=re.M)
    def fix(m):
        target=m[1]
        if "://" not in target and not target.endswith((".md",".py",".tex",".pdf",".csv",".txt",".lean")):
            return m[0]
        if "://" not in target:
            local=posixpath.normpath("rounds/07D/"+target)
            assert (HERE.parents[1]/local.split("#")[0]).is_file(), local
            target=BASE+local
        return "]("+target+")"
    md=re.sub(r"\]\(([^()\n ]+)\)",fix,md)
    part=subprocess.check_output(["pandoc","-f","markdown+tex_math_dollars-raw_tex-smart","-t",
                                  "latex","--wrap=none"],text=True,input=md)
    assert r"\$" not in part and r"\textbackslash" not in part, (name,[a[:210] for a in part.splitlines() if r"\$" in a or "textbackslash" in a])
    assert md.count("$$")==2*part.count(r"\[")
    part=part.replace(r"\[",r"\begin{equation}").replace(r"\]",r"\end{equation}")
    part=part.replace(r"\subsection{",r"\section{").replace(r"\subsubsection{",r"\subsection{")
    part=part.replace(r"\begin{longtable}",r"\begingroup\small\begin{longtable}").replace(
        r"\end{longtable}",r"\end{longtable}\endgroup")
    if name in ("tree_experiment", "d_attachment"):
        fmt = "lrrrrrrrr" if name == "tree_experiment" else "rrrrrrr"
        part = re.sub(r"(\\begin\{longtable\}\[\]\{@\{\})\n.*?@\{\}\}",
                      lambda m: m[1] + fmt + "@{}}", part, flags=re.S)
        part = re.sub(r"\\begin\{minipage\}\[b\]\{\\linewidth\}\\ragged(?:left|right)\n(.*?)\n\\end\{minipage\}",
                      lambda m: m[1], part, flags=re.S)
        part = part.replace(r"\begingroup\small\begin{longtable}",
                            r"\begingroup\small\setlength{\tabcolsep}{4pt}\begin{longtable}")
    for heading in ("A corpus test for a later study", "Exact local ranks and the upper bound",
                    "A matched test of the interpreters"):
        part = part.replace(r"\section{" + heading, r"\newpage\section{" + heading)
    part = part.replace(r"\textbf{Stochastic competitors.}", r"\newpage\textbf{Stochastic competitors.}")
    return rf"\startnote{{{number}}}{{{group}}}{{{tag}}}{{{title}}}{{{name}}}{{{script}}}"+"\n"+part


def sources():
    items = [r"""\clearpage\bookmarksetup{startatroot}\pdfbookmark[0]{References and locators}{refs}
\renewcommand{\shortname}{7D\quad/\quad References}
{\sffamily\bfseries\small REFERENCES\hfill SOURCES AND LOCATORS}\par\smallskip\hrule\medskip
\small\raggedright
Titles link to source texts or publication records. Keys correspond to the \href{\repo/blob/main/rounds/07D/Sources.csv}{source register}. A work can appear under multiple keys when it supports different arguments.
\par\medskip"""]
    groups = dict(FA="State spaces and traces", RA="Geometry and rank", GR="Group fields and refinement",
                  QU="Quantum measurements", LA="Automata and heights", AX="Linguistic interpretation and codes")
    with (HERE / "Sources.csv").open() as f:
        for row in csv.DictReader(f):
            key = row["key"]
            if key.endswith("01"):
                items.append(r"\Needspace{6\baselineskip}\medskip{\sffamily\bfseries " +
                             groups[key[:2]] + r"}\par\nopagebreak")
            def safe(field):
                return re.sub(r"([#$%&_{}])", r"\\\1", row[field])
            items.append(r"\noindent\begin{minipage}{\linewidth}\raggedright\hangindent=3.4em " +
                         rf"\makebox[3.4em][l]{{\sffamily\bfseries {key}}}{safe('authors')} ({safe('year')}). " +
                         rf"\href{{{row['url']}}}{{\emph{{{safe('title')}}}}}. " +
                         safe('locator').rstrip('.') + r".\end{minipage}\par")
    return "\n".join(items) + "\n" + r"\end{document}" + "\n"


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--install",action="store_true")
    args=parser.parse_args()
    OUT.mkdir(exist_ok=True,parents=True)
    source=(HERE.parent/"06/tex/format.tex").read_text()
    source+="\n"+(HERE/"opening.tex").read_text()
    source+="\n".join(convert(i,*note) for i,note in enumerate(NOTES,1))
    source+="\n"+(HERE/"closing.tex").read_text()
    source+=sources()
    (OUT/"Round_7D.tex").write_text(source)
    for i in range(4):
        r=subprocess.run(["xelatex","-no-shell-escape","-halt-on-error","-interaction=nonstopmode",
                          "Round_7D.tex"],cwd=OUT,text=True,stdout=subprocess.PIPE,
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
        shutil.copyfile(OUT/"Round_7D.pdf", HERE/"Round_7D.pdf")


if __name__ == "__main__":
    main()
