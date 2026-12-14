"""Reference data and in-text locators for sources cited by URL in the reviewed edition."""
import re
from collections import defaultdict

ADDITIONS = {
    "JaffeRitter": ("Arthur Jaffe and Gordon Ritter", "Reflection Positivity and Monotonicity",
                    "Journal of Mathematical Physics 49, 052301", "2008", "https://arxiv.org/pdf/0705.0712"),
    "Embedding": ("Muhammad Ardiyansyah, Dimitra Kosta and Kaie Kubjas",
                  "The Model-Specific Markov Embedding Problem for Symmetric Group-Based Models",
                  "Version 2, Theorem 4.1", "2021", "https://arxiv.org/pdf/2005.07171"),
    "Korzekwa": ("Kamil Korzekwa, Stanisław Czachórski, Zbigniew Puchała and Karol Życzkowski",
                 "Distinguishing classically indistinguishable states and channels",
                 "Journal of Physics A 52, 475303, Proposition 22", "2019",
                 "https://chaos.if.uj.edu.pl/~karol/pdf/KCPZ19.pdf#page=18"),
    "Ambjorn": ("J. Ambjørn, J. Jurkiewicz and R. Loll", "Spectral Dimension of the Universe",
                "Eqs. (3)–(5)", "2005", "https://arxiv.org/pdf/hep-th/0505113#page=3"),
    "Conrad": ("Keith Conrad", "Cyclotomic Extensions", "Lecture notes, Theorem 3.1, p. 3",
               "n.d.", "https://kconrad.math.uconn.edu/math5211s13/handouts/cyclotomic.pdf#page=3"),
}

TEXT = {
    "JaffeRitter": r"Jaffe and Ritter~\cite{JaffeRitter}",
    "Embedding": r"Ardiyansyah, Kosta and Kubjas~\cite[Theorem 4.1]{Embedding}",
    "Korzekwa": r"Korzekwa and collaborators~\cite[Proposition 22]{Korzekwa}",
    "Ambjorn": r"Ambjørn, Jurkiewicz and Loll~\cite[Eqs.~(3)--(5)]{Ambjorn}",
    "Conrad": r"Conrad~\cite[Theorem 3.1]{Conrad}",
}

def promote(s):
    for key,record in ADDITIONS.items():
        url=record[-1].replace("#",r"\#")
        start=r"\href{"+url+"}"
        if start in s:
            a=s.index(start)
            b=s.index("}",s.index("}" ,a)+1)+1
            if key=="Conrad":
                b=s.index("Theorem 3.1}",a)+len("Theorem 3.1}")
            if key in ("Embedding","Korzekwa"):
                assert s[b]==","
                b+=1
            s=s[:a]+TEXT[key]+s[b:]
    assert r"\href{http" not in s
    return s

CITATION = re.compile(r"(\\cite(?:\[[^\]]*\])?\{)([^}]+)\}")

def number(s,aliases):
    uses=defaultdict(list)
    i=0
    def tag(m):
        nonlocal i
        i+=1
        keys=dict.fromkeys(aliases.get(k.strip(),k.strip()) for k in m[2].split(","))
        for k in keys:
            uses[k].append(str(i))
        return r"\readpoint{"+str(i)+"}"+m[1]+",".join(keys)+"}"
    return CITATION.sub(tag,s),dict(uses)

def identifier(url):
    """Prefer the identifier for the precise edition already linked from the citation."""
    stem=url.split("#")[0]
    if "arxiv.org/" in stem:
        return "arXiv "+re.split(r"/(?:pdf|abs)/",stem)[-1].removesuffix(".pdf")
    if "doi.org/" in stem:
        return "DOI "+stem.split("doi.org/")[1]
    if "springer.com/" in stem or "journals.aps.org/" in stem:
        return "DOI "+stem[stem.index("10."):]
    if "aclanthology.org/" in stem:
        return "ACL Anthology "+stem.split("/")[-1].removesuffix(".pdf")
    if "philarchive.org/rec/" in stem:
        return "PhilArchive "+stem.split("/")[-1]
    if stem.endswith("KCPZ19.pdf"):
        return "DOI 10.1088/1751-8121/ab30f7"
    return ""

def bibliography(uses,works,extras,escape,breaks=()):
    lines=[r"\begingroup\small\raggedright\hyphenpenalty=1000",
           r"\begin{thebibliography}{99}\interlinepenalty=10000\setlength\parskip{0pt}",
           r"\setlength\itemsep{4.4pt}\setlength\emergencystretch{2em}"]
    for i,(key,citations) in enumerate(uses.items(),1):
        author,title,where,year,url=works[key]
        ident=identifier(url)
        if where.startswith("arXiv ") and ident==where:
            where=""
        if key=="AX01":
            where=""
        if i in breaks:
            lines.append(r"\pagebreak[4]")
        record=rf"\bibitem{{{key}}} {escape(author).rstrip('.')} ({year}). "
        record+=rf"\href{{{url}}}{{\textit{{{escape(title)}}}}}."
        if where:
            record+=" "+escape(where).rstrip(".")+"."
        if ident:
            record+=rf" \href{{{url}}}{{{escape(ident)}}}."
        if key in extras:
            companion,locator=extras[key]
            record+=rf" \href{{{works[companion][-1]}}}{{{escape(locator)}}}."
        record+=r" \readpages{"+",".join(citations)+"}."
        lines.append(record)
    return "\n".join(lines+[r"\end{thebibliography}\endgroup"])
