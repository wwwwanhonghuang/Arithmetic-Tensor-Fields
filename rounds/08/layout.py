"""Cross-check the printed floats and bold mathematical headings against LaTeX."""
from collections import Counter
import re

BLOCK=r"theorem|definition|proposition|lemma|corollary|example"
HEADER=re.compile(r"\b(Theorem|Definition|Proposition|Lemma|Corollary|Example) [A-C0-9.]+ \(([^)]+)\)\.")
CAPTION=re.compile(r"^(Figure|Table) ((?:[A-CS\d]+\.)*\d+)\.")

def clean(text):
    return " ".join(text.replace("ﬁ","fi").replace("ﬂ","fl").split())

class Audit:
    def __init__(self,tex,dest):
        source=re.sub(r"\\begin\{program\}.*?\\end\{program\}","",tex,flags=re.S)
        source=source.split(r"\begin{thebibliography}")[0]
        self.labels={}
        self.lookups=Counter()
        for kind,short,thing in [("figure","fig","tikzpicture"),("table","tab","tabularx?")]:
            floats=re.findall(r"\\begin\{"+kind+r"\}\[t\](.*?)\\end\{"+kind+r"\}",source,re.S)
            assert len(floats)==source.count(r"\begin{"+kind+"}")==len(re.findall(r"\\begin\{"+thing+r"\}",source))
            for content in floats:
                assert len(re.findall(r"\\begin\{"+thing+r"\}",content))==content.count(r"\caption{")==1
                label=re.findall(r"\\label\{("+short+r":[^}]+)\}",content)
                assert len(label)==1 and label[0] not in self.labels
                self.labels[label[0]]=kind
        refs=re.findall(r"(Table|Figure)~\\ref\{((?:tab|fig):[^}]+)\}",source)
        assert {label:kind.lower() for kind,label in refs}==self.labels
        self.refcount=len(refs)
        self.anchors={n:v for n,v in dest.items() if re.fullmatch(r"(table|figure)\.caption\.\d+",n)}
        assert len(self.anchors)==len(self.labels)
        self.positions={}
        for n,v in self.anchors.items():
            # caption.sty anchors the float just above its content at the upper margin.
            assert 787<=v["to"][1]<=798,(n,v)
            assert v["page"] not in self.positions,(n,v)
            self.positions[v["page"]]=n
        self.captions={}
        self.blocks=Counter((a.title(),v) for a,v in re.findall(r"\\begin\{("+BLOCK+r")\}\[([^\]]+)\]",source))
        assert self.blocks.total()==len(re.findall(r"\\begin\{("+BLOCK+r")\}",source))
        self.rendered=Counter()
        for title in re.findall(r"\\(?:section|subsection|parthead)\*?\{([^}]+)\}",source):
            assert not re.search(r"(?i)\b(what|why|when|which|where|who|how)\b|[?]|\\\\",title),title

    def page(self,p):
        bold=" ".join(s["text"] for block in p.get_text("dict")["blocks"] for line in block.get("lines",[])
                      for s in line["spans"] if "Bold" in s["font"])
        self.rendered.update(HEADER.findall(clean(bold)))
        if p.number in self.positions:
            n=self.positions[p.number]
            m=CAPTION.search(clean(bold))
            assert m and m[1].lower()==n.split(".")[0],(n,p.number+1,clean(bold)[:74])
            self.captions[n]=m[2]

    def link(self,p,link):
        key=link.get("nameddest")
        if key in self.anchors:
            # Only count glyph centers in the link. Tall math in a neighboring
            # line can extend inside the annotation's bounding box.
            rect=link["from"]
            raw="".join(c["c"] for block in p.get_text("rawdict")["blocks"]
                        for line in block.get("lines",[]) for span in line["spans"]
                        for c in span["chars"] if rect.contains(((c["bbox"][0]+c["bbox"][2])/2,
                                                                 (c["bbox"][1]+c["bbox"][3])/2)))
            self.lookups[key,raw.strip(" ,.;:()[]")]+=1

    def finish(self,aux=None):
        assert self.blocks==self.rendered,(self.blocks-self.rendered,self.rendered-self.blocks)
        assert self.lookups.total()==self.refcount
        assert self.lookups.keys()==self.captions.items(),(self.lookups.keys()-self.captions.items(),
                                                         self.captions.items()-self.lookups.keys())
        if aux:
            assignments=re.findall(r"\\newlabel\{((?:fig|tab):[^}]+)\}\{\{([^}]+)\}\{(\d+)\}.*?"
                                   r"\{((?:figure|table)\.caption\.\d+)\}",aux)
            assert len(assignments)==len(self.labels)
            for label,num,page,n in assignments:
                assert n.startswith(self.labels[label]+".") and self.captions[n]==num
                assert self.positions[int(page)-1]==n
        return Counter(self.labels.values())
