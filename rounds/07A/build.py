"""Rebuild the two Round 7A PDFs. Run after installing the fonts and XeLaTeX used in Round 6."""
import argparse
import importlib.util
from pathlib import Path
import re
import shutil
import subprocess

HERE = Path(__file__).resolve().parent
DIR = HERE.parents[1]/"build/round07A"
spec = importlib.util.spec_from_file_location("articles", HERE.parent/"06/build.py")
pub = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pub)


def render(name, tex, expected, install):
    DIR.mkdir(parents=True, exist_ok=True)
    (DIR/(name+".tex")).write_text(tex)
    for i in range(4):
        run = subprocess.run(["xelatex","-halt-on-error","-no-shell-escape","-interaction=nonstopmode",
                              name+".tex"], cwd=DIR, text=True,
                             stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        if run.returncode:
            raise SystemExit(run.stdout[-1550:])
        if i and "rerun" not in run.stdout.lower():
            break
    issues = [s for s in run.stdout.splitlines()
              if any(w in s for w in ("Overfull","Underfull","Warning","Missing character"))]
    n = int(re.search(r"Output written on .*?\((\d+) page", run.stdout.replace("\n"," "))[1])
    print(name, n, "pages", *issues, sep=" | ")
    if install:
        if issues or n != expected:
            raise SystemExit("Review the typeset copy")
        shutil.copyfile(DIR/(name+".pdf"), HERE/(name+".pdf"))


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--install", action="store_true")
    cli.add_argument("--reader-only", action="store_true")
    args = cli.parse_args()
    source = "\n".join([(pub.TEX/"format.tex").read_text(),
                        r"\hypersetup{pdftitle={Technical Appendices to Six Studies}}",
                        r"\begin{document}", (HERE/"reader.tex").read_text(),
                        *(pub.appendix(n) for n in pub.FOCUSED), r"\end{document}"])
    render("Technical_Appendices", source, 20, args.install)
    if not args.reader_only:
        render("Round_7A", (HERE/"Round_7A.tex").read_text(), 9, args.install)
