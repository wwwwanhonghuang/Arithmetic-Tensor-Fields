"""Optional PyMuPDF checks of the reviewed short edition and its supplements."""
from pathlib import Path
import fitz

HERE = Path(__file__).resolve().parent
MS = HERE.parent/"06"
short = dict(zip("I II III IV V VI VII VIII IX".split(), [6,9,10,10,8,10,8,9,9]))
focused = {"II": (54, 56), "III": (57, 59), "IV": (60, 62), "VI": (63, 66),
           "VII": (67, 69), "VIII": (70, 72)}


def load(p, size):
    doc = fitz.open(p)
    assert len(doc) == size, (p.name, len(doc))
    for page in doc:
        text = page.get_text()
        assert len(text) > 425 and "??" not in text and "\ufffd" not in text, (p.name, page.number)
        assert all(0 <= x0 < x1 < page.rect.width+1 and 0 <= y0 < y1 < page.rect.height+1
                   for x0, y0, x1, y1, *_ in page.get_text("words")), (p.name, page.number)
        for link in page.get_links():
            if link.get("kind") == fitz.LINK_GOTO:
                assert 0 <= link["page"] < size
    print(f"{p.name} | {size} pages")
    return doc


def body(page):
    clip = fitz.Rect(0, 0, page.rect.width, page.rect.height-46)
    return (page.get_text(clip=clip), page.get_pixmap(clip=clip, colorspace=fitz.csGRAY).digest)


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    book = load(MS/"Arithmetic_Tensor_Fields_and_Quantum_Spacetime.pdf", 72)
    reader = load(HERE/"Technical_Appendices.pdf", 20)
    report = load(HERE/"Round_7A.pdf", 9)
    assert len(report.get_toc()) >= 9
    for paper, count in short.items():
        doc = load((MS if paper == "IX" else MS/"papers")/("Paper_"+paper+".pdf"), count)
        if paper in focused:
            start, end = focused[paper]
            assert any("Technical appendix to Paper "+paper == e[1] and e[2] == start
                       for e in book.get_toc())
            for idx in range(start, end+1):
                assert body(book[idx-1]) == body(reader[idx-53]) == body(doc[count-1+idx-end]), (paper, idx)
    print("19 appendix bodies match as text and grayscale renderings in all three editions.")
    print("The short PDFs for I, V and IX are baselines, not the planned long editions.")


if __name__ == "__main__":
    main()
