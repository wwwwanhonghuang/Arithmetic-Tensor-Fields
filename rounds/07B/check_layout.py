"""Optional checks for the typeset dossier. Requires PyMuPDF."""
from pathlib import Path
import fitz
import re
from build import NOTES, BASE

HERE = Path(__file__).resolve().parent


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    doc = fitz.open(HERE/"Round_7B.pdf")
    assert len(doc)==37
    starts = [x for x in doc.get_toc() if x[0] == 1]
    assert [x[2] for x in starts] == [1,2,3,7,11,15,18,23,26,32,37]
    targets = set()
    equations = set()
    for page in doc:
        s = page.get_text()
        assert len(s)>1300 and "??" not in s and "\ufffd" not in s
        for x0,y0,x1,y1,*_ in page.get_text("words"):
            assert 0 < x0 < x1 < page.rect.width and 0 < y0 < y1 < page.rect.height
        assert page.get_pixmap(matrix=fitz.Matrix(.5,.5), colorspace=fitz.csGRAY).width > 200
        for link in page.get_links():
            if (uri:=link.get("uri")):
                assert uri.startswith(("https://", "mailto:"))
                targets.add(uri)
                if uri.startswith(BASE):
                    assert (HERE.parents[1]/uri[len(BASE):].split("#")[0]).exists(), uri
        equations.update(re.findall(r"^\((\d+\.\d+)\)$",s,re.M))
    for i, (name, _, _, title) in enumerate(NOTES,1):
        assert starts[1+i][1]==f"{i}. {title}"
        for ext in ["py","md"]:
            assert BASE+f"rounds/07B/7b_{name}.{ext}" in targets
        assert f"{i}.1" in equations
    print(f"{len(doc)} pages. Eight study bookmarks, argument and code links, and repository targets checked.")


if __name__ == "__main__":
    main()
