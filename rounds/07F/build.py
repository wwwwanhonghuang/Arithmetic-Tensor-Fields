"""Typeset the reviewed studies and their integrated edition with XeLaTeX."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import re
import shutil
import subprocess
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
TEX = HERE/"tex"
OUT = ROOT/"build/round07F"
spec = spec_from_file_location("base", HERE.parent/"06/build.py")
base = module_from_spec(spec)
spec.loader.exec_module(base)
PARTS = base.PARTS
LONG = ("I","V","IX")
with (HERE.parent/"07D/Sources.csv").open() as f:
    for r in csv.DictReader(f):
        base.WORKS[r["key"]] = (r["authors"],r["title"],r["locator"],r["year"],r["url"])


with (HERE/"NewSources.csv").open() as f:
    for r in csv.DictReader(f):
        base.WORKS[r["key"]] = (r["authors"],r["title"],r["venue"],r["year"],r["url"])


ed_spec = spec_from_file_location("listings", HERE.parent/"07E/edition.py")
edition = module_from_spec(ed_spec)
ed_spec.loader.exec_module(edition)
# Resolve two references to different forms of one work to a single entry.
ALIASES = {"RA01":"OAIarithmetic","RA02":"OAIarithmetic","RA06":"OAIeuclidean",
           "BahrDittrichRyan":"GR04", "BahrRenormalization":"GR09",
           "MarchettiWilsonEwing":"GR12", "AX02":"AX01"}

def references(m):
    labels = dict.fromkeys(ALIASES.get(k.strip(), k.strip()) for k in m[2].split(","))
    return m[1] + ",".join(labels) + "}"

EXTRAS = {
    "OAIarithmetic":("RA02","11 December edition, manuscript source and Appendix A"),
    "OAIeuclidean":("RA06","24 November edition, ground-field change"),
    "AX01":("AX02","Author copy, Eqs. (22)–(23) and §5.1.1")
}

RESULT = re.compile(r"\\begin\{(theorem|proposition|lemma|corollary)\}(?:\[([^\]\n]+)\])?")

def reviewed(file):
    """Give every numbered proposition a stable lookup key and page label."""
    count = 0
    def tag(m):
        nonlocal count
        count += 1
        return m[0] + r"\label{review:" + file.stem.replace("_","-") + "-" + str(count) + "}"
    return RESULT.sub(tag, file.read_text())


def heading(part, letter, text):
    return rf"""
\clearpage\renewcommand{{\partid}}{{{part}.{letter}}}
\renewcommand{{\shortname}}{{{part}\quad/\quad {text}}}
\setcounter{{section}}{{0}}\setcounter{{theorem}}{{0}}\setcounter{{equation}}{{0}}
\setcounter{{figure}}{{0}}\setcounter{{table}}{{0}}
\renewcommand{{\thesection}}{{{part}.{letter}\arabic{{section}}}}
\bookmarksetup{{startatroot}}\pdfbookmark[0]{{{part}. {text}}}{{app{part}{letter}}}
\label{{app{part}{letter}}}
{{\sffamily\small\bfseries PAPER {part}\hfill \MakeUppercase{{{text}}}}}\par
\vspace{{2pt}}\hrule\smallskip
"""


def study(part, draft=False):
    lead = TEX/f"{part}.tex"
    main = reviewed(lead).replace("from the low-order enumeration in Paper V, Section 6.",
                                    "from the low-order enumeration in Paper V.")
    chunks = [r"\renewcommand{\thesection}{\arabic{section}}",main]
    if part in LONG:
        for tag, name, suffix in [("A","Mathematical appendices","math"),
                                  ("B","Methods and verification","methods")]:
            file = TEX/f"{part}_{suffix}.tex"
            if draft and not file.exists():
                continue
            chunks += [heading(part,tag,name), reviewed(file)]
        chunks += [heading(part,"C","Reproducible calculations"), edition.experiments(part)]
    else:
        chunks += [heading(part,"A","Technical appendix"),
                   reviewed(TEX/f"{part}_appendix.tex"),
                   reviewed(TEX/f"{part}_extra.tex")]
        if part == "II":
            chunks += [reviewed(TEX/"II_calibration.tex")]
    return "\n".join(chunks)


def source_for(part,draft=False):
    book = part=="book"
    members = PARTS[:-1] if book else [part]
    body = (TEX/"opening.tex").read_text() if book else ""
    for p in members:
        body+="\n"+study(p,draft)
    if book:
        body += (TEX/"closing.tex").read_text()
        body += (TEX/"synthesis.tex").read_text()
    body+="\n"+r"\notice"
    title = base.TITLE if book else re.search(r"\\startstudy\{[IVX]+\}\{[^}]+\}\{([^}]+)\}",body)[1]
    body = re.sub(r"(\\cite(?:\[[^\]]*\])?\{)([^}]+)\}",references,body)
    refs = base.bibliography(re.sub(r"\\cite\[[^\]]*\]",lambda _:r"\cite",body),book)
    for key, (other, label) in EXTRAS.items():
        refs = "\n".join(line + (rf" \href{{{base.WORKS[other][-1]}}}{{{label}}}."
            if line.startswith(r"\bibitem{" + key + "}") else "") for line in refs.splitlines())
    refs = refs[refs.index(r"\begingroup"):]
    refs = refs.replace(r"\normalsize",r"\small").replace(r"\setlength\itemsep{8pt}",r"\setlength\itemsep{2.5pt}")
    return "\n".join([(base.TEX/"format.tex").read_text(),(TEX/"settings.tex").read_text(),
                      "" if book else r"\def\ATFsingle{1}",
                      rf"\hypersetup{{pdftitle={{{title}}}}}",r"\begin{document}",body,
                      r"\clearpage\renewcommand{\shortname}{References}\bookmarksetup{startatroot}",
                      r"\pdfbookmark[0]{References}{references}\label{firstreference}",
                      refs,r"\end{document}"])


def render(part,install=False,draft=False):
    job=base.BOOK if part=="book" else f"Paper_{part}"
    path=OUT/job
    path.mkdir(exist_ok=True,parents=True)
    src=source_for(part,draft)
    (path/(job+".tex")).write_text(src)
    for i in range(4):
        result=subprocess.run(["xelatex","-no-shell-escape","-halt-on-error","-interaction=nonstopmode",
                               job+".tex"],cwd=path,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
        if result.returncode:
            raise RuntimeError(job+"\n"+result.stdout[-1250:])
        if i and "rerun" not in result.stdout.lower():
            break
    issues=[line for line in result.stdout.splitlines() if any(tag in line for tag in
            ("Overfull","Underfull","Warning","Missing character","undefined references"))]
    aux=(path/(job+".aux")).read_text()
    pages=re.search(r"Output written on .*?\((\d+) page", result.stdout.replace("\n"," "))[1]
    locations=re.findall(r"\\newlabel\{(app[IVX]+[A-C]|firstreference)\}\{\{[^}]*\}\{(\d+)\}",aux)
    print(job,pages,locations,len(issues),"issues",*issues[:5],sep=" | ",flush=True)
    if install:
        if issues or draft:
            raise RuntimeError("Review the final build before installation")
        if part in LONG and int(dict(locations)["firstreference"])<=101:
            raise RuntimeError("The body with appendices must exceed 100 pages")
        dest = HERE if part=="book" else HERE/"papers"
        dest.mkdir(exist_ok=True)
        shutil.copyfile(path/(job+".pdf"),dest/(job+".pdf"))


if __name__=="__main__":
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("parts",nargs="*",help="paper identifiers or book")
    cli.add_argument("--install",action="store_true")
    cli.add_argument("--draft",action="store_true",help="preview an incomplete set of sections")
    cli.add_argument("-j",type=int,default=2)
    args=cli.parse_args()
    parts=args.parts or ["book",*PARTS]
    if not set(parts)<=set(["book",*PARTS]):
        cli.error("Use book or paper numbers I to IX")
    with ThreadPoolExecutor(max_workers=args.j) as pool:
        list(pool.map(lambda p:render(p,args.install,args.draft),parts))
