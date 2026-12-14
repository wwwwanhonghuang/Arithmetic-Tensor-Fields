from catalogue import refs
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
out='build/ATF_Round_1_Review.pdf'
c=canvas.Canvas(out,pagesize=A4,pageCompression=1)
c.setTitle('Arithmetic Tensor Fields and Quantum Spacetime | Round 1')
c.setCreator('OpenAI')
c.setSubject('Literature and originality review for Papers I–IX')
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
    s=re.sub(r'([∈⊆ℤℚℝ⟂↦⊗∉∅⊕∥∨∧∘𝔽₀₁₂₃₄₅₆₇₈₉⁻ⁿℓχ∆∑∙∼≡→≥≤∩≠↔ℂΣαΓ⊥√])',r'<font name="Symbols">\1</font>',s)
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
    tx(m,H-27,'ARITHMETIC TENSOR FIELDS     /     ROUND 1     /     STAGE 0','LB',8.1,mid)
    tx(W-m,H-27,str(pg)+'     /     15','LB',8.4,mid,'right')
    c.showPage()
start(1,'Round 1     /     Stage 0      •      Literature and originality review','Arithmetic Tensor Fields and Quantum Spacetime','Physical Realizability, Refinement, and Reconstruction',22.8)
p('This review evaluates the proposed eight-part book and a separate ninth study on formal language. It asks which results can already be obtained from the literature and where a new theorem would change the answer to a question in physics or computation.')
h('The Central Question')
p('Suppose two microscopic descriptions agree on observable probabilities to any prescribed accuracy. If one must also preserve an exact arithmetic relation under gluing or refinement, how much additional structure must the description retain?')
p('The most promising first comparison is between the smallest realizations allowed by three requirements. One asks for an accurate prediction, another also preserves a finite residue, and the third demands an exact identity across scales. A result would be physically informative if the allowed operations or the observable algebra explains why the extra requirement matters.')
tip('Begin with finite models. Keep the common mathematical framework provisional until it can distinguish genuine constraints on a realization from changes of coordinates, summation convention or measurement.','Recommendation')
h('What the Review Changes')
block('Existing mathematics','Flat-sector counting and the cut ranks of abelian codes already follow from established results and the cited arithmetic tensor geometry preprint [2, 23, 44]. They are useful checks on later definitions.')
block('Strongest physics lead','Compare admissible refinements of a specified transfer process. Then examine which boundary relations survive summing group field theory diagrams with their actual weights [14, 33, 37–39, 52].')
block('Strongest language lead','Measure the cost of representing all possible strings by a shared network. A grammar can be unambiguous on every string and still have exponentially many global choices [40–42, 56, 59–64].')
block('Claim to defer','An intrinsic theory of emergent spacetime would require dynamics, operational observables and a justified limit. The finite examples in this review alone supply none of those conclusions.')
p('<b>Scope.</b> This AI-assisted research assessment was prepared for Wanhong Huang. The name Arithmetic Tensor Field (ATF) is provisional. The review makes no claim of priority, a new established discipline or a completed Lean verification of the proposed theory.',size=10.8,lead=13.6,col=mid)
end()
start(2,'Programme assessment     /     Papers I–IX','Originality by Paper','Short descriptions identify each proposed paper. The last column describes what would distinguish a contribution from earlier work.')
def row(a,b,d,head=False):
    global y
    line(m,y,W-m,y,0.55,mid if head else light)
    y+=8
    f='LB' if head else 'S';fs=9.15 if head else 11.1;ht=11.2 if head else 13.7
    sizes=[para(a,m,y,99,10 if head else 10.9,ht,'LB'),para(b,m+108,y,172,fs,ht,f),para(d,m+292,y,w-292,fs,ht,f)]
    y+=max(sizes)+8
row('PAPER','CLOSEST PRECEDENT','DISTINGUISHING RESULT',True)
row('I   Foundations','Graph partition functions, code realizations and geometric tensor measures [1, 2, 23–26].','Specify which contractions preserve arithmetic information and how the cost changes for overlapping constraints.')
row('II   Physical realizability','Galois obstructions, exact gate sets and gauge-sector choices [28–32, 53].','Separate two preparation costs for a justified class of operations, with the physical readout held fixed.')
row('III   Refinement','Stochastic roots, equal-input kernels and channel divisibility [33, 34, 52].','Quantify the memory or coefficient field needed for repeated identical steps at increasing resolution.')
row('IV   Renormalization','Gauge-aware coarse graining and network truncation [16, 20, 21, 35].','Compare observable error with loss of residue information across a compatible family of scales.')
row('V   Group field theory','Finite groups, spin foam amplitudes and melonic expansions [14–19, 37–39].','Derive a survival or cancellation rule for boundary data from a specified perturbation series.')
row('VI   Background independence','Cylindrical consistency, relational observables and convergence conditions [20–22, 36].','Determine whether a proposed constraint descends to equivalent descriptions of a discrete history.')
row('VII   Geometry','Graph entropy models, homological codes and group states [13, 45, 48, 50].','State which geometric quantities are determined by observations after external placement is removed.')
row('VIII   Reconstruction','Boundary maps, inverse networks and latent tree models [46, 47, 49, 55, 71].','Give a pair of indistinguishable interiors and determine which added measurements separate them.')
row('IX   Language','Huang’s draft, factor graph grammars and weighted automata [40–43, 56–64].','Prove a cost-preserving translation for a named grammar class or identify a precise obstruction to one.')
tip('I–IV can stand on finite results. V–VI require a genuine field-theoretic construction. VII–VIII depend on the information that observers may obtain. IX can proceed independently once the common composition rules are precise.','Dependency assessment')
end()
start(3,'Source audit     /     Arithmetic tensor geometry','What the Source Theorems Cover','A distinction between two results in the December 2026 manuscript determines which proposed extensions need proof.')
h('Exact Cost for Abelian Codes')
p('For a subgroup C of a finite product of abelian groups, write 1<sub>C</sub> for its indicator tensor. Flatten this tensor to a matrix across a subset S of the sites and its complement. Appendix A of [2] gives its rank over any field, also for an affine translate of C.')
eq(r'r_C(S)=\frac{|\pi_S C|\,|\pi_{S^c}C|}{|C|}.',1)
p('The manuscript integrates the logarithm of this rank over cuts from Gaussian projections of a fixed Euclidean placement. The result evaluates the geometric functional in its stated setting. In coding theory, the same quotient measures the state space required at an interface [44]. The placement in this calculation is an input. The formula supplies no independent prescription for its physical coordinates.')
h('Stability Under Two Kinds of Error')
p('The planar estimate in [2] starts with a product Y of shared indices. In the decomposition below, Z is the proposed representation, G accounts for exact divisibility and L is measured in the ordinary Frobenius norm.')
eq(r'Y=Z+G+L,\qquad Z\in 2^{-b}\mathbb{Z}^{D},\quad G\in 2^q\mathbb{Z}^{D},\quad b\geq 0,\quad q\geq 1.',2)
p('Here D counts all entries. For independent copies, useful sufficient asymptotic hypotheses include b/q tending to zero and the relative norm of L tending to zero. The finite estimate in [2] has a further explicit error threshold. Extending this stability statement to arbitrary code indicators would require a separate argument.')
h('Priority and Verification')
p('The Euclidean construction [1] and the adelic comparison [3] serve different purposes. The latter controls discrepancies between places using height assumptions. Three recent quantum-information preprints [4, 5, 67] already apply this line of work to stabilizer rank. Their approximation conclusions depend on stated inputs. Two carry explicit primarily AI-generated text labels [4, 5].')
tip('The finite Euclidean development [65] has a different scope from the general arithmetic estimates. The family 382 documentation [66] explicitly excludes general tensor bounds from its Comparator statements. Independent checks of named challenges [69] establish no broader equivalence.','Lean status')
p('Use exact theorem identifiers, versions and hypotheses for each imported result. Until a matching formal proof has been checked, mark the dependence on [2] or [3] in the corresponding claim.',size=11.1,lead=14)
end()
start(4,'Paper I     /     Mathematical foundations','Boundary Codes and Gluing','The simplest bridge from gauge configurations to arithmetic tensors is already explained by coding theory.')
h('The Finite Example')
p('Take an oriented finite two-complex. Let a assign one of three residues to each edge. The matrix D records face sums and B records measured loop sums, both over the field of three elements. The weights below are rational numbers with odd denominators. Only the coefficients are reduced modulo two. The edge labels retain their three values.')
eq(r'A(b)=\sum_{a:\,Ba=b}\prod_f w((Da)_f),\qquad w(0)=3/7,\quad w(1)=w(2)=2/7.',3)
p('Every nonflat assignment contributes zero modulo two. Each nonempty flat fiber is a translate of the common kernel of D and B. Its size is a power of three, hence odd. With counting measure, this yields')
eq(r'A(b)\;\mathrm{mod}\; 2=\mathbf{1}_{C}(b),\qquad C=B(\ker D).',4)
p('Forney’s Theorem 6 [23] gives the underlying count for finite abelian normal realizations. Equation (1) then applies. A definition of ATF based solely on (3)–(4) would specialize two existing ideas.')
h('Information Needed at an Interface')
p('For two pieces with a common label s, ordinary gluing sums the product of their boundary weights over s. Reduction commutes with this finite operation if the pairing and all coefficients admit reduction. A later division by an even normalization factor can invalidate that argument. If one records only the support, two matching internal labels and one matching label can also become indistinguishable.')
p('Connection matrices and tensors [24–26] already study ranks obtained by gluing fragments. A useful comparison must specify whether the labels are ordered, which fragments are admissible, the ground field and the exact pairing. Integral TQFT [10] also cautions against assuming unrestricted tensor-product behavior for lattices.')
h('A More Demanding Control')
p('Use the four-coordinate code (x, y, x + y, x − y) over the ternary field, familiar from maximally entangled states [70]. Each single-coordinate cut has rank 3 and every two-against-two cut has rank 9. Thus no product of independent shared indices realizes this entire rank profile up to local isomorphisms.')
tip('Any shared factor meeting i and j contributes positively to log r(i) + log r(j) − log r(ij). Here every such difference vanishes. A stability estimate for this example would have to address overlapping constraints.','Why this test matters')
end()
start(5,'Paper II     /     Physical realizability','When Arithmetic Structure Is Physical','A physical restriction needs an operational origin. A change of basis provides a quick test of the claim.')
h('Different Uses of Arithmetic')
block('Where a field lives','Non-Archimedean field models and holographic constructions [6–9] change the underlying domain, geometry or representation theory. The finite example here changes the arithmetic used to inspect coefficients.')
block('Which amplitudes exist','Integral topological theories [10], arithmetic Dijkgraaf–Witten theory [11] and arithmetic Chern–Simons entropy [12] provide distinct precedents. Each has its own space of fields and gluing rules.')
block('Which operations exist','Constraints on Hermitian realizations of Galois conjugates [28, 29] and exact gate synthesis [30, 53] tie algebra to specified classes of physical operations. This is the closest methodological comparison.')
h('A Basis Test That Fails')
p('Represent a maximally entangled pair of four-level systems by the coefficient matrix I₄/2. Apply a local orthogonal transformation H₄/2 on one side, where H₄ is the real Walsh matrix with entries ±1. The new coefficient matrix is H₄/4. Clearing denominators and taking primitive integer representatives gives')
eq(r'I_4\;\longmapsto\;H_4,\qquad \mathrm{rank}_{2}(I_4)=4,\quad \mathrm{rank}_{2}(H_4)=1.',5)
p('All signs coincide modulo two. Entanglement is unchanged by the local transformation. Consequently, the residue rank cannot be an invariant of the physical state under all local unitaries. Primitive normalization does not resolve the ambiguity.')
h('An Operational Comparison')
p('An exact gate family with coefficients and inverses integral at the chosen prime can justify a narrower question. Multiqutrit Clifford-cyclotomic synthesis [53] supplies one candidate. The analogous qubit setting [30] already allows division by two. Preparation, ancillas, measurement, discarding and conditioning must be checked separately. For example, conditioning on seven equiprobable outcomes out of nine can introduce a denominator of seven even though the unconditioned probabilities have denominator nine.')
tip('Fix the observable algebra and compare the minimum resources for preparations with the same observable tolerance. Gauge constraints affect the meaning of a subsystem [31, 32]. A tensor wire dimension requires a separate conversion to communication or correlation cost [27, 68].','Criterion for Paper II')
end()
start(6,'Papers III–IV     /     Refinement and renormalization','Exact Refinement and Finite Precision','A single transfer process distinguishes three questions about a continuum approximation.')
p('Let J be the three-by-three all-ones matrix, P = J/3 and K(t) the stochastic kernel below. For t = 1/7 its entries are exactly the weights of (3). Equal-input kernels, roots of stochastic matrices and quantum channel divisibility have extensive prior work [33, 34, 52].')
eq(r'K(t)=P+t(I-P),\qquad K(s)K(t)=K(st),\qquad K(7^{-1/n})^n=K(1/7).',6)
h('The Source of a Cost')
p('For an exact rational implementation, consider n identical substeps S on D internal states and an injective linear encoding E of the three states. Require the entire encoded state to be restored at the end, as in (7). Observing the correct result after a final projection is a weaker requirement.')
eq(r'S^n E=E K(1/7).',7)
p('The spectrum of S must contain an eigenvalue whose nth power is 1/7. Its reciprocal has degree n by Eisenstein’s criterion applied to Xⁿ − 7. There must also be a distinct factor accounting for the eigenvalue 1 of Sⁿ. Thus D is at least n + 1 and at least 3. This elementary check depends on exact repetition and rational coefficients. It makes no use of [2].')
h('Which Precision Changes the Answer')
block('Ordinary approximation','Odd denominators allow dense rational choices t near the desired real root. For a fixed n, arbitrarily small real error alone can be reached in dimension three.')
block('One binary digit','Both numerator parities occur arbitrarily close to a real number. For odd denominators, K(t) reduces to I for odd numerators and P for even ones. One can retain the first digit at arbitrarily small real error.')
block('Further digits','For even n and odd numerator and denominator, tⁿ is 1 modulo 8. Yet 1/7 is 7 modulo 8. The scalar construction cannot meet that precision. In fact the residues already differ modulo four. A larger hidden state space might change the answer.')
tip('Investigate the minimum dimension with a recoverable stochastic encoding and a specified congruence. Separately test whether choices for different n compose. A sequence of independently fitted roots does not establish a renormalization flow or universality [16, 20, 21, 35, 54].','Most promising comparison')
end()
start(7,'Papers V–VI     /     Group field theory and spacetime','From Individual Diagrams to Dynamics','Which boundary information survives a sum over discrete histories? The answer depends on the graph rules.')
h('What Is Already Available')
p('A group field theory (GFT) can generate spin foam amplitudes in a Feynman expansion [17, 37]. Finite-group versions, holonomy formulations and their coarse graining are established [14–16]. The literature also connects GFT states and observables to tensor networks [18, 19]. Earlier work even proposes non-Archimedean spin foam models [9].')
h('The First Calculation to Demand')
p('Choose a finite group, interaction, gauge projector, propagator, boundary convention and perturbative order. Extract the actual coefficients, including symmetry factors. For finitely many diagrams with a common boundary, write the amplitude as a sum of tensors A with rational coefficients c. Assume each tensor has odd denominators. For nonzero c let v₂(c) be the exponent of two in its factorization, allowing negative values.')
eq(r'T=\sum_\Gamma c_\Gamma A_\Gamma,\qquad m=\min_{c_\Gamma\ne 0}v_2(c_\Gamma),\qquad \overline{2^{-m} T}=\sum_{v_2(c_\Gamma)=m}\overline{A_\Gamma}.',8)
p('A bar denotes reduction modulo two. At least one coefficient must be nonzero. Identical residues cancel in pairs. Different code supports may yield a sum with no subgroup interpretation. When the displayed residue vanishes, later digits can matter. The rescaling also has to be reconciled with any physical normalization.')
h('A Test Where Counting Can Mislead')
p('The unit-weight rooted rank-three melonic counting series satisfies F = 1 + tF⁴ under the usual colored-tree convention [38]. In characteristic two, F⁴ = F(t⁴). The odd coefficients occur at orders 0, 1, 5, 21 and so on. To turn this count into a statement about a GFT [39] one would have to prove both the required graph weights and a common boundary residue, or compute their variation.')
p('For example, take two copies of the same nonzero boundary tensor. Their unnormalized sum vanishes after reduction modulo two. Averaging first gives back the original tensor. An apparently innocuous choice of normalization reverses the conclusion.')
h('What Background Independence Would Require')
p('Test boundary relabeling and compare distinct refinement paths with compatible embeddings [20, 21]. Remove any auxiliary Euclidean placement from intrinsic claims. A relational clock must be specified to interpret an observable dynamically [22].')
tip('Bruno and collaborators [36] identify assumptions under which strong convergence leads to a topological theory. Their distributional alternative makes the choice of convergence consequential. A finite residue identity alone says nothing about that choice.','Continuum limit')
end()
start(8,'Papers VII–VIII     /     Geometry and reconstruction','What Boundary Data Determine','The choice of boundary observable determines which features of an interior can be reconstructed.')
h('A Failure of Uniqueness')
p('Compare the two ternary boundary codes below. The first is the common-value constraint produced by two faces equating three marked loops. A single face imposing a vanishing sum gives the second.')
eq(r'C_1=\{(x,x,x)\},\qquad C_2=\{(x,y,z):x+y+z=0\}.',9)
p('They have 3 and 9 boundary triples respectively. In both cases (1) gives rank 3 for every nontrivial cut. All geometric costs obtained from that cut formula agree for every common placement. The full supports are different. Recovering a unique interior from those costs would therefore fail even before a metric had been specified.')
h('A Positive Result With Additional Data')
p('In the three-arm model, choose a uniform central label and propagate it independently through arms of lengths lᵢ with kernel K(1/7). Let Wᵢ be the nontrivial unit complex character of the observed ternary label at end i. It is an eigenfunction of the single-step kernel with eigenvalue 1/7.')
eq(r'd_{ij}=-\log_7\,\mathbb{E}[W_i\overline{W_j}]=l_i+l_j,\qquad l_1=\frac{1}{2}(d_{12}+d_{13}-d_{23}).'.replace('\\frac{1}{2}','\\frac{1}{2}'),10)
p('This is the additive-distance method for a known latent tree [55]. Every arm length gives the same equality support after reduction modulo two. The real correlation instead resolves the lengths, provided the transition scale and tree model are fixed. A length in steps has no automatic interpretation as a physical distance.')
p('There is a practical limitation. For equal arms of length L, the excess correlation is 7<super>−2L</super>. An average of independent bounded readings has ordinary statistical fluctuations of order one over the square root of sample size. Resolving this small signal with that estimator costs on the order of 7<super>4L</super> readings at fixed precision relative to the signal.')
h('A Better Inverse Question')
p('For a linear boundary code C, append a measured label u·z to each original tuple z. The rank separating this label from all originals equals the size of its image. Rank one tests whether u annihilates C. Such probes can recover marked linear relations. They supply new measurements and require an explicit allowance for them [50, 71].')
tip('Distinguish boundary support, cut profile, correlation data and a chosen geometric model. Compare spin-network degeneracies [46], inverse results with a fixed planar graph [47], graph entropy representations [48] and observable algebras on fixed lattices [49, 72].','Interpretive boundary')
end()
start(9,'Paper IX     /     Prior work and scope','From GFT Linguistics to Formal Languages','Huang’s earlier draft [56] already proposes a relation between grammar, interaction and recognition. A new paper needs to identify a measurable consequence of that relation.')
h('Continuity With the Earlier Draft')
block('Grammar and activation<br/>Pages 17–18','Sections 3.1–3.2 place rules in the action, pairings and interaction tensors. A finite example can represent an active rule set by a mask. A symmetry-breaking claim would require an action of a group and an account of what breaks its symmetry.')
block('Order and composition<br/>Page 19, equation 22','A symmetric product of unlabelled excitations loses word order. Specify ordered terminal positions or typed boundary ports. A simple diagnostic is a grammar that accepts <i>ab</i> and rejects <i>ba</i>.')
block('Interpretation<br/>Page 20, equation 23','An interpreter-dependent quadratic score is distinct from the state of the interpreter. To obtain a probability, specify normalization and a positive effect bounded by the identity.')
block('Recursion and histories<br/>Pages 48–52','Sections 5.1–5.2 motivate recursion and a correspondence with computational histories. Separate completeness of a history encoding from cancellation of its weights. Start with a bounded forest.')
h('The Cancellation Test')
p('Give one string exactly two accepting parses. Boolean disjunction says it is accepted. Counting gives two. Reducing that count modulo two gives zero. Assigning weights +1 and −1 also gives zero in a signed sum. Therefore the unrestricted inference from a vanishing total amplitude to rejection is false.')
p('Semiring parsing [60] already explains how different choices of addition and multiplication change the meaning of a derivation. Formal languages over the two-element field [63] treat parity operations directly. Ring-valued automata also have their own learning theory [64].')
h('A Distinct Contribution')
p('Weighted automata, low-rank tree representations and factor graph grammars [40–43, 61, 62] supply close comparisons. Huang’s recent work [57, 58] also addresses translations and compression of histories. The proposed paper should identify the exact resource preserved by translation and the semantic information lost when coefficients change.')
tip('Keep IX independently readable. A result about finite formal languages could justify a later computational linguistics study. A claim about human interpretation would still need a task, data and a validation protocol.','Editorial recommendation')
end()
start(10,'Paper IX     /     A discriminating example','One Parse per String, Many Global Choices','A small grammar makes it possible to test whether a proposed complexity claim measures the grammar, its expansion or the distributed representation of its output.')
h('The Complete Recognition Table')
p('Take a tuple grammar with a base tuple of three empty strings. Each step prefixes a chosen bit to all components. An output rule joins them in order with two separators. Before inserting separators the generated tuples form the language below. Multiple context-free grammars support this synchronization [59].')
eq(r'\mathcal{L}=\{(u,u,u)\mid u\in\{0,1\}^{*}\},\qquad T_n(u,v,w)=\mathbf{1}_{u=v=w}.',11)
p('At common block length n, every accepted word has a unique parse. There are still 2ⁿ accepted words and the full table admits a sum of 2ⁿ simple tensors. Each summand fixes all three outputs locally. An uncharged global choice of summand can therefore hide the entire synchronization cost.')
h('A Conditional Bound for a Specified Architecture')
p('Place one block at each vertex of a unit equilateral triangle. Within each of M alternatives allow pairwise indices of dimensions d along the edges and arbitrary local maps. Write W for the sum of log₂ d over the wires of an alternative. The direct-sum argument of [2] gives the following asymptotic comparison under its planar hypotheses.')
eq(r'\max_j W_j+\frac{3}{2}\log_2 M\ \geq\ \frac{3}{2}n-o(n).',12)
p('The exact table has geometric value 3n/2 by the half-perimeter formula. Taking a direct sum before mapping to the common output allows a surcharge of at most (3/2) log₂ M. For the two-error version use (2) with b/q tending to zero and a residual norm small compared with the square root of 2ⁿ. This is a conditional application of existing theory. Compare simpler diagonal slice-rank arguments [51] before claiming a stronger result.')
p('For n = 4, the 16 accepted strings are scattered among 4,096 triples. The expansion into 16 local product terms has zero pairwise cost per term. The charge for the choice among terms is exactly six in the units of (12), accounting for the full geometric value.')
h('Two Ways to Misread the Test')
p('<b>Accuracy.</b> An always-reject classifier has accuracy 1 − 2<super>−2n</super> on uniform triples. It misses every positive. Its Frobenius error relative to the exact table is one. For binary outputs the relative error tends to zero precisely when the number of disagreements is little-o of 2ⁿ.')
p('<b>Cost.</b> Equation (12) concerns a representation at three specified sites. Inferring a lower bound on parsing time, grammar size or memory would require a separate compilation theorem controlling the number of alternatives, the cost of local tables and the treatment of shared subparses.')
end()
start(11,'Review method     /     Evidence and reproducibility','What Has Been Checked','The companion contains the reference register, a reusable bibliography, finite tests and the unchanged Lean pilot.')
h('How Sources Were Selected')
p('This targeted review covers 72 sources through 14 December 2026. Searches combined the exact name of arithmetic tensor geometry with group field theory, spin foams, weighted grammars and automata. Adjacent searches covered integral gauge models, connection matrices, Markov roots, quantum synthesis, inverse problems, code states and finite-field parsing.')
p('Priority went to primary manuscripts, formalization notes and the closest earlier constructions. Selected results were checked against theorem statements. Other sources were screened by abstract or catalogue entry. The review is selective and does not independently audit all proofs.')
h('Evidence Levels')
block('Existing Lean pilot','Lean 4.36.0 accepted the unchanged file Boundary.lean in this review. It checks the walk formula, row totals, odd denominators and equality parity of three arms of arbitrary lengths. The four printed declarations report propext and Quot.sound.')
block('Finite computations','The companion script enumerates boundary examples, cuts, a change of basis, diagram counts and a language table. It uses integer or rational calculations. The tests reproduce specific examples and do not establish general theorems.')
block('Mathematical deductions','The kernel calculation, cancellation examples and inverse tests are deductions included for screening. They remain separate from any formally verified ATF result. They carry no claim of priority.')
block('External dependencies','Equations (1) and (12) depend on the exact scope of [2]. The Lean pilot imports the standard library and does not formalize those theorems, general gauge complexes or grammar semantics.')
h('What Would Change the Recommendation')
p('An existing theorem with the same admissible maps, precision and cost would make a proposed contribution a worked example. If a basis change defeats a claim, identify the operations that justify the restriction or narrow the physical interpretation.')
tip('The review found close results in all nine areas. No direct match for the entire programme was identified. Individual theorems still require priority checks.','Search limit')
end()
start(12,'Decision record     /     Stage 0 stopping point','Eight Rounds With Manual Effort Changes','This schedule groups consecutive stages that share an effort level. Each round stops before the next effort change.')
def rr(n,stages,effort,description):
    global y
    line(m,y,m+w,y);y+=9
    for dx,t in [(0,'Round '+n),(71,stages),(141,effort)]:tx(m+dx,y+11,t,'LB',10.8,ink)
    y+=max(13,para(description,m+211,y,w-211,11.7,14.6))+10
for dx,t in [(0,'ROUND'),(71,'STAGE'),(141,'EFFORT'),(211,'SCOPE AND STOPPING POINT')]:tx(m+dx,y+10,t,'LB',8.6,mid)
y+=17
rr('1','0','Ultra','Review prior work and originality for Papers I–IX. Completed in this report.')
rr('2','1–2','Max','Unify the mathematical foundations. Settle definitions, axioms, notation and the dependency map.')
rr('3','3–4','Ultra','Propose theorem statements and competing approaches. Look for counterexamples and hidden assumptions.')
rr('4','5–6','Max','Develop the proofs and implement the selected formal statements in Lean.')
rr('5','7','Ultra','Independently audit the proof dependencies and compare Lean statements with the intended claims.')
rr('6','8–9*','Max','Interpret the verified results for physics and language. Draft manuscripts within the scope of those results.')
rr('7','10','Ultra','Review the papers for technical errors, originality and consistency across the book and standalone study.')
rr('8','11','High','Compile the LaTeX, check figures, equations and references, and prepare the final files.')
p('* Stage 8 was omitted from the supplied sequence. Its inclusion with Stage 9 at Max is provisional. No work on that stage has begun.',size=10.9,lead=13.8,col=mid)
h('Decision for the Next Round')
p('The next task is the common mathematical specification, provisionally called P00. It should identify the information shared across domains and keep each domain’s requirements explicit. In particular, a positive stochastic kernel, a coherent amplitude and a Boolean acceptance predicate have different composition rules.')
p('Test the specification against cancellation, the basis change on page 5 and the indistinguishable cut profiles on page 8.')
tip('Round 1 ends here. The next effort setting is Max for Stages 1–2. Paper drafting remains on hold through the proof and statement audit.','Handoff')
end()
def refline(i,item):
    global y
    key,authors,short,title,year,where,url=item
    from html import escape
    tx(m,y+9,'['+str(i)+']','LB',9.0,mid)
    x=m+27
    h1=para('<b>'+escape(short)+'</b> ('+str(year)+').  <i>'+escape(title)+'.</i>  <font name="L" size="8.15" color="#4E4E4E">'+where.replace(' ','&#160;')+'</font>',x,y,w-27,10.85,12.8)
    c.linkURL(url,(m,H-y-h1-1,W-m,H-y+1),relative=0,thickness=0)
    y+=h1+5.55
for pgno,heading,sub,lo,hi in [(13,'Tensor Geometry and Field Theories','Each reference links to the cited source. For arXiv entries the year identifies the initial posting. The cited results may appear in a later revision.',1,24),(14,'Realization, Dynamics and Inverse Problems','Publication dates and repository dates may differ. The source register identifies the relevance of each work to the proposed papers.',25,48),(15,'Reconstruction, Language and Verification','The recent preprints, author manuscripts and repository notes are cited for their stated content. Their inclusion carries no endorsement of their results.',49,72)]:
    start(pgno,'References     /     '+str(lo)+'–'+str(hi),heading,sub,23.3)
    for n in range(lo,hi+1):
        if n in (lo+8,lo+16):
            y+=2;line(m,y,W-m,y);y+=6
        refline(n,refs[n-1])
    end()
c.save()
