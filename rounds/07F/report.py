"""Build the reader's report and its result index from audited page records."""
import argparse
import csv
import shutil
import subprocess
import sys
sys.dont_write_bytecode = True
import build

HERE=build.HERE
NAME="Round_7F"
OUT=build.OUT/NAME
TOPICS=("Composition and storage", "Shared randomness", "Refinement and memory",
        "Transitions across scales", "Group fields and spacetime", "Subdivision",
        "Calibrated distances", "Boundary queries", "Language and interpretation")

def source():
    table=[]
    with (HERE/"Pages.csv").open() as f:
        for title,r in zip(TOPICS,csv.DictReader(f),strict=True):
            k=r["study"]
            data=[r"\studyref{"+k+"}",title,r["main"],
                  str(int(r["mathematical_or_technical_appendix"])+int(r["methods"])),
                  r["annotated_calculations"],r["references"],r["total"]]
            table.append(" & ".join(data)+r"\\")
    body=(HERE/"review.tex").read_text().replace("%PAGETABLE%","\n".join(table))
    index=[r"""
\clearpage
\section{Result index}
The two location columns give the first page of a statement in its individual paper and in the book. A dash marks the separate language study. The shortened descriptions of untitled statements are editorial aids. The \filelink{ClaimIndex.csv}{machine-readable index} records source lines, checksums of normalized statement text and the corresponding review note. The abbreviations T, P, L and C denote theorem, proposition, lemma and corollary.
\small
\setlength{\tabcolsep}{4pt}\renewcommand{\arraystretch}{1.22}
\begin{longtable}{@{}l l p{.595\linewidth} r r@{}}
\toprule
Result & Kind & Subject & Paper & Book\\
\midrule
\endhead
\bottomrule
\endfoot"""]
    with (HERE/"ClaimIndex.csv").open() as f:
        for r in csv.DictReader(f):
            ref=r["reference"]
            link=rf"\filelink{{{r['source']}\#L{r['line']}}}{{{ref}}}"
            item=rf"\filelink{{{r['review']}}}{{{build.base.escape(r['heading_or_editorial_locator'])}}}"
            index.append(" & ".join([link,r["kind"][0].upper(),item,
                                     r["paper_page"],r["book_page"] or "--"])+r"\\")
    index.extend([r"\end{longtable}",r"\end{document}"])
    return "\n".join([(build.base.TEX/"format.tex").read_text(),
                      r"\usepackage{longtable}",body,*index])

def main(install):
    OUT.mkdir(parents=True,exist_ok=True)
    path=OUT/(NAME+".tex")
    path.write_text(source())
    for _ in range(4):
        call=subprocess.run(["xelatex","-no-shell-escape","-halt-on-error","-interaction=nonstopmode",
                             path.name],cwd=OUT,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
        if call.returncode:
            raise RuntimeError(call.stdout[-1450:])
        if "rerun" not in call.stdout.lower():
            break
    issues=[line for line in call.stdout.splitlines() if any(key in line for key in
            ("Overfull","Underfull","Warning","Missing character","undefined references"))]
    print(len(issues),"layout issues",*issues[:8])
    if install:
        assert not issues
        shutil.copyfile(path.with_suffix(".pdf"),HERE/(NAME+".pdf"))

if __name__=="__main__":
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--install", action="store_true")
    main(cli.parse_args().install)
