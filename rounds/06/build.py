"""Build a book and nine self-contained papers. Run from any working directory."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
from pathlib import Path
import re
import shutil
import subprocess

HERE = Path(__file__).resolve().parent
OUT = HERE.parents[1] / "build/round06"
TEX = HERE / "tex"
PARTS = "I II III IV V VI VII VIII IX".split()
FOCUSED = "II III IV VI VII VIII".split()
BOOK = "Arithmetic_Tensor_Fields_and_Quantum_Spacetime"
TITLE = "Arithmetic Tensor Fields and Quantum Spacetime"
with (HERE.parent / "01/Sources.csv").open(encoding="utf-8-sig") as file:
    WORKS = {r["Key"]: (r["Authors"], r["Title"], r["Source"], r["Year"], r["URL"])
             for r in csv.DictReader(file)}
WORKS["ForneyGraphs"] = ("G. David Forney Jr.", *WORKS["ForneyGraphs"][1:])
WORKS["HuangGFT"] = (*WORKS["HuangGFT"][:-1], "https://philarchive.org/rec/HUATGF")
WORKS.update({
    "CommonInfo": ("Gowtham Ramani Kumar, Cheuk Ting Li, Abbas El Gamal", "Exact Common Information", "arXiv 1402.0062", "2014", "https://arxiv.org/abs/1402.0062"),
    "LatentRank": ("Elizabeth S. Allman, John A. Rhodes, Bernd Sturmfels, Piotr Zwiernik", "Tensors of Nonnegative Rank Two", "arXiv 1305.0539", "2013", "https://arxiv.org/abs/1305.0539"),
    "Banos": ("Hector Baños, Nathaniel Bushek, Ruth Davidson, Elizabeth Gross, Pamela E. Harris, Robert Krone, Colby Long, Allen Stewart, Robert Walker", "Dimensions of Group-based Phylogenetic Mixtures", "arXiv 1711.08686", "2017", "https://arxiv.org/abs/1711.08686"),
    "Cover": ("Béla Bollobás, Svante Janson, Oliver Riordan", "On covering by translates of a set", "arXiv 0910.3815", "2009", "https://arxiv.org/abs/0910.3815"),
    "Quant": ("Georg Böcherer, Bernhard C. Geiger", "Optimal Quantization for Distribution Synthesis", "arXiv 1307.6843", "2013", "https://arxiv.org/abs/1307.6843"),
    "Dilation": ("Jeremy Levick, Robert T. W. Martin", "Matrix N-dilations of quantum channels", "arXiv 1808.04677", "2018", "https://arxiv.org/abs/1808.04677"),
    "Inductive": ("Lauritz van Luijk, Alexander Stottmeister, Reinhard F. Werner", "Convergence of Dynamics on Inductive Systems of Banach Spaces", "arXiv 2306.16063", "2023", "https://arxiv.org/abs/2306.16063"),
    "Strands": ("Joseph Ben Geloun, Thomas Krajewski, Jacques Magnen, Vincent Rivasseau", "Linearized Group Field Theory and Power Counting Theorems", "arXiv 1002.3592", "2010", "https://arxiv.org/abs/1002.3592"),
    "Khare": ("Apoorva Khare", "Vector spaces as unions of proper subspaces", "arXiv 0803.2746", "2008", "https://arxiv.org/abs/0803.2746"),
    "Blocking": ("A. E. Brouwer, A. Schrijver", "The blocking number of an affine space", "Journal of Combinatorial Theory A 24", "1978", "https://doi.org/10.1016/0097-3165(78)90013-4"),
    "Tao": ("Terence Tao", "A symmetric formulation of the Croot-Lev-Pach-Ellenberg-Gijswijt capset bound", "What’s New, Lemma 1", "2016", "https://terrytao.wordpress.com/2016/05/18/a-symmetric-formulation-of-the-croot-lev-pach-ellenberg-gijswijt-capset-bound/"),
    "Behrend": ("Felix A. Behrend", "On Sets of Integers Which Contain No Three Terms in Arithmetical Progression", "PNAS 32", "1946", "https://doi.org/10.1073/pnas.32.12.331"),
    "Triangles": ("W. T. Gowers, Barnabás Janzer", "Generalizations of the Ruzsa-Szemerédi and rainbow Turán problems for cliques", "arXiv 2003.02754", "2020", "https://arxiv.org/abs/2003.02754"),
})


def escape(s):
    return re.sub(r"([#%&_$])", r"\\\1", s)


def bibliography(source, isbook):
    keys = list(dict.fromkeys(k.strip() for group in re.findall(r"\\cite\{([^}]+)\}", source)
                              for k in group.split(",")))
    out = [r"\Needspace{27\baselineskip}\begingroup" if len(keys) >= 10 else
           r"\Needspace{8\baselineskip}\begingroup",
           r"\normalsize" if isbook else r"\small",
           r"\begin{thebibliography}{99}\interlinepenalty=10000\setlength\parskip{1pt}",
           r"\setlength\itemsep{8pt}" if isbook else r"\setlength\itemsep{3pt}"]
    for key in keys:
        author, title, venue, year, url = WORKS[key]
        out += [rf"\bibitem{{{key}}} {escape(author).rstrip('.')}. "
                rf"\href{{{url}}}{{\textit{{{escape(title)}}}}}. {escape(venue)} ({year})."]
    return "\n".join(out + [r"\end{thebibliography}\endgroup"])


def appendix(name):
    text = (TEX / "appendices" / (name + "_appendix.tex")).read_text()
    return rf"""
\clearpage\renewcommand{{\partid}}{{{name}.A}}
\renewcommand{{\shortname}}{{{name}\quad/\quad Technical appendix}}
\setcounter{{section}}{{0}}\setcounter{{theorem}}{{0}}\setcounter{{equation}}{{0}}
\setcounter{{figure}}{{0}}\setcounter{{table}}{{0}}
\renewcommand{{\thesection}}{{{name}.A\arabic{{section}}}}
\bookmarksetup{{startatroot}}\pdfbookmark[0]{{Technical appendix to Paper {name}}}{{app{name}}}
\label{{app{name}}}
{{\sffamily\small\bfseries PAPER {name}\hfill TECHNICAL APPENDIX}}\par
\vspace{{2pt}}\hrule\smallskip
""" + text


def render(part, install=False):
    isbook = part == "book"
    parts = PARTS[:-1] if isbook else [part]
    job = BOOK if isbook else f"Paper_{part}"
    directory = OUT / job
    directory.mkdir(exist_ok=True, parents=True)
    body = (TEX / "opening.tex").read_text() if isbook else ""
    for name in parts:
        body += "\n" + (TEX / f"{name}.tex").read_text() + "\n"
    if isbook:
        body += (TEX / "closing.tex").read_text()
    else:
        body += r"\notice"
    title = TITLE if isbook else re.search(r"\\startstudy\{[IVX]+\}\{[^}]+\}\{([^}]+)\}", body)[1]
    supplement = "".join(appendix(n) for n in parts if n in FOCUSED)
    source = "\n".join([(TEX / "format.tex").read_text(),
                        "" if isbook else r"\def\ATFsingle{1}",
                        rf"\hypersetup{{pdftitle={{{title}}}}}", r"\begin{document}",
                        body, bibliography(body + supplement, isbook), supplement, r"\end{document}"])
    (directory / f"{job}.tex").write_text(source)
    for passes in range(4):
        run = subprocess.run(["xelatex", "-no-shell-escape", "-halt-on-error", "-interaction=nonstopmode",
                              f"{job}.tex"], cwd=directory, text=True, stdout=subprocess.PIPE,
                             stderr=subprocess.STDOUT)
        if run.returncode:
            raise SystemExit(job + "\n" + run.stdout[-1300:])
        if passes and "Rerun" not in run.stdout and "rerun" not in run.stdout:
            break
    issues = [l for l in run.stdout.splitlines()
              if any(w in l for w in ["Overfull", "Warning", "Missing character", "Underfull"])]
    print(job, re.search(r"Output written on .*?\((\d+) page", run.stdout.replace("\n", " "))[1],
          "pages", *issues, sep=" | ", flush=True)
    if install:
        if issues:
            raise SystemExit("Review layout warnings before updating PDFs")
        dest = HERE if isbook or part == "IX" else HERE / "papers"
        dest.mkdir(exist_ok=True)
        shutil.copyfile(directory / (job + ".pdf"), dest / (job + ".pdf"))


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("parts", nargs="*", help="book or I through IX, default all")
    cli.add_argument("--install", action="store_true", help="Update the reviewed PDF copies")
    cli.add_argument("-j", type=int, default=2)
    args = cli.parse_args()
    wanted = args.parts or ["book", *PARTS]
    if not set(wanted).issubset(["book", *PARTS]):
        cli.error("Unknown paper")
    with ThreadPoolExecutor(max_workers=args.j) as pool:
        list(pool.map(lambda p: render(p, args.install), wanted))
