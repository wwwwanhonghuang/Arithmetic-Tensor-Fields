"""Cross-reference numbered results using both TeX sources and built label records."""
from pathlib import Path
import argparse
import csv
import io
import re
import sys
from hashlib import sha256
import fitz
sys.dont_write_bytecode = True
import build

HERE=Path(__file__).resolve().parent
PARTS=build.PARTS
SHORT={
    "I-methods-2":"Modular width of parallel affine queries",
    "I-methods-4":"Exponential rate of the real affine threshold",
    "IV-1":"Simultaneous finite refinement",
    "V-7":"Ordinary divergence and convergence at two",
    "VIII-4":"Exact search cost in three coordinates",
    "VIII-appendix-1":"A two-row strategy",
    "IX-10":"Generating polynomial for equal triples",
    "IX-11":"Serial representation on a promised length",
    "IX-15":"Minimum network charge at fixed length",
    "IX-16":"Rate under a linear precision schedule",
    "IX-math-10":"Arithmetic slice bound"
}
GROUPS={
    "I":"I-III", "II":"IX-II", "III":"I-III", "IV":"I-app-IV",
    "V":"V-VI", "VI":"V-VI", "VII":"V-app-VII", "VIII":"IX-app-VIII", "IX":"IX-II",
    "I_math":"I-app-IV", "I_methods":"I-app-IV", "V_math":"V-app-VII",
    "IX_math":"IX-app-VIII", "II_calibration":"Calibration"
}
NOTES={
    "II-calibration-1":"Calibration.lean verifies arithmetic and test bounds. Selection and real randomization are written.",
    "V-10":"Sixth.lean verifies one integer witness. Necessity, symmetry and the lift are written.",
    "V-math-1":"Proof spans several subsections. Connected product inequality is an input.",
    "III-1":"Proof in the following two subsections.",
    "IX-22":"Written refinement via the two sibling operations.",
    "VII-extra-2":"Written decision proof with exact integer tail certificates.",
}
LABEL=re.compile(r"\\newlabel\{review:([^}]+)\}\{\{([^}]+)\}\{(\d+)\}")
HEADING = re.compile(r"(Theorem|Proposition|Lemma|Corollary) ([IVX]+\.(?:[A-Z]\.)?\d+)\.?")

def labels(job):
    folder=build.OUT/job
    aux=(folder/(job+".aux")).read_text()
    pairs=LABEL.findall(aux)
    assert len(pairs)==len({k for k,n,p in pairs})
    # A TeX label may remain on the preceding page when the heading moves.
    # Match the bold heading, excluding references to it in running text.
    printed={}
    with fitz.open(folder/(job+".pdf")) as doc:
        for page in doc:
            for block in page.get_text("dict")["blocks"]:
                for line in block.get("lines", []):
                    for span in line["spans"]:
                        if "Bold" not in span["font"]:
                            continue
                        m=HEADING.fullmatch(span["text"].strip())
                        if m:
                            assert m[2] not in printed, (job,m[2])
                            printed[m[2]]=(m[1].lower(),page.number+1)
    assert set(printed)=={n for k,n,p in pairs}, job
    for key,number,page in pairs:
        assert printed[number][1] in (int(page),int(page)+1), (job,key,page,printed[number])
    return {k:(n,*printed[n]) for k,n,p in pairs}

def old_path(f):
    for p in (HERE.parent/"07E/tex"/f.name, build.base.TEX/f.name,
              build.base.TEX/"appendices"/f.name):
        if p.exists():
            return p

def entries(s):
    results={}
    for i,m in enumerate(build.RESULT.finditer(s),1):
        label=re.match(r"\\label\{([^}]+)\}",s[m.end():])
        title=m[2] or (label[1] if label else f"untitled {i}")
        if title=="First certified intervals for six bits":
            title="Certified intervals for six bits"
        assert title not in results
        end=s.index(r"\end{"+m[1]+"}",m.end())
        text=" ".join(s[m.start():end].split())
        results[title]=(i,m,s.count("\n",0,m.start())+1,sha256(text.encode()).hexdigest())
    return results

def make():
    buf=io.StringIO()
    csvout=csv.writer(buf,lineterminator="\n")
    csvout.writerow(("paper","reference","kind","heading_or_editorial_locator",
                     "paper_page","book_page","source","line","review","comparison_to_7E",
                     "evidence_note","statement_sha256"))
    book=labels(build.base.BOOK)
    total=set()
    included=set()
    for k in PARTS:
        single=labels("Paper_"+k)
        stems=[k]+([k+"_math", k+"_methods"] if k in build.LONG else [k+"_appendix",k+"_extra"])
        if k=="II":
            stems.append("II_calibration")
        seen=set()
        for stem in stems:
            file=build.TEX/(stem+".tex")
            case=GROUPS.get(stem,GROUPS[k])
            review="review/"+case+".md"
            assert (HERE/review).is_file(),review
            old=old_path(file)
            previous=entries(old.read_text()) if old else {}
            rows=entries(file.read_text())
            assert set(previous)<=set(rows), (k,set(previous)-set(rows))
            for title,(j,m,line,digest) in rows.items():
                key=stem.replace("_","-")+"-"+str(j)
                number,kind,page=single[key]
                assert m[1]==kind, key
                seen.add(key)
                assert number not in total
                total.add(number)
                book_page=""
                if k!="IX":
                    assert book[key][:2]==(number,kind)
                    book_page=book[key][2]
                    included.add(key)
                heading=m[2] or SHORT[key]
                note=NOTES.get(key,"Written argument. See review for scope and tests.")
                if "written candidate" in heading:
                    note="Candidate. Specialist review of limiting argument requested."
                delta=("added" if title not in previous else "same statement" if
                       previous[title][-1]==digest else "edited statement")
                csvout.writerow((k,number,m[1],heading,page,book_page,str(file.relative_to(HERE)),
                                 line,review,delta,note,digest))
        assert seen==set(single)
    assert included==set(book)
    print(len(total),"numbered results.",len(included),"in the book.")
    return buf.getvalue()

if __name__=="__main__":
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--record",action="store_true")
    data=make()
    f=HERE/"ClaimIndex.csv"
    if cli.parse_args().record:
        f.write_text(data)
    assert data==f.read_text()
