from html import escape
import csv
import os, re, sys, math
from pathlib import Path
from reportlab.lib import colors
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph
from reportlab.lib.enums import TA_LEFT
from matplotlib import mathtext,rcParams,font_manager
rcParams['mathtext.fontset']='stix'
mathparser=mathtext.MathTextParser('path')
# Set ATF_FONT_DIR to a directory containing the typefaces if needed.
fontroot = Path(os.environ.get("ATF_FONT_DIR", "/usr/share/fonts/truetype"))
def fontfile(*names):
    for name in names:
        match = next(fontroot.rglob(name), None)
        if match:
            return str(match)
    raise FileNotFoundError(f"Missing {names} under {fontroot}. Set ATF_FONT_DIR.")

for key,style,lato in zip(("S","B","I","BI"),("Regular","Bold","Italic","BoldItalic"),
                          ("400Regular","700Bold","400Regular_Italic","700Bold_Italic")):
    pdfmetrics.registerFont(TTFont(key,fontfile("LiberationSerif-"+style+".ttf")))
    pdfmetrics.registerFont(TTFont("L"+key.lstrip("S"),fontfile("Lato_"+lato+".ttf","Lato-"+style+".ttf")))
pdfmetrics.registerFontFamily("S",normal="S",bold="B",italic="I",boldItalic="BI")
pdfmetrics.registerFontFamily("L",normal="L",bold="LB",italic="LI",boldItalic="LBI")
pdfmetrics.registerFont(TTFont("Symbols",fontfile("DejaVuSans.ttf")))
Path("build").mkdir(exist_ok=True)
W,H=A4
m=46; w=W-2*m
out='build/P00.pdf'
c=canvas.Canvas(out,pagesize=A4,pageCompression=1,invariant=1)
c.setTitle('Arithmetic Tensor Fields and Quantum Spacetime | P00')
c.setCreator('OpenAI')
c.setSubject('Common foundations and proof dependencies for Papers I–IX')
c.setAuthor('ATF research project | Working specification')
ink='#161616'; mid='#4A4A4A'; grey='#777777'; light='#D3D3D3'
def color(s):return colors.HexColor(s)
def tx(x,y,t,f='S',size=12,col=ink,align='left'):
    c.setFillColor(color(col));c.setFont(f,size)
    {'left':c.drawString,'right':c.drawRightString,'center':c.drawCentredString}[align](x,H-y,t)
def line(x,y,u,v,lw=.55,cl=light):
    c.setStrokeColor(color(cl));c.setLineWidth(lw);c.line(x,H-y,u,H-v)
def rect(x,t,wd,h,cl):
    c.setFillColor(color(cl));c.rect(x,H-t-h,wd,h,stroke=0,fill=1)
def dot(x,t,r,fill=ink):
    c.setFillColor(color(fill));c.setLineWidth(1);c.setStrokeColor(color(ink));c.circle(x,H-t,r,stroke=1,fill=1)
def para(s,x,t,wd,size=11.95,lead=15.8,font='S',col=ink):
    s=s.replace("ℳ","<i>M</i>")
    s=re.sub(r'([∈⊆ℤℚℝ⟂↦⊗∉∅⊕∥∨∧∘𝔽₀₁₂₃₄₅₆₇₈₉⁻ⁿℓχ∆∑∙∼≡→≥≤∩≠↔ℂΣαΓ⊥√ᵢᵣᵥₐₑₖₘ∂−ⱼₚΩρσΦξΔε])',r'<font name="Symbols">\1</font>',s)
    style=ParagraphStyle('txt',fontName=font,fontSize=size,textColor=color(col),leading=lead,alignment=TA_LEFT,spaceBefore=0,spaceAfter=0,allowWidows=1,splitLongWords=0)
    pp=Paragraph(s,style);tw,th=pp.wrap(wd,1000)
    pp.drawOn(c,x,H-t-th)
    return th
def p(s,g=7,**kw):
    global y
    y+=para(s,m,y,w,**kw)+g
def h(s):
    global y
    y+=3;tx(m,y+14,s,'LB',13.3);y+=23
def tip(s,lab='Research target'):
    global y
    y+=5
    h1=para('<b>'+lab+'.</b>  '+s,m+12,y,w-15,11.7,15.2)
    line(m,y+1,m,y+h1-2,1.65,ink);y+=h1+10
def formula(s,xx,yy,sz=14.4,wd=420):
    prop=font_manager.FontProperties(size=sz)
    tw,th,depth,glyphs,rects=mathparser.parse('$'+s+'$',dpi=72,prop=prop)
    if tw>wd:
        return formula(s,xx,yy,sz*float(wd-1)/float(tw),wd)
    org=xx-tw/2
    base=H-yy-th+depth
    c.setFillColor(color(ink))
    for ft,fs,k,x,z in glyphs:
        name='M'+Path(ft.fname).stem
        if name not in pdfmetrics.getRegisteredFontNames(): pdfmetrics.registerFont(TTFont(name,ft.fname))
        c.setFont(name,float(fs)); c.drawString(float(org+x),float(base+z),chr(k))
    for a,b,f,g in rects:c.rect(float(org+a),float(base+b),float(f),float(g),stroke=0,fill=1)
    return float(th)
def eq(s,i,sz=14.5):
    global y
    y+=3
    th=formula(s,W/2,y,sz,w-58)
    tx(W-m,y+th/2+3,'('+str(i)+')','S',11,mid,'right')
    y+=th+10
def start(i,label,heading,sub=None,ts=25.3):
    global y,pg
    pg=i
    c.bookmarkPage('p'+str(i));c.addOutlineEntry(heading,'p'+str(i),level=0)
    tx(m,42,label.upper(),'LB',9.1,mid)
    if i==1:tx(W-m,42,'COMMON SPECIFICATION','LB',9.1,mid,'right')
    line(m,51,W-m,51,1,ink)
    y=62
    y+=para(heading,m,y,w,ts,ts*1.09,'B')+9
    if sub:y+=para(sub,m,y,w,13.3,17.1,'I',mid)+13
def end():
    if y>790: overflow.append((pg,round(y)))
    print(pg,'end',round(y,1),'space before footer',round(H-51-y,1))
    line(m,H-43,W-m,H-43,.5,'#A8A8A8')
    tx(m,H-27,'ARITHMETIC TENSOR FIELDS     /     P00     /     ROUND 2','LB',8.1,mid)
    tx(W-m,H-27,str(pg)+'     /     19','LB',8.4,mid,'right')
    c.showPage()

root=Path(__file__).resolve().parent
overflow=[]
def rich(s):
    s=escape(s,quote=False)
    s=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',s)
    s=re.sub(r'\*([^*]+)\*',r'<i>\1</i>',s)
    return s

def arrow(x,t,u,v):
    line(x,t,u,v,0.85,ink)
    a=math.atan2(v-t,u-x)
    for k in [a+.48,a-.48]:
        line(u,v,u-5*math.cos(k),v-5*math.sin(k),.85,ink)

def box(x,t,wd,ht,title,description,dark=False):
    rect(x,t,wd,ht,ink if dark else '#EFEFEF')
    tx(x+wd/2,t+14,title,'LB',9.6,'#FFFFFF' if dark else ink,'center')
    tx(x+wd/2,t+27,description,'S',10.6,'#FFFFFF' if dark else mid,'center')

def diagram(i):
    global y
    y+=2
    if i==1:
        box(m,y+22,120,35,'LOCAL RULES','Types and coefficients')
        box(m+154,y+22,135,35,'BOUNDARY TABLE','One exact representation',True)
        box(m+342,y,161,35,'ORDINARY EVALUATION','Probabilities or amplitudes')
        box(m+342,y+45,161,35,'ARITHMETIC REDUCTION','Residues at a chosen precision')
        arrow(m+122,y+39,m+152,y+39)
        arrow(m+291,y+39,m+340,y+17)
        arrow(m+291,y+39,m+340,y+62)
        y+=93
    elif i==9:
        for x,t,v in [(69,9,'Coarse input'),(69,64,'Encoded input'),(427,9,'Coarse output'),(427,64,'Required fine output')]:
            tx(m+x,y+t+3,v,'LB',10.8,ink,'center')
        arrow(m+120,y+9,m+375,y+9)
        arrow(m+120,y+64,m+360,y+64)
        arrow(m+69,y+18,m+69,y+53)
        arrow(m+427,y+18,m+427,y+53)
        tx(m+246,y+23,'One coarse step','S',11.3,mid,'center')
        tx(m+246,y+58,'n identical fine steps','S',11.3,mid,'center')
        tx(m+78,y+39,'Encode','S',10.8,mid)
        tx(m+417,y+39,'Encode','S',10.8,mid,'right')
        y+=82
    elif i==13:
        cx=m+91; cy=y+40
        for dx,dy,steps,name in [(-65,24,1,'1'),(65,24,2,'2'),(0,-34,3,'3')]:
            line(cx,cy,cx+dx,cy+dy,1.1,ink)
            for j in range(1,steps):
                dot(cx+dx*j/steps,cy+dy*j/steps,2.45,'#FFFFFF')
            dot(cx+dx,cy+dy,3.3)
            tx(cx+dx+(-13 if dx<0 else 8),cy+dy+3,name,'LB',10.4)
        dot(cx,cy,4)
        tx(cx+9,cy+2,'s','I',12)
        line(m+185,y+2,m+185,y+71,.65)
        para('<b>One center and three observations.</b> Each segment represents one step with the same kernel. The illustrated arms contain one, two and three steps. Their pair distances are three, four and five in the calibrated model.',m+200,y+4,w-202,11.5,14.7)
        y+=85
def rowcells(parts,header):
    global y
    left=107 if pg in (15,16) else 136
    line(m,y,m+w,y,.65,mid if header else light)
    y+=6.7
    t1=para(rich(parts[0]),m+1,y,left-8,10.6,13.4,'LB')
    t2=para(rich(parts[1]),m+left+7,y,w-left-7,10.8 if header else 11.35,14.1,'LB' if header else 'S')
    y+=max(t1,t2)+7.2

def mathline(token):
    mat,num=token[2:-2].strip().rsplit(r'\tag{',1)
    mats=' '.join(mat.split())
    if num=='18}':
        mats=r'T^n E=EK\quad (\mathrm{full\ return}),\qquad L T^n E=K\quad (\mathrm{decoded\ return}).'
    eq(mats,num.rstrip('}'),14.1)
doc=(root/'P00.md').read_text(encoding='utf8')
pages=re.split(r'<!-- (\d{2}) \| ([^\n]+) -->\n',doc)
assert len(pages)==49
for offset in range(1,len(pages),3):
    number,label,part=pages[offset:offset+3]
    n=int(number)
    title,sub,section=part.split('\n',2)
    start(n,label,title.lstrip('# '),rich(sub.strip('*')),22.8 if n==1 else 23.9)
    if n in [1,9,13]:diagram(n)
    for token in section.strip().split('\n\n'):
        token=token.strip()
        if token.startswith('$$'):mathline(token)
        elif token.startswith('### '):h(token[4:])
        elif token.startswith('> '):
            lab,body=token[4:].split('** ',1)
            tip(rich(body),lab.rstrip('.'))
        elif token.startswith('| '):
            for i,row in enumerate(token.splitlines()):
                if i!=1:rowcells([s.strip() for s in row.strip('|').split('|')],i==0)
            line(m,y,W-m,y);y+=8
        else:p(rich(token).replace('  \n','<br/>'))
    end()

def loadcsv(file):
    with file.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
start(17,'Appendix A    /    Notation','Notation by Role','The same symbol can have a local meaning in a quoted estimate. The text states those exceptions where they arise.')
for k,row in enumerate(loadcsv(root/'Notation.csv')):
    line(m,y,m+w,y,.5,mid if k in [0,3,9,15,21] else light)
    y+=4.2
    a=para(escape(row['symbol'].replace(' ', ', ')),m+1,y,65,10.8,12.7,'LB')
    b=para(escape(row['meaning']),m+73,y,166,10.55,12.7,'B')
    d=para(escape(row['convention'])+'.',m+249,y,w-249,10.9,12.7)
    y+=max(a,b,d)+4.2
end()
sys.path.insert(0,str(root.parent/'01'))
from catalogue import refs
sources=loadcsv(root.parent/'01'/'Sources.csv')
cites=set()
for group in re.findall(r'\[([0-9 ,–]+)\]',doc):
    for chunk in group.split(','):
        rg=list(map(int,chunk.strip().split('–')))
        cites.update(range(rg[0],rg[-1]+1))
cites=sorted(cites)
for n,ids in enumerate((cites[:len(cites)//2],cites[len(cites)//2:]),18):
    start(n,'Appendix B    /    Sources      •      '+str(n-17)+' of 2','Selected Sources and Their Roles','Numbers match the Round 1 register. Each title links to its source. Dates for arXiv records refer to the original posting.')
    for ref in ids:
        _,_,short,title,year,where,url=refs[ref-1]
        row=sources[ref-1]
        assert row['URL']==url
        tx(m,y+10,'['+str(ref)+']','LB',9.35,mid)
        x=m+28
        header='<b>'+escape(short)+'</b> ('+str(year)+'). <i>'+escape(title)+'.</i>'
        t1=para(header,x,y,w-28,11.0,13.0)
        c.linkURL(url,(m,H-y-t1,W-m,H-y+2),relative=0,thickness=0)
        y+=t1+1.3
        y+=para(escape(row['Reason for inclusion']),x,y,w-28,9.45,11.8,'L',mid)+8.5
    end()
c.save()
if overflow:raise ValueError(overflow)
