# Paper I · Partial Gauge Boundaries and Geometric Cost

**Candidate statement for M01 and X01.** This is a mathematical derivation for review. The counting argument and the constructive restriction below use elementary finite algebra. The geometric inequality assumes the ordinary spectral system and the code formula of E01. No general two-error stability result or Lean verification is claimed.

## Gauge data and the question

Use oriented edges over the ternary field, face map D, marked cycle map B, and counting measure on all edge assignments. For the weight 3/7 at zero flux and 2/7 elsewhere, reduction of the coefficient ring $R=\mathbb Z_{(2)}$ modulo two kills every nonflat assignment. Each nonempty flat fiber has size $3^{\dim(\ker B\cap\ker D)}$. Consequently the reduced boundary table is $T_C=\mathbf1_C$ for $C=B(\ker D)$. Its total mass is odd since $|C|$ is a power of three. The same conclusion holds after normalizing the exact table. This specializes the constant-multiplicity argument of Forney [1]. The label field stays ternary throughout.

If a complete set of edge variables is exposed at a join, the compatible flat assignments form a linear fiber product. Summing out the matched variables again gives the indicator of the projected solution space modulo two, by the same fiber count. Each shared weight must be counted once. A list of selected probes may omit a constraint needed at that join.

Suppose a test checks all boundary entries for certain values of **one** probe. How much of the cost of the full table survives? The missing values may form an arbitrary subset. The row projection has to be available as a local map at the tested site.

## A restriction using translations

Let $C\leq\prod_{i\in S}A_i$ be any subgroup of a product of finite abelian groups. A row at site $s$ fixes its single label and retains all choices at the other sites. Set $A=\pi_s C$, $N=|A|$. For nonempty $D_0\subseteq A$ of size $K$, let $U$ equal $T_C$ on those rows and zero elsewhere. Fix $I\subseteq S$ containing $s$ such that

$$
\pi_s\{c\in C:c_i=0\text{ for }i\notin I\}=A.
$$

Taking $I=S$ always works. A smaller set may lower the cost.

**Claim 1.** For each integer $m\ge1$, group the copies at each site. Over any field one can obtain $T_C^{\otimes m}$ by local linear maps from $U^{\otimes m}$ and one additional shared equality label on $I$ of size at most

$$
L_m=\left\lceil (N/K)^m(1+m\ln N)\right\rceil .
$$

**Proof.** Choose $L_m$ independent uniform translates of $D_0^m$ in $A^m$. A fixed row is missed with probability at most $\exp(-L_m(K/N)^m)$. The expected number of missed rows is at most $e^{-1}$. Fix a cover. Such translate covers are classical [2].

Lift each translating vector to $C^m$ supported on $I$. Conditional on the extra label, each site in $I$ adds its part of the lift to its output. This preserves the full code and translates the retained rows. At site $s$ keep a translated row only on its first occurrence in the ordered cover. Sum out the label locally. Each row now occurs exactly once, even in characteristic two. No site outside $I$ needs the label. This proves the claim.

## A finite resource bound

Place the distinct sites in the plane. Write $\Delta(J)$ for half the perimeter of the convex hull, with segment length and singleton zero as conventions. Put $d=\Delta(S)>0$ and $\theta=\Delta(I)/d$. Assume an ordinary spectral system over the residue field as in [3,4]. At these sites $\phi=2^{H/d}$ is multiplicative, additive on separate direct-sum blocks and monotone under local linear maps. It vanishes at zero and assigns one to a nonzero simple tensor. A shared label of size $L$ on $I$ has value $L^\theta$.

**Claim 2.** Suppose the reduced candidate table is a sum of $M\ge1$ local restrictions of products of shared labels on these sites. In product $j$ charge $W_j=\sum_e\Delta(e)\log_2 d_e$ for the support and dimension of each shared label. Allow $e_0$ discrepant entries on the checked rows. Then

$$
\boxed{\displaystyle
\sum_{j=1}^{M}2^{W_j/d}+e_0
\ \ge\ (K/N)^\theta\,2^{H(T_C)/d}.}
$$

**Proof.** By Claim 1, $\phi(T_C)^m\le L_m^\theta\phi(U)^m$. Taking $m$th roots and limits gives the desired lower bound on $\phi(U)$. Project the candidate onto the checked rows and correct the errors by at most $e_0$ simple tensors. A sum is obtained by locally folding a block direct sum, so its value is at most the sum of the individual values. This gives the upper bound on $\phi(U)$. The exponent is sharp in general. For a single shared equality label on $I$ with trivial factors elsewhere the restricted tensor is the same equality tensor on $K$ labels.

A sufficient condition is that the realization uses local maps and scalar coefficients over $R$ before reduction. Alternatively supply a residue decomposition directly at the claimed cost. Aggregate integrality alone gives no termwise map. For example, $(1/2)T+(1/2)T=T$ for an indicator T, while neither scalar reduces. This example identifies a failed proof step and leaves other approaches open.

## Four marked loops

Use one vertex, loops $a,b,c,d'$ and face words $ca^{-1}b^{-1}$ and $d'a^{-1}b$. The flat code is $(x,y,x+y,x-y)$, the familiar four-qutrit example [5]. Take $n$ independent copies and group the outputs at the corners of a unit square, so $N=3^n$. Any two labels determine the codeword. Singleton ranks are $N$ and balanced ranks are $N^2$ over every field. In a product of shared labels any nontrivial label common to sites $i,j$ forces $r_i r_j>r_{ij}$. Here every pair gives equality, so such a product cannot have this rank profile.

For E01 the three successive projection gaps have weights $1,2,1$ in units of $\log_2 N$. Their weighted sum is $2\max(|g_1|,|g_2|)$ along direction $g$. For independent standard normal coordinates the expected maximum is $2/\sqrt\pi$, by $2\max(|u|,|v|)=|u+v|+|u-v|$. The Gaussian prefactor $\sqrt{2\pi}/2$ in [4, Appendix A] gives $H(T_C)=2\sqrt2\log_2 N$. Any three sites containing the tested site suffice for $I$, since the omitted label can be set to zero. Thus

$$
M\,2^{\max_j W_j/2}+e_0\ \ge\
(K/N)^{(2+\sqrt2)/4}N^{\sqrt2}.
$$

For $K/N$ bounded below by a positive constant, $e_0=o(N^{\sqrt2})$ and $M=2^{o(n)}$, the largest cost is at least $2\sqrt2\log_2N-o(n)$. The result concerns complete rows. An equally large collection of arbitrary entries can contain only zeros, which a zero table reproduces for free. A free choice among $NK$ simple terms also reproduces all retained rows with no shared wires.

**Ordinary control.** For one product of pairwise wires on the four corners, the checked table has rank $KN$ across each balanced cut, being a partial permutation matrix. Errors reduce this by at most $e_0$. When $e_0<KN$, write $b=\log_2(KN-e_0)$. If $P,Q$ are the total log dimensions on sides and diagonals, the two axial cuts give $P+2Q\ge2b$ and the opposite-corner cut gives $P\ge b$. Hence $W\ge(1+1/\sqrt2)b$. This is stronger for a single exact network. With many alternatives the cuts can select different summands.

**A test that separate cuts miss.** Let $N=9$, $K=8$ and allow one erroneous entry in the retained rows. Offer two alternatives, the horizontal and vertical perfect matchings of the square. Each uses two side wires of dimension nine. Either matching has singleton cut capacity nine. For every balanced cut, at least one matching has capacity 81. Thus the usual separate upper bounds on flattening ranks all permit the proposal. The joint inequality excludes it, since

$$
2\cdot 9+1=19 < (8/9)9^{7/5} < (8/9)^{(2+\sqrt2)/4}9^{\sqrt2}.
$$

The first strict inequality follows from $19^5<8^5\cdot9^2$. This comparison isolates a limitation of separate cut bounds. It makes no claim against other algebraic tests.

The bound estimates a chosen representation cost. It needs no physical interpretation of the site coordinates and implies no ordinary approximation tolerance. Its error budget concerns entries after reduction. The case of an arbitrary complex decomposition with only aggregate integrality, general overlapping codes under simultaneous norm and divisibility errors, and any assertion of priority remain open in this review.

## Sources and checks

1. G. D. Forney, Jr., [Codes on graphs: Models for elementary algebraic topology and statistical physics](https://arxiv.org/abs/1707.06621), Theorem 6.
2. B. Bollobás, S. Janson and O. Riordan, [On covering by translates of a set](https://arxiv.org/abs/0910.3815), Corollary 3.2.
3. OpenAI, [Euclidean geometry in the asymptotic spectrum of tensors](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/README.md), November 2026 edition.
4. OpenAI, [Arithmetic tensor geometry](https://raw.githubusercontent.com/openai/math/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex), §1 and Appendix A, December 2026 edition. The two-error estimate E02 is outside the proof above.
5. D. Goyeneche et al., [Absolutely maximally entangled states, combinatorial designs, and multiunitary matrices](https://doi.org/10.1103/PhysRevA.92.032316), Physical Review A 92, 032316 (2015), equation (11).

Run `python3 check_rows.py` from this directory to test the finite constructions. The tests do not compute a spectral system or certify an asymptotic theorem.
