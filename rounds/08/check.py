"""Audit the issued PDFs against the source, review record and optional fresh build."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from hashlib import sha256
from io import StringIO
from pathlib import Path
import csv
import re
import subprocess
import pymupdf as fitz
import build as b
import index
import layout

def path(k):
    return b.target(k).relative_to(b.HERE).as_posix()

TABLE_CALLS=[
    ("tab:III:1","the following minima hold.","the minimum dimensions are those in Table~\\ref{tab:III:1}."),
    ("tab:IX-methods:2","With the above message and information conventions the minimum expected errors are",
     "Under these message and information conventions the minimum expected errors are those in Table~\\ref{tab:IX-methods:2}.")
]

def table_body(body,label,old=None):
    start=body.index("\\label{"+label+"}") if label else body.index(old)
    i=body.index(r"\begin{tabular}",start)
    return body[i:body.index(r"\end{tabular}",i)]

def statements():
    """Compare statement bodies after normalizing titles, references and float placement."""
    def extract(p):
        body=p.read_text()
        for match in b.review.RESULT.finditer(body):
            end=body.index(r"\end{"+match[1]+"}",match.end())
            statement=re.sub(r"\\label\{[^}]+\}","",body[match.end():end])
            # Compare the two tables that supply statement data in their own right.
            # Only their introductory prose and placement have changed.
            for label,old,new in TABLE_CALLS:
                if new in statement:
                    content=table_body(body,label)
                    assert content==table_body((b.PREV/"tex"/p.name).read_text(),None,old)
                    statement=statement.replace(new,old).strip()+"\n"+content
                elif old in statement:
                    statement=statement[:statement.index(r"\begin{center}")].strip()+"\n"+table_body(body,None,old)
            statement=statement.replace("tend instead to","tend to").strip()
            yield body.count("\n",0,match.start())+1,statement.replace(r"~\cite",r" \cite")
    lines={}
    for stem,rows in b.BYFILE.items():
        files=[extract(root/"tex"/(stem+".tex")) for root in (b.PREV,b.HERE)]
        for record,(i,x),(j,y) in zip(rows,*files,strict=True):
            assert i==int(record["line"]) and x==y,record["reference"]
            lines[record["reference"]]=j
    assert len(lines)==len(b.CLAIMS)==131
    return lines

def compare_pages(first,second):
    def link_signature(p):
        return [(a['kind'],tuple(a["from"]),a.get("page"),a.get("nameddest"),a.get("uri"))
                for a in p.get_links()]
    assert first.get_toc()==second.get_toc()
    assert first.resolve_names()==second.resolve_names()
    for a,z in zip(first,second,strict=True):
        assert a.get_text()==z.get_text() and link_signature(a)==link_signature(z),a.number
        assert a.get_pixmap().digest==z.get_pixmap().digest,a.number

def check(k,compare):
    name=b.NAMES[k]
    tex,uses=b.manuscript(k)
    d=fitz.open(b.target(k))
    if compare:
        rebuilt=b.OUT/name/name
        assert rebuilt.with_suffix(".tex").read_text()==tex
        log=rebuilt.with_suffix(".log").read_text()
        assert not re.search("Overfull|Underfull|Warning|Missing character|undefined references",log)
        with fitz.open(rebuilt.with_suffix(".pdf")) as twin:
            compare_pages(d,twin)
    assert d.metadata["title"]==b.TITLE[k] and d.metadata["author"]=="Wanhong Huang"
    assert all(t in d[0].get_text() for t in ["Abstract","Wanhong HUANG","Keywords.","Classification."])
    assert all(t in d[1].get_text() for t in ["License.","Epistemic Discipline and Neutrality Scope.",
                                    "AI Disclosure Statement.","GPT-6.3 Astra","Responsibility and correspondence."])
    expected={b.URL,"mailto:huangwanhong@serendip.ngo","https://creativecommons.org/licenses/by-nc/4.0/"}
    assert expected.issubset({a.get("uri") for a in d[1].get_links()})
    toc=d.get_toc(False)
    top=[(title,p) for level,title,p,_ in toc if level==1]
    assert top[0]==(b.TITLE[k],1) and top[-1][0]=="References"
    firstref=top[-1][1]
    dest=d.resolve_names()
    layout_check=layout.Audit(tex,dest)
    def page(key):
        return dest[key]["page"]+1
    results={r["reference"]:r for r in b.CLAIMS if
             (r["paper"]!="IX" if k=="book" else r["paper"]==k)}
    locations={}
    for _,title,n,item in toc:
        ref=item.get("nameddest","")
        assert 1<=n<=len(d)
        if ref.startswith("result."):
            key=ref[7:]
            heading=results[key]["kind"].title()+" "+b.display(key,k=="book")
            assert key not in locations and n==page(ref) and title.startswith(heading+"."),key
            assert any(re.match(re.escape(heading)+r"(?:\s|\.|$)",s["text"].strip())
                       for block in d[n-1].get_text("dict")["blocks"] for l in block.get("lines",[])
                       for s in l["spans"] if "Bold" in s["font"]),(key,heading,n)
            locations[key]=n
    assert results.keys()==locations.keys()
    assert {x[5:] for x in dest if x.startswith("cite.")}==uses.keys()
    forward,back,urls=Counter(),Counter(),defaultdict(set)
    order={key:i for i,key in enumerate(uses,1)}
    for p in d:
        layout_check.page(p)
        current=p.number+1
        txt=p.get_text().strip()
        assert len(txt)>150 and "??" not in txt,(name,current)
        assert not re.search(r"\b(?:[Pp]apers?\s+[IVX]+\b|[Cc]ompanion (?:paper|article|study)|(?:work|paper|preprint) \[\d+)",txt),(name,current)
        assert 594<p.rect.width<596 and 841<p.rect.height<843
        for x0,y0,x1,y1,*_ in p.get_text("blocks"):
            assert x0>=60 and y0>=27 and x1<=536 and y1<=823,(name,current,(x0,y0,x1,y1))
        for link in p.get_links():
            if "uri" in link:
                urls[current].add(link["uri"])
                continue
            label=link["nameddest"]
            layout_check.link(p,link)
            target=page(label)
            assert 1<=target<=len(d) and target==link["page"]+1
            if label.startswith(("cite.","read.")):
                number=p.get_textbox(link["from"]+(-.8,-.8,.8,.8))
                digits=re.findall(r"\d+",number)
                if label.startswith("cite."):
                    key=label[5:]
                    assert target>=firstref and digits==[str(order[key])],(name,current,label,number)
                    forward[key,current]+=1
                else:
                    assert current>=firstref and digits==[str(target)],(name,current,label,number)
                    back[label[5:]]+=1
    counts=layout_check.finish(rebuilt.with_suffix(".aux").read_text() if compare else None)
    want_forward=Counter()
    want_back=Counter()
    refs=[]
    for key,marks in uses.items():
        seen=[]
        for m in marks:
            n=page("read."+m)
            want_forward[key,n]+=1
            if n not in seen:
                seen.append(n)
                want_back[m]+=1
        author,title,where,year,url=b.WORKS[key]
        assert url in urls[page("cite."+key)],(name,key,url)
        refs.append(dict(pdf=path(k),number=order[key],key=key,author=author,year=year,
                         title=title,details=where,url=url,bibliography_page=page("cite."+key),
                         cited_pages=", ".join(map(str,seen))))
    assert want_forward==forward,(name,want_forward-forward,forward-want_forward)
    assert want_back==back,(name,want_back-back,back-want_back)
    print(name,len(d),"pages,",len(locations),"results,",len(refs),"entries,",
          sum(forward.values()),"citations,",sum(back.values()),"return links",flush=True)
    stats=dict(title=b.TITLE[k],pdf=path(k),pages=len(d),front=2,main=0,technical=0,
               calculations=0,references=len(d)-firstref+1,
               figures=counts["figure"],tables=counts["table"],blocks=layout_check.blocks.total(),results=len(locations),entries=len(refs),
               citations=sum(forward.values()),returns=sum(back.values()),book_start="",book_end="")
    for (title,start),(_,end) in zip(top,top[1:]):
        if start==1 and k!="book":
            stats["main"]=end-3
        if start==1:
            continue
        if re.match(r"(?:Appendix |[1-8]\.)[ABC]\.",title):
            column="calculations" if "Reproducible Calculations" in title else "technical"
        else:
            column="main"
        stats[column]+=end-start
    assert sum(stats[x] for x in ("front","main","technical","calculations","references"))==len(d)
    if k in b.LONG:
        assert len(d)>100
    starts=[p for title,p in top if re.match(r"[1-8]\. ",title) or title=="Synthesis"]
    d.close()
    return stats,refs,locations,starts

def csv_content(rows):
    out=StringIO()
    writer=csv.DictWriter(out,fieldnames=list(rows[0]),lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return out.getvalue()

def citations():
    for k,name in b.NAMES.items():
        title=b.TITLE[k]+(": "+b.SUBTITLE if k=="book" else "")
        yield ("@unpublished{Huang2026"+name.replace("_","")+",\n"
               "  author = {Huang, Wanhong},\n"
               "  title = {{"+title+"}},\n"
               "  year = {2026},\n"
               "  note = {Unpublished research manuscript},\n"
               "  url = {"+b.URL+"/blob/main/rounds/08/"+path(k)+"}\n}\n")

def lean_hashes():
    names=subprocess.check_output(["git","ls-files","*.lean"],cwd=b.ROOT,text=True).splitlines()
    assert len(names)==51
    return "".join(sha256((b.ROOT/n).read_bytes()).hexdigest()+"  "+n+"\n" for n in names)

def audit(compare,record):
    lines=statements()
    stats,references,locations=[],[],{}
    for k in b.NAMES:
        row,refs,places,starts=check(k,compare)
        if k=="book":
            boundaries=starts
            assert len(boundaries)==9
        elif k!="IX":
            chapter=b.PARTS.index(k)
            row.update(book_start=boundaries[chapter],book_end=boundaries[chapter+1]-1)
        stats.append(row)
        references.extend(refs)
        locations[k]=places
    results=[]
    for c in b.CLAIMS:
        key=c["reference"]
        k=c["paper"]
        results.append(dict(article=b.TITLE[k],pdf=path(k),kind=c["kind"].title(),
                            heading=c["heading_or_editorial_locator"],number=b.display(key,False),
                            page=locations[k][key],book_number=b.display(key,True) if k!="IX" else "",
                            book_page=locations["book"].get(key,""),evidence=c["evidence_note"],
                            source=c["source"],line=lines[key],
                            review=b.URL+"/blob/"+b.REV+"/rounds/07F/"+c["review"]))
    data={"Index.html":index.render(stats,results),"Pages.csv":csv_content(stats),"Results.csv":csv_content(results),
          "References.csv":csv_content(references),"Cite.bib":"\n".join(citations()),
          "FormalSources.sha256":lean_hashes()}
    for fname,content in data.items():
        filename=b.HERE/fname
        if record:
            filename.write_text(content)
        assert filename.read_text()==content,fname
    print("Verified",len(results),"statements across",sum(r["pages"] for r in stats),"pages.")
    return stats,results

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run without Python optimization so assertions are active")
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--compare",action="store_true",help="compare a full fresh build to the issued files")
    parser.add_argument("--record",action="store_true",help="write indexes after checking PDFs")
    args=parser.parse_args()
    audit(args.compare,args.record)
