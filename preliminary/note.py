from refs import refs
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
out='build/Arithmetic_Tensor_Fields_Research_Note.pdf'
c=canvas.Canvas(out,pagesize=A4,pageCompression=1)
c.setTitle('Arithmetic Tensor Geometry in Field Theory')
c.setCreator('OpenAI')
c.setSubject('Prior work, a finite gauge model, and research directions for group field theory')
c.setAuthor('OpenAI ChatGPT | Research note')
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
def para(s,x,t,wd,size=11.95,lead=15.65,font='S',col=ink):
    s=re.sub(r'([∈⊆ℤℚℝ⟂↦⊗∉∅⊕∥∨∧∘𝔽])',r'<font name="Symbols">\1</font>',s)
    style=ParagraphStyle('txt',fontName=font,fontSize=size,textColor=color(col),leading=lead,alignment=TA_LEFT,spaceBefore=0,spaceAfter=0,allowWidows=1,splitLongWords=0)
    pp=Paragraph(s,style);tw,th=pp.wrap(wd,1000)
    pp.drawOn(c,x,H-t-th)
    return th
def p(s,g=8,**kw):
    global y
    y+=para(s,m,y,w,**kw)+g
def h(s):
    global y
    y+=5;tx(m,y+14,s,'LB',13.3);y+=24
def tip(s,lab='Research target'):
    global y
    y+=5
    h1=para('<b>'+lab+'.</b>  '+s,m+12,y,w-15,11.7,15.2)
    line(m,y+1,m,y+h1-2,1.65,ink);y+=h1+10
def block(title,s):
    global y
    y+=2;line(m,y,m+w,y);y+=10
    t1=para(title,m,y,140,11.4,14.1,'LB')
    t2=para(s,m+150,y,w-150,11.7,15.1)
    y+=max(t1,t2)+10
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
    if i==1:tx(W-m,42,'14 DECEMBER 2026','LB',9.1,mid,'right')
    line(m,51,W-m,51,1,ink)
    y=62
    y+=para(heading,m,y,w,ts,ts*1.09,'B')+9
    if sub:y+=para(sub,m,y,w,13.3,17.1,'I',mid)+13
def end():
    print(pg,'end',round(y,1),'space before footer',round(H-51-y,1))
    line(m,H-43,W-m,H-43,.5,'#A8A8A8')
    tx(m,H-27,'MATHEMATICAL PHYSICS     /     RESEARCH NOTE','LB',8.1,mid)
    tx(W-m,H-27,str(pg)+'     /     7','LB',8.4,mid,'right')
    c.showPage()
start(1,'Literature review and proposal','Arithmetic Tensor Geometry in Field Theory','Boundary amplitudes, discrete spacetime, and group field theory',24.0)
p('<b>Which relations among boundary measurements survive coarse-graining?</b> An arithmetic constraint gives this question a sharp form. Two descriptions can agree to high numerical precision while differing on which boundary labels are compatible with a flat field.')
p('There are strong precedents for each ingredient. I found no paper in this targeted search that combines the specific stability estimates in [2] with gauge-invariant boundary data, refinement maps and a controlled sum over group field theory histories. A claim of priority would require further review.')
p('In the three-loop example, real correlations decay with distance. A test of the rational coefficients recovers a shared label at every finite length. Averaging over boundary shifts erases that trace.')
h('The Closest Precedents')
block('Arithmetic tensor geometry<br/>[1–5]','The new preprints assign costs to shared tensor indices, control approximation and compare number-field embeddings. Two December 13 preprints already apply parts of this work to quantum stabilizer rank. The opening for field theory concerns the constraints imposed by dynamics.')
block('Fields and geometry over p-adic domains<br/>[6–9]','Melonic tensor models already use p-adic time. Holographic networks on trees reproduce correlators of p-adic conformal theories. Garcia-Islas proposed a non-Archimedean spin foam model with discrete spacetime in 2004.')
block('Arithmetic and topology<br/>[10–13]','Integral lattices in quantum state spaces, arithmetic analogues of gluing, and entropy in arithmetic Chern-Simons theory each have a literature. Topology also constrains the states prepared by ordinary Chern-Simons path integrals.')
block('Spin foams and group field theory<br/>[14–22]','Finite groups, arbitrary 2-complexes, gauge-preserving coarse-graining, tensor-network states and relational observables are established starting points. A new result should explain what arithmetic data contribute to their analysis.')
tip('Start with a field on a finite 2-complex. Give its boundary tensor a precise arithmetic meaning, prove a compression bound and construct a failure case. Reserve the broader name <i>Arithmetic Tensor Field Theory</i> for a framework with specified fields, symmetries, dynamics and observables.','Recommendation')
p('<b>Scope.</b> This selective review covers 22 sources. Pages 3–5 give finite examples derived here and identify the external theorem used for the asymptotic bound. The examples establish mathematical properties of a representation. An observable physical effect remains an open question.',size=10.7,lead=13.55,col=mid)
end()
start(2,'01    /    Conceptual foundations','Arithmetic Structures in Field Theory','Coordinates, coefficients, and the cost of a tensor representation play different roles.')
h('The Domain of the Field')
p('Gubser and collaborators [6] study interacting tensor fields with p-adic time coordinates. Other work [7, 8] reproduces p-adic boundary correlations on a tree. A field on a p-adic domain can still take real or complex values.')
h('The Coefficients of an Amplitude')
p('An ordinary discrete complex can instead carry tensors with entries in a number field. A complex embedding gives amplitudes for a conventional calculation. Integral representatives permit additional tests such as reduction modulo a prime. Integral topological quantum field theories [10] give useful examples of the extra structure required to select these representatives.')
p('Arithmetic topology gives a different role to primes. Hirano, Kim and Morishita [11] use them in a gluing theory, and Chung and collaborators [12] calculate an entanglement entropy in this setting.')
h('The Cost of Reproducing Boundary Data')
p('Arithmetic tensor geometry [2] compares a tensor with representations constructed from shared indices by local linear maps. For a shared label with <i>d</i> values at a set <i>S</i> of planar points the reference cost is')
eq(r'w(S,d)=\Delta(S)\log_2 d,\qquad \Delta(S)=\frac{1}{2}\,\mathrm{perimeter}(\mathrm{conv}\,S).',1)
p('For two points use their distance, and for one use zero. The plane supplies a test geometry. Identifying distances with spacetime lengths, or costs with energy, would require an independent physical argument.')
h('A Discrete Tensor Field and Its Amplitudes')
p('One possible construction assigns a free module to each oriented edge of a finite interaction graph over a ring <i>R</i>. A variable tensor at a vertex has a factor for each outgoing edge and a dual factor for each incoming edge. Choose local weights to specify the dynamics.')
eq(r'\Phi_v\in\left(\bigotimes_{e\ \mathrm{out}} V_e\right)\otimes_R\left(\bigotimes_{e\ \mathrm{in}} V_e^\ast\right).',2)
p('In the lattice gauge example below, group labels are the dynamical variables. The tensors encode their weights. Both formulations allow contraction at an interface.',g=4)
tip('For unnormalized amplitudes choose compatible bases and a complete shared index <i>u</i>. Absorb measure factors into the pairing. Reduction modulo a prime then commutes with gluing whenever the coefficients and pairing are integral there.','First consistency test')
eq(r'A_{X\,\cup_\Sigma\,Y}(a,b)=\sum_{u} A_X(a,u)\,A_Y(u,b).',3)
end()
start(3,'02    /    A finite construction','Boundary Holonomies on a 2-Complex','Flat fields produce the abelian code tensors studied in Appendix A of [2].')
h('Field Variables and Weights')
p('Take a finite oriented 2-complex <i>X</i> with marked boundary cycles. Assign each oriented edge a value in the three-element field F₃. Reversing orientation changes its sign. Let <i>D</i> take the oriented sum around each face and let <i>B</i> take sums around the marked cycles. Write <i>a</i> for the edge labels. A vertex gauge transformation adds a coboundary to them. Both <i>Da</i> and <i>Ba</i> are unchanged.')
p('The field labels use arithmetic modulo three. We use a separate arithmetic modulo two for the rational weights. Write <i>R</i> for rationals with odd denominator. An element of <i>R</i> reduces modulo two to the parity of its numerator. With counting measure on edge labels, set')
eq(r'w(0)=\frac{3}{7},\qquad w(1)=w(2)=\frac{2}{7},\qquad A_X(b)=\sum_{a:\,Ba=b}\prod_f w((Da)_f).',4)
p('This is a classical finite gauge field with a positive local weight. It sums over all edge configurations. Dividing by a redundant gauge multiplicity that is a power of three has no effect on parity.')
h('Proposition 1.  The Support of the Reduced Amplitude')
p('Let <i>C</i> be the set of marked boundary values of flat fields. The amplitude reduces to the indicator of this linear code. The same is true of the probability tensor normalized by its total mass.')
eq(r'C=B(\ker D),\qquad A_X(b)\ \mathrm{mod}\ 2=\mathbf{1}_{C}(b).',5)
p('<i>Proof.</i> Every configuration with a nonzero face sum contains an even factor. Each flat configuration contributes one modulo two. For fixed <i>b</i> the flat fiber is empty or is a translate of the common kernel of <i>B</i> and <i>D</i>. The size of a nonempty fiber is a power of three and hence odd. The total mass reduces to the cardinality of <i>C</i>, also odd, so division by it preserves (5).')
h('A Topological Formula for Each Cut')
p('For a subset <i>S</i> of the marked cycles, let <i>V</i><sub>S</sub> be their span in first homology over F₃. Let <i>r</i> be the matrix rank over F₂ of the reduced tensor after grouping the labels on each side of the cut. Then')
eq(r'\log_2 r(S)=\dim_{\mathrm{F}_3}(V_S\cap V_{S^c})\,\log_2 3.',6)
p('<i>Derivation.</i> A flat field evaluates on cycles through a linear functional on first homology. Every such functional occurs, by linear extension from cycles to all edges. The projection of <i>C</i> onto <i>S</i> thus has size 3 raised to the dimension of <i>V</i><sub>S</sub>. The code cut rank equals the product of the two projection sizes divided by the code size [2, Appendix A]. Equivalently, the matrix breaks into disjoint all-ones blocks indexed by the shared functional on the intersection. This gives (6).')
tip('Subdivision that transports the marked homology classes preserves (6). The full real tensor may change. The Gaussian cut formula in [2] can convert these ranks into a geometric value once test positions are supplied.','Consequence')
end()
start(4,'03    /    A worked example','Three Boundary Loops and One Shared Label','A family of positive rational models can approach independent real boundary data while preserving an exact equality constraint modulo two.')
def branch():
    global y
    top=y+4;cy=top+57;cx=152
    pts=[(cx-77,cy+37,'a'),(cx+77,cy+37,'b'),(cx,cy-43,'c')]
    for x,t,z in pts:
        line(cx,cy,x,t,1.2,ink)
        for k in [1/3,2/3]: dot(cx+k*(x-cx),cy+k*(t-cy),2.3,'#FFFFFF')
        dot(x,t,3.0)
        tx(x+(-12 if z=='a' else 9),t+3,z,'I',13)
    dot(cx,cy,4)
    tx(cx+9,cy,'s','I',13)
    line(257,top+5,257,top+101,.55)
    para('<b>Figure 1.</b> Three cylinders meet at a common circle with holonomy <i>s</i>. Each arm contains <i>L</i> successive strips and ends on a separate boundary loop. Dots represent loops. Lines represent strips. The junction is a branched 2-complex, so a neighbourhood there is not a surface.',270,top+8,W-m-270,11.1,14.55,'S',mid)
    y=top+115
branch()
p('Give each strip one face. Its radial edge cancels from the abelian holonomy. Summing over this edge contributes a constant factor removed by normalization. The remaining transfer kernel is <i>K</i>, with diagonal entries 3/7 and off-diagonal entries 2/7. Let <i>J</i> be the all-ones matrix of order three and <i>P</i> the uniform projector.')
eq(r'K=(I+2J)/7,\qquad P=J/3,\qquad K^L=P+7^{-L}(I-P).',7)
p('Since each row sums to one, the common holonomy is uniform. Conditional on that holonomy the arms are independent. Their normalized joint distribution is')
eq(r'T_L(a,b,c)=\frac{1}{3}\sum_{s=0}^{2}(K^L)_{sa}(K^L)_{sb}(K^L)_{sc}.',8)
h('Two Measurements of the Same Tensor')
p('Summing over <i>c</i> yields <i>K</i><super>2L</super>/3. By (7), the probability that the first two loops agree exceeds the independent baseline by an exponentially small amount. In the chosen integral basis <i>K</i> reduces to the identity and division by three preserves parity. Thus')
eq(r'\Pr(a=b)-\frac{1}{3}=\frac{2}{3}\,7^{-2L},\qquad T_L(a,b,c)\ \mathrm{mod}\ 2=\mathbf{1}_{a=b=c}.',9)
def numeric_table():
    global y
    cols=[m+9,m+245,m+w-10]
    line(m,y,m+w,y,.65,ink)
    for i,r in enumerate([('Strips per arm','Excess agreement','Support modulo two'),('1','0.01360544','(0,0,0), (1,1,1), (2,2,2)'),('2','0.00027766','(0,0,0), (1,1,1), (2,2,2)'),('4','0.0000001156','(0,0,0), (1,1,1), (2,2,2)')]):
        for j,v in enumerate(r):tx(cols[j],y+14,v,'LB' if i==0 else 'S',10.2 if i==0 else 11.6,ink,'left' if j==0 else 'right')
        y+=20;line(m,y,m+w,y,.45,light)
    y+=10
numeric_table()
p('The limiting real tensor has every entry equal to 1/27. If <i>L</i> doubles at each step, the 2-adic limit of the kernel is the identity. Indeed, 7 squared equals 1 modulo 16, and each additional squaring gains another factor of two in the difference from 1. The model still assigns ordinary real probabilities to outcomes.')
tip('Replacing a strip by two copies of the same kernel changes the interaction. An exact subdivision must use factors whose product is the original kernel. Distinguishing the two operations is essential in a background-independent model.','Interpretation')
end()
start(5,'04    /    Conditional application','The Cost of Preserving the Boundary Relation','An elementary rank calculation covers one network. The two-error estimate in [2] gives a conditional bound for sums of networks with sparse parity errors.')
h('Numerical Accuracy Alone')
p('Let <i>U</i> be the uniform product tensor on three labels per site, with entries 1/27. Group <i>n</i> independent replicas into the same three sites. Set the strip length <i>L</i> equal to <i>n</i>. The product approximation uses no shared wires and has vanishing relative Frobenius error. With <i>x</i> = 7<super>−L</super>,')
eq(r'\frac{\|T_L^{\otimes n}-U^{\otimes n}\|_F^2}{\|T_L^{\otimes n}\|_F^2}=1-(1+6x^4+2x^6)^{-n}.',10)
p('To check (10), expand the squared norm in (8). Summing over each leg yields a factor of the corresponding entry of <i>K</i><super>2L</super>. Summing the nine cubes and dividing by nine gives (1 + 6<i>x</i><super>4</super> + 2<i>x</i><super>6</super>)/27. The inner product with <i>U</i> is 1/27. Tensor powers multiply these quantities. The limit uses growing strip lengths.')
h('A Separate Requirement on the Coefficients')
p('Place the three boundary sites at a unit equilateral triangle. A wire of dimension <i>d</i> contributes log₂ <i>d</i> to the cost. At each site apply a linear map to all its wire factors. Suppose a tensor <i>Z</i><sub>n</sub> over <i>R</i> is a sum of 2<super>o(n)</super> such networks. Require agreement with the parity of the replicated target except at <i>o</i>(3<super>n</super>) entries, measured against the size of the diagonal support.')
p('<b>Conditional corollary.</b> Assuming the “Lower bound per copy” corollary in [2, Section 1], at least one summand has total wire cost satisfying')
eq(r'\max_j\sum_{e\ \mathrm{in}\ j}\log_2 d_e\ \geq\ \frac{3n}{2}\log_2 3-o(n).',11)
p('<i>Proof.</i> Let <i>Y</i> indicate three equal ternary labels. Multiply <i>Z</i><sub>n</sub> by one odd common denominator, absorbing it into a local map in each summand. By (9) the difference from the replicated <i>Y</i> is even except on the error set. Subtract a tensor with entry one on each parity mismatch and zero elsewhere. The remainder is even. The correction has squared norm <i>o</i>(3<super>n</super>), while the squared norm of the replicated <i>Y</i> is 3<super>n</super>. This gives the decomposition in [2] with zero denominator bits and one bit of congruence. The triangle has half-perimeter 3/2, giving (11).')
p('<b>Independent check.</b> With a single network and exact parity, each flattening has rank at least 3<super>n</super> over the rationals because a maximal diagonal minor survives modulo two. The dimension product on the two crossing legs bounds this rank from above. Multiply all three inequalities. Each wire appears twice, giving (11) with no error term.')
tip('Average the tensors <i>T</i><sub>L</sub>(<i>a</i>, <i>b</i> + <i>u</i>, <i>c</i> + <i>v</i>) over all nine shifts <i>u</i>, <i>v</i> in F₃. Each term is a local relabeling. The average is exactly <i>U</i> because the first marginal is uniform. Individual lower bounds can disappear upon mixing. This example concerns boundary averaging. A sum over spacetime histories requires a separate analysis.','Failure under averaging')
end()
start(6,'05    /    Proposed manuscripts','Four Proposed Papers','Two papers can begin from the finite model. Further papers depend on a successful construction of amplitudes for varying complexes.')
def project(roman,title,status,txt):
    global y
    y+=3;line(m,y,W-m,y,.62,mid);y+=9
    tx(m,y+16,roman,'B',18.4)
    y+=para(title,m+42,y,w-42,14.4,16.8,'B')+5
    y+=para('<b>'+status+'.</b> '+txt,m+42,y,w-42,11.65,15.2)+10
project('I','Arithmetic Tensor Geometry on Finite 2-Complexes','Foundation','Fix a lattice of coefficients, a gauge quotient and an integral pairing. Develop (5)–(6) under gluing along full interfaces. Test whether a stability estimate for more general boundary codes follows from [2] or needs new arguments. Target a code with overlapping constraints beyond independent shared labels.')
project('II','Arithmetic Constraints on Coarse-Graining in Finite Gauge Theories','First application','Extend (7)–(11) to interacting models. Compare arithmetic preservation with the accuracy of Wilson loop correlations. For a quantum version fix the inner product, preparation and allowed operations. Determine whether changing an integral representative of a quantum state alters the test.')
project('III','Arithmetic Constraints in Group Field Theory','Conditional extension','Specify a group field on a product of finite groups, its diagonal symmetry, a propagator and an interaction. Derive the boundary amplitude from its diagrams [14, 17–19]. At a fixed perturbative cutoff track denominators from graph symmetries and compare diagrams sharing a boundary. Establish when the arithmetic relation survives summation. A restriction to diagrams with a common code is a useful first test.')
project('IV','Refinement and Relational Dynamics in Discrete Spacetime','Longer-term direction','Develop maps between boundary state spaces at different resolutions [20, 21]. Test independence from arbitrary labels and auxiliary coordinates. If a time-dependent result is claimed, select a relational clock and a corresponding observable [22]. Keep the existence of a continuum limit as a separate question.')
h('A Test for the Fourth Paper')
p('For a refinement of boundary <i>Γ</i> to <i>Γ′</i> and an embedding of the coarse states into the fine ones, a candidate consistency condition on amplitude functionals is',g=4)
eq(r'\mathcal{A}_{\Gamma}=\mathcal{A}_{\Gamma^\prime}\circ\iota_{\Gamma\to\Gamma^\prime}.',12)
p('Check this over the chosen coefficient ring and after reduction. A fixed Euclidean placement supplies a probe of the boundary. An intrinsic construction would have to transport or eliminate this placement while keeping the bound meaningful. Relabeling symmetry alone cannot ensure this.',g=6)
tip('Develop a book around the first two papers once they show how dynamics restrict the admissible tensor representations.','Editorial judgment')
end()
start(7,'06    /    Selected references','Primary Sources and Preprints','Each entry links to its source. Dates refer to preprints, including the two Hexagon reports.')
def refline(i,item):
    global y
    key,authors,short,title,year,where,url=item
    tx(m,y+9,'['+str(i)+']','LB',9.3,mid)
    x=m+26
    h1=para('<b>'+short+'</b> ('+str(year)+').  <i>'+title+'.</i>  <font name="L" size="8.5" color="#4E4E4E">'+where.replace(' ','&#160;')+'</font>',x,y,w-26,10.6,12.3)
    c.linkURL(url,(m,H-y-h1-2,W-m,H-y+2),relative=0,thickness=0)
    y+=h1+3.95
for i,r in enumerate(refs,1):
    if i in [1,6,10,14,20]:
        y+=2;line(m,y,m+w,y,.55)
        tx(m,y+12,{1:'TENSOR GEOMETRY AND QUANTUM INFORMATION',6:'NON-ARCHIMEDEAN MODELS',10:'ARITHMETIC AND TOPOLOGICAL FIELD THEORIES',14:'GAUGE MODELS, SPIN FOAMS AND GROUP FIELD THEORY',20:'REFINEMENT AND RELATIONAL OBSERVABLES'}[i],'LB',8.8,mid)
        y+=17
    refline(i,r)
y+=4
p('<b>Research status.</b> AI-assisted working note, prepared on 14 December 2026. Website, repository and arXiv searches were supplemented by reading relevant source passages. The calculations here do not independently verify the external theorems. The companion files include BibTeX and reproducible finite checks.',size=10.3,lead=12.3,col=mid)
end()
c.save()
