"""Compile independent manuscripts and a monograph from the same reviewed sources."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor
from importlib.util import spec_from_file_location, module_from_spec
from pathlib import Path
from collections import defaultdict
import csv
import os
import re
import shutil
import subprocess
import sys
sys.dont_write_bytecode = True
import sources
import front

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
TEX=HERE/"tex"
OUT=ROOT/"build/round08"
PREV=HERE.parent/"07F"
REV="87f47bd0fc0158e85cbd342aff7af916c78ab9ff"
URL="https://github.com/wwwwanhonghuang/Arithmetic-Tensor-Fields"
spec=spec_from_file_location("review",PREV/"build.py")
review=module_from_spec(spec)
spec.loader.exec_module(review)
PARTS=review.PARTS
LONG=review.LONG
NAMES=dict(zip(["book",*PARTS],[
    review.base.BOOK,"Arithmetic_Tensor_Fields","Shared_Randomness",
    "Hidden_State_Dimension","Compatible_Markov_Refinement","Group_Field_Theory_and_Quantum_Spacetime",
    "Subdivision_Tests","Distance_Recovery","Boundary_Probes","Formal_and_Computational_Language"],strict=True))
TITLE={p:re.search(r"\\startstudy\{[IVX]+\}\{[^}]+\}\{([^}]+)\}",(TEX/(p+".tex")).read_text())[1] for p in PARTS}
TITLE["book"]=review.base.TITLE
SUBTITLE="Physical Realizability and Reconstruction under Refinement"
EDITION={"HuangGroupFields":"V","HuangLanguage":"IX","HuangBoundary":"VIII",
         "HuangScales":"IV","HuangDistances":"VII"}
ALIASES={**review.ALIASES,"HuangGFT":"AX01","DittrichConsistency":"GR08"}
WORKS={**review.base.WORKS,**sources.ADDITIONS}
for key,p in EDITION.items():
    WORKS[key]=("Wanhong Huang",TITLE[p],"Unpublished research manuscript","2026",
                f"{URL}/blob/main/rounds/08/articles/{NAMES[p]}.pdf")
EXTRAS={**review.EXTRAS,"AX01":("AX02","Author’s text, Eqs. (22)–(23), (30) and Sec. 5.1.1")}
with (PREV/"ClaimIndex.csv").open() as f:
    CLAIMS=list(csv.DictReader(f))
BYFILE=defaultdict(list)
for c in CLAIMS:
    BYFILE[Path(c["source"]).stem].append(c)
BREAKS={}

def target(p):
    return (HERE if p=="book" else HERE/"articles")/(NAMES[p]+".pdf")

def display(ref,book):
    part,local=ref.split(".",1)
    return str(PARTS.index(part)+1)+"."+local if book else local

def annotated(stem,book):
    """Attach stable destinations without changing the mathematical statement."""
    raw=(TEX/(stem+".tex")).read_text()
    records=iter(BYFILE[stem])
    def mark(m):
        c=next(records)
        ref=c["reference"]
        assert c["kind"]==m[1]
        # The visible optional title also supplies the bookmark and result register.
        assert m[2]
        c["heading_or_editorial_locator"]=m[2]
        heading=c["kind"].title()+" "+display(ref,book)+". "+m[2]
        return m[0]+r"\resultmark{"+ref+"}{"+ref+"}{"+heading+"}"
    s=review.RESULT.sub(mark,raw)
    assert next(records,None) is None
    return s

def listings(p):
    # Keep line numbers in the linked sources. Only display strings in six
    # Python listings use topical names in place of working manuscript IDs.
    s=review.edition.experiments(p)
    s=s.replace("The listings reproduce the calculations with exact source line numbers.",
        "Line numbers refer to the linked sources. A few Python docstrings and printed "
        "headings use subject names in place of archival identifiers.")
    labels={"I":"the composition model","V":"the group field model","IX":"the grammar model"}
    for a,b in [("Paper IX |","Parsing |"),("Paper IX technical","Grammar model technical"),
                ("All Paper IX appendix","All grammar appendix")]:
        s=s.replace(a,b)
    s=re.sub(r"\bPaper (IX|V|I)\b",lambda m:labels[m[1]],s)
    titles=iter((TEX/(p+"_listings.txt")).read_text().splitlines())
    s=re.sub(r"\\section\{[^}]+\}",lambda m:r"\section{"+next(titles)+"}",s)
    assert next(titles,None) is None
    return s

def study(p,book):
    chunks=[annotated(p,book)]
    def app(letter,name):
        return rf"\appendixhead{{{p}}}{{{letter}}}{{{name}}}"
    if p in LONG:
        chunks.extend((app("A","Mathematical Appendices"),annotated(p+"_math",book),
                       app("B","Methods and Verification"),annotated(p+"_methods",book),
                       app("C","Reproducible Calculations"),listings(p)))
    else:
        chunks.extend((app("A","Technical Appendix"),annotated(p+"_appendix",book),
                       annotated(p+"_extra",book)))
        if p=="II":
            chunks.append(annotated("II_calibration",book))
    return "\n".join(chunks)

# A source outside the volume gets a citation. Inside it, use the actual section label.
def chapter_links(s):
    def substitute(m):
        locator,key=m[1],m[2]
        part=EDITION[key]
        if part=="IX":
            return m[0]
        if locator=="Proposition A.2":
            return r" (Proposition~\ref{Vapp:cost})"
        if locator=="Sec. 7 and Appendix A":
            return r" (Section~\ref{V-stability} and Proposition~\ref{Vapp:regimes})"
        items=re.fullmatch(r"Secs?\. (\d+)(?:--(\d+))?",locator)
        assert items,locator
        refs="--".join(r"\ref{sec:"+part+":"+n+"}" for n in items.groups() if n)
        return " ("+("Sections" if items[2] else "Section")+"~"+refs+")"
    return re.sub(r"~\\cite\[([^]]*)\]\{("+"|".join(EDITION)+r")\}",substitute,s)

def preamble():
    return "\n".join((TEX/(n+".tex")).read_text() for n in ["format","style","titles","disclosure"])+\
           r"\newcommand{\evidencerevision}{"+REV+"}"

def manuscript(part):
    book=part=="book"
    if book:
        chunks=[(TEX/(n+".tex")).read_text() for n in ("cover","opening")]
        chunks.extend(study(p,True) for p in PARTS[:-1])
        chunks.extend((TEX/(n+".tex")).read_text() for n in ("closing","synthesis"))
        body=chapter_links("\n".join(chunks))
        keywords="arithmetic tensor fields, group field theory, refinement, observations, reconstruction"
        subject=SUBTITLE
    else:
        body=study(part,False)
        keywords=re.search(r"\\terms\{([^}]+)\}",body)[1]
        subject="Research manuscript for review"
    assert 0<len(keywords.split(","))<=5
    body=body.replace(r"\repo/blob/main/",r"\repo/blob/"+REV+"/").replace(r"\repo/tree/main/",r"\repo/tree/"+REV+"/")
    body,uses=sources.number(body,ALIASES)
    if book:
        assert set(uses).intersection(EDITION)=={"HuangLanguage"}
    else:
        assert not any(EDITION.get(k)==part for k in uses)
    refs=sources.bibliography(uses,WORKS,EXTRAS,review.base.escape,BREAKS.get(part,()))
    tex="\n".join([preamble(),front.setup(part),"" if book else r"\def\ATFsingle{1}",
             rf"\hypersetup{{pdftitle={{{TITLE[part]}}},pdfsubject={{{subject}}},pdfkeywords={{{keywords}}}}}",
             r"\begin{document}",body,
             r"\clearpage\renewcommand{\shortname}{References}\bookmarksetup{startatroot}",
             r"\pdfbookmark[0]{References}{references}\label{firstreference}",refs,r"\end{document}",""])
    return tex,uses

def compile_tex(job,tex,dest,install=False):
    path=OUT/job
    path.mkdir(exist_ok=True,parents=True)
    (path/(job+".tex")).write_text(tex)
    aux=path/(job+".aux")
    before=None
    for _ in range(5):
        proc=subprocess.run(["xelatex","-no-shell-escape","-halt-on-error","-interaction=nonstopmode",
                             job+".tex"],cwd=path,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
        if proc.returncode:
            raise RuntimeError(job+"\n"+proc.stdout[-1750:])
        text=aux.read_text()
        if text==before and "Rerun to get" not in proc.stdout:
            break
        before=text
    else:
        raise AssertionError(job+" did not stabilize")
    issues=[line for line in proc.stdout.splitlines()
            if any(tag in line for tag in ("Overfull","Underfull","Warning","Missing character","undefined references"))]
    pages=re.search(r"Output written on .*?\((\d+) page",proc.stdout.replace("\n"," "))[1]
    sections=re.findall(r"\\newlabel\{(app[IVX]+[A-C]|firstreference)\}\{\{[^}]*\}\{(\d+)\}",text)
    print(job,pages,sections,len(issues),"issues",*issues[:6],sep=" | ",flush=True)
    if install:
        assert not issues,job
        dest.parent.mkdir(exist_ok=True)
        shutil.copyfile(path/(job+".pdf"),dest)

def render(p,install):
    compile_tex(NAMES[p],manuscript(p)[0],target(p),install)

if __name__=="__main__":
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("parts",nargs="*")
    parser.add_argument("--install",action="store_true")
    parser.add_argument("-j",type=int,default=3)
    args=parser.parse_args()
    if not set(args.parts)<=set(NAMES):
        parser.error("Choose book or I to IX")
    with ThreadPoolExecutor(max_workers=args.j) as pool:
        list(pool.map(lambda p:render(p,args.install),args.parts or list(NAMES)))
