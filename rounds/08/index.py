"""An offline, searchable table of contents and concordance for the ten PDF files."""
from html import escape as h
from itertools import groupby

def render(stats,results):
    book=stats[0]
    options=['<option value="">All manuscripts</option>']
    chapters=[]
    for pdf,items in groupby(results,key=lambda x:x["pdf"]):
        info=next(row for row in stats if row["pdf"]==pdf)
        title=h(info["title"])
        options.append(f'<option value="{pdf}">{title}</option>')
        group=[f'<section data-pdf="{pdf}"><h2><a href="{pdf}">{title}</a></h2>',
               f'<p>{info["pages"]} pages · {info["results"]} results · '+
               (f'Book pp. {info["book_start"]}–{info["book_end"]}' if info["book_start"] else
                "Independent study of language")+'</p>',
               '<table><thead><tr><th>Result</th><th>Article</th><th>Book</th></tr></thead><tbody>']
        for row in items:
            candidate=row["evidence"].startswith("Candidate.")
            book_link="—"
            if row["book_page"]:
                book_link=f'<a href="{book["pdf"]}#page={row["book_page"]}">{row["book_number"]} · p. {row["book_page"]}</a>'
            article=f'<a href="{pdf}#page={row["page"]}">{row["number"]} · p. {row["page"]}</a>'
            group.append(f'<tr data-candidate="{int(candidate)}"><td><b>{row["kind"]}</b> · {h(row["heading"])}'+
                         (f'<small>{h(row["evidence"])}</small>' if candidate else "")+
                         f'</td><td>{article}</td><td>{book_link}</td></tr>')
        group.append('</tbody></table></section>')
        chapters.append('\n'.join(group))
    template=r"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Arithmetic Tensor Fields · Manuscripts and results</title>
<style>
body{margin:auto;max-width:56rem;padding:2rem 4%;background:#fffefa;color:#222127;line-height:1.45;font-family:Georgia,serif}
h1,h2{line-height:1.2;text-wrap:balance}h1{font-size:2.25rem;margin:.65rem 0}
h2{font-size:1.38rem;margin:2rem 0 .5rem}a{color:#753049;text-underline-offset:.16em}
nav,p,form,th,footer,small{font:normal .92rem/1.6 system-ui,sans-serif}nav{line-height:2}
small{color:#753049;display:block}header{border-top:3px solid #753049;padding-top:1rem}
form{border-block:1px solid #c5b7ac;background:#f6f3ed;margin:1.5rem 0;padding:1rem;display:flex;gap:.65rem;flex-wrap:wrap;align-items:center}
input,select,button{font:inherit;border:1px solid #ab9c9c;background:white;padding:.38rem;max-width:100%;box-sizing:border-box}
#query{width:100%}select{width:100%}button{cursor:pointer}output{margin-left:auto}
table{width:100%;border-collapse:collapse}td,th{padding:.52rem .3rem;border-bottom:1px solid #dfdad5;text-align:left}
td+td,th+th{white-space:nowrap;text-align:right;font-variant-numeric:tabular-nums}td+td{width:8rem}th{font-weight:600}
b{font-style:italic;font-weight:normal}footer{margin-top:2rem;border-top:1px solid #ac9e96;padding-top:1rem}
@media(max-width:590px){body{padding:1rem 3%}td,th{font-size:.86rem}td+td{width:auto;white-space:normal;min-width:4rem}}
@media print{form,nav{display:none}tr,h2{break-inside:avoid}a{color:black}}
</style></head><body>
<header><nav>Wanhong Huang &ensp;·&ensp; Research manuscripts &ensp;·&ensp; 2026</nav>
<h1>Arithmetic Tensor Fields</h1>
<h2><a href="@BOOK@">Arithmetic Tensor Fields and Quantum Spacetime</a></h2>
<p>Physical Realizability, Refinement, and Reconstruction &ensp;·&ensp; @PAGES@ pages</p>
<p>Select a manuscript title to open its PDF. The two right columns give the local result number
and page in each edition. PDF viewers that ignore page links can use the printed numbers.
The headings include editorial descriptions of untitled results.</p>
<nav><a href="Cite.bib">BibTeX</a> &ensp;·&ensp; <a href="References.csv">References</a> &ensp;·&ensp;
<a href="Results.csv">Evidence and source locations</a> &ensp;·&ensp; <a href="Pages.csv">Page counts</a></nav></header>
<form id="search">
<select aria-label="Manuscript" id="manuscript">@OPTIONS@</select>
<input type="search" placeholder="Find a topic or a result number" id="query" aria-label="Find a topic or a result number">
<label><input type="checkbox" id="flag"> Show only the two arguments awaiting specialist review</label>
<button type="reset">Clear</button><output aria-live="polite">@COUNT@ results</output></form>
<main>@SECTIONS@</main>
<footer>© 2026 Wanhong Huang · <a href="LICENSE.md">License</a> ·
<a href="mailto:huangwanhong@serendip.ngo">Corrections and discussion</a></footer>
<script>
const form=document.querySelector("form"), title=document.querySelector("#manuscript");
const box=document.querySelector("#query"), flag=document.querySelector("#flag");
function filterRows(){
  const words=box.value.trim().toLowerCase().split(/\s+/);
  let total=0;
  for(const section of document.querySelectorAll("section")){
    let visible=0;
    const selected=!title.value || title.value===section.dataset.pdf;
    const subject=section.querySelector("h2").textContent;
    for(const row of section.querySelectorAll("tbody tr")){
      const txt=(subject+" "+Array.from(row.cells,x=>x.textContent).join(" ")).toLowerCase();
      row.hidden=!selected || (flag.checked && row.dataset.candidate!=="1") || !words.every(word=>txt.includes(word));
      if(!row.hidden)visible++;
    }
    section.hidden=!visible;
    total+=visible;
  }
  document.querySelector("output").textContent=total+" result"+(total===1?"":"s");
}
form.addEventListener("input",filterRows);
form.addEventListener("reset",()=>setTimeout(filterRows,0));
form.addEventListener("submit",e=>e.preventDefault());
filterRows();
</script></body></html>
"""
    return (template.replace("@BOOK@",book["pdf"]).replace("@PAGES@",str(book["pages"]))
            .replace("@OPTIONS@","".join(options)).replace("@COUNT@",str(len(results)))
            .replace("@SECTIONS@","\n".join(chapters)))
