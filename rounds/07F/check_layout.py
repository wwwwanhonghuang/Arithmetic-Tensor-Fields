"""Read page counts from the PDF outlines, then check links, margins and text.

With --compare also compare every page of the local XeLaTeX rebuild with
the edition in this directory. Ignore container IDs and creation times.
"""
import argparse
import csv
import io
from pathlib import Path
from urllib.parse import unquote
import fitz

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
BOOK = "Arithmetic_Tensor_Fields_and_Quantum_Spacetime"
PAPERS = "I II III IV V VI VII VIII IX".split()
LONG = ("I", "V", "IX")
REPO = "https://github.com/wwwwanhonghuang/Arithmetic-Tensor-Fields/"


def inspect(path, compare):
    doc = fitz.open(path)
    toc = doc.get_toc()
    assert toc and doc.metadata["title"] and all(0 < p <= len(doc) for _, _, p in toc)
    if compare:
        other = fitz.open(ROOT / "build/round07F" / path.stem / path.name)
        assert (len(doc), toc, doc.metadata["title"]) == (
            len(other), other.get_toc(), other.metadata["title"]), path
    for i, p in enumerate(doc):
        location = (path.name, i + 1)
        t = p.get_text()
        assert len(t.strip()) > 250 and "??" not in t and "\ufffd" not in t, location
        assert abs(p.rect.height - 842) < 1 and abs(p.rect.width - 595) < 1, location
        for b in p.get_text("blocks"):
            assert b[0] >= 61 and b[1] >= 27 and b[2] <= 536 and b[3] <= 823, (location, b[:4])
        uris = [a["uri"] for a in p.get_links() if "uri" in a]
        for u in uris:
            if u.startswith(REPO) and "/main/" in u:
                target = unquote(u.split("/main/", 1)[1].split("#")[0])
                assert (ROOT / target).exists(), (location, u)
        if compare:
            q = other[i]
            assert t == q.get_text(), location
            assert uris == [a["uri"] for a in q.get_links() if "uri" in a], location
            assert p.get_pixmap().digest == q.get_pixmap().digest, location
    print(path.name, len(doc), "pages verified")
    return len(doc), [(title, p) for level, title, p in toc if level == 1]


def run(compare):
    data = io.StringIO()
    writer = csv.writer(data, lineterminator="\n")
    writer.writerow(("study", "main", "mathematical_or_technical_appendix", "methods",
                     "annotated_calculations", "before_references", "references", "total",
                     "book_start", "book_end"))
    n, book = inspect(HERE / (BOOK + ".pdf"), compare)
    starts = [next(p for t, p in book if t.startswith(k + ". ")) for k in PAPERS[:-1]]
    starts.append(dict(book)["Synthesis"])
    assert starts == sorted(starts) and starts[-1] < dict(book)["References"] <= n
    assert all(not title.startswith("IX. ") for title, _ in book)
    for i, k in enumerate(PAPERS):
        total, toc = inspect(HERE / "papers" / f"Paper_{k}.pdf", compare)
        assert toc[0][1] == 1 and toc[0][0].startswith(k + ". ") and toc[-1][0] == "References"
        ref = toc[-1][1]
        if k in LONG:
            assert [t for t, _ in toc[1:-1]] == [k + ". " + suffix for suffix in
                ("Mathematical appendices", "Methods and verification", "Reproducible calculations")]
            a, b, c = [p for _, p in toc[1:-1]]
            assert 1 < a < b < c < ref and ref - 1 > 100
        else:
            assert len(toc) == 3 and toc[1][0] == k + ". Technical appendix"
            a = toc[1][1]
            b = c = ref
            assert ref - a >= 5
        span = ("", "") if k == "IX" else (starts[i], starts[i + 1] - 1)
        if k != "IX":
            assert (toc[0][0], starts[i]) in book
        writer.writerow((k, a - 1, b - a, c - b, ref - c, ref - 1, total - ref + 1, total, *span))
    return data.getvalue()


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--record", action="store_true", help="refresh Pages.csv after editorial review")
    cli.add_argument("--compare", action="store_true", help="also check locally rebuilt PDFs")
    args = cli.parse_args()
    report = run(args.compare)
    dest = HERE / "Pages.csv"
    if args.record:
        dest.write_text(report)
    assert report == dest.read_text(), report
    inspect(HERE / "Round_7F.pdf", args.compare)
