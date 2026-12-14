"""Validate the report and its source links from the repository checkout."""
from pathlib import Path
import re
import sys

import fitz

HERE = Path(__file__).resolve().parent
BASE = "https://github.com/wwwwanhonghuang/Arithmetic-Tensor-Fields/blob/main/rounds/"


def require(condition, reason):
    if not condition:
        raise SystemExit(reason)


path = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "Round_7C.pdf"
log = path.with_suffix(".log")
if log.exists():
    require(not re.search(r"Overfull|Missing character|undefined references|LaTeX Warning",
                         log.read_text()), "Check the XeLaTeX log")
pdf = fitz.open(path)
require(len(pdf) == 11, "Unexpected page count")
linked = set()
for i, page in enumerate(pdf, start=1):
    text = page.get_text()
    require("??" not in text and "\ufffd" not in text and "ROUND 7C" in text, f"Page {i} text")
    require(text.strip().splitlines()[-1] == str(i), f"Page {i} number")
    require(len(text) >= 1550, f"Page {i} unexpectedly short")
    for x0, y0, x1, y1, *_ in page.get_text("blocks"):
        require(x0 > 45 and x1 < page.rect.width - 45 and y0 > 28 and y1 < page.rect.height - 8,
                f"Page {i} margin")
        require(y1 < 790 or y0 > 794, f"Page {i} footer gap")
    for link in page.get_links():
        if "uri" not in link:
            require(0 <= link.get("page", -1) < len(pdf), f"Page {i} internal link")
            continue
        url = link["uri"]
        if url.startswith("mailto:"):
            continue
        require(url.startswith(BASE), url)
        target = HERE.parent / url.removeprefix(BASE)
        require(target.is_file(), "Missing " + str(target))
        linked.add(target)
require(set((HERE / "Review7C").glob("*.lean")) <= linked, "Missing module link")
print(f"Checked {len(pdf)} pages and {len(linked)} distinct repository targets.")
