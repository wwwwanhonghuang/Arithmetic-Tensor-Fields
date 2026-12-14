"""Inspect the installed review. Optionally compare it with a fresh typeset copy."""
import argparse
import csv
from pathlib import Path
import re

import fitz

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
BASE = "https://github.com/wwwwanhonghuang/Arithmetic-Tensor-Fields/blob/main/"


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def inspect(d):
    top = [row for row in d.get_toc() if row[0] == 1]
    require(len(d) == 32 and len(top) == 11, "Pagination or top-level bookmarks changed")
    targets = set()
    for page in d:
        text = page.get_text()
        require(len(text) > 1200, f"Short page {page.number+1}")
        require(not re.search(r"\?\?|\ufffd|\\|\$\$", text), f"Unresolved text on page {page.number+1}")
        for block in page.get_text("blocks"):
            x0, y0, x1, y1 = block[:4]
            require(x0 > 60 and x1 < 536 and y0 > 45 and y1 < 825, f"Margin on page {page.number+1}")
            require(y1 <= 788 or y0 >= 796, f"Footer on page {page.number+1}")
        for link in page.get_links():
            url = link.get("uri", "")
            require(url.startswith(("http://", "https://", "mailto:")), str(link))
            targets.add(url)
            if url.startswith(BASE):
                require((ROOT / url[len(BASE):].split("#")[0]).is_file(), url)
    with (HERE / "Sources.csv").open() as f:
        entries = list(csv.DictReader(f))
    require(len(entries) == 59 and all(r["url"] in targets for r in entries), "Source links")
    bib = " ".join(p.get_text() for p in d if p.number+1 >= top[-1][2])
    require(all(bib.count(r["key"]) == 1 for r in entries), "Source keys")
    print(f"{len(d)} pages, {len(top)} main bookmarks, {len(targets)} distinct link targets, "
          f"{len(entries)} source records.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--compare", action="store_true", help="check a new build against the installed PDF")
    args = parser.parse_args()
    with fitz.open(HERE/"Round_7D.pdf") as installed:
        inspect(installed)
        if args.compare:
            with fitz.open(ROOT/"build/round07D/Round_7D.pdf") as built:
                inspect(built)
                require(installed.get_toc() == built.get_toc(), "Bookmarks differ")
                for a,b in zip(installed, built):
                    require(a.get_text() == b.get_text(), f"Text on page {a.number+1}")
                    require(a.get_pixmap().digest == b.get_pixmap().digest, f"Render on page {a.number+1}")
                print("Bookmarks, text and page images agree.")
