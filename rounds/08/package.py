"""Create separate, deterministic reader and portable source archives."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
import build as b
import check

INTRO="""Arithmetic Tensor Fields and Quantum Spacetime
Wanhong Huang · 2026 · Research manuscripts for review

The book integrates eight studies. The article on formal and computational
language stands separately. The second page of every PDF gives the license,
scope of the claims, AI contributions and author responsibility. Two limiting
arguments require specialist review. See Propositions A.5 and A.7 in the
group field article or 5.A.5 and 5.A.7 in the book.

Cite.bib contains citations for the ten manuscripts. The files are unpublished
research drafts. Please send corrections to huangwanhong@serendip.ngo.

Project record
"""+b.URL+"\n\nEvidence used for this edition\n"+b.URL+"/tree/"+b.REV+"\n\n"
READERS="""Extract this entire archive and open Index.html. It works offline.
Use the local page links, page numbers and PDF bookmarks to find a result.
Results.csv gives the individual evidence notes, modular TeX source positions
in rounds/08 and archived review links. References.csv lists each local
bibliography number and its citation pages. Pages.csv separates the page counts.
The linked external publications and project records require internet access.
To check file integrity on a system with sha256sum, run sha256sum -c SHA256SUMS.
"""
SOURCES="""Each file under tex/ is an independent UTF-8 XeLaTeX document, including
the figures, bibliography, local labels and code listings. The corresponding
PDFs are supplied separately. Use a recent full TeX Live distribution with
Liberation Serif, Lato, DejaVu Sans Mono and Latin Modern Math available.

To compile one manuscript, change into tex/ and run the following command
until the references stabilize, normally twice or three times.

xelatex -no-shell-escape -halt-on-error -interaction=nonstopmode Arithmetic_Tensor_Fields.tex

Substitute any other filename to build that manuscript. Neither BibTeX nor
a network connection is required. Cite.bib is for citing these manuscripts in
other works. The compact source files here incorporate the typesetting macros
and imported materials. Edit the modular repository sources in rounds/08 to
regenerate coordinated editions. The project repository also contains the
experiment scripts and formal proofs. To check the archive after extraction,
run sha256sum -c SHA256SUMS on a system with sha256sum.
"""

def archive(dst,data):
    data["SHA256SUMS"]="".join(sha256(data[n]).hexdigest()+"  "+n+"\n" for n in sorted(data)).encode()
    with ZipFile(dst,"w") as z:
        for name in sorted(data):
            entry=ZipInfo(name,date_time=(2026,12,14,0,0,0))
            entry.create_system=3
            entry.external_attr=0o100644<<16
            z.writestr(entry,data[name],compress_type=ZIP_DEFLATED,compresslevel=9)
    with ZipFile(dst) as z:
        assert z.testzip() is None
        assert z.namelist()==sorted(data)
        assert all(z.read(n)==v for n,v in data.items())
    print(dst.name,sha256(dst.read_bytes()).hexdigest())

def make(out):
    out.mkdir(exist_ok=True,parents=True)
    common={name:(b.HERE/name).read_bytes() for name in ("LICENSE.md","Cite.bib")}
    common["MIT.txt"]=(b.ROOT/"LICENSE").read_bytes()
    files={name:(b.HERE/name).read_bytes() for name in ("Index.html","Pages.csv","Results.csv","References.csv")}
    articles={check.path(k):b.target(k).read_bytes() for k in b.NAMES}
    texts={"tex/"+stem+".tex":b.manuscript(k)[0].encode() for k,stem in b.NAMES.items()}
    archive(out/"ATF_Manuscripts.zip",dict(common,**files,**articles,**{"README.txt":(INTRO+READERS).encode()}))
    archive(out/"ATF_XeLaTeX_Sources.zip",dict(common,**texts,**{"README.txt":(INTRO+SOURCES).encode()}))

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run without Python optimization so assertions are active")
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("destination",nargs="?",type=Path,default=b.OUT/"release")
    args=parser.parse_args()
    check.audit(False,False)
    make(args.destination)
