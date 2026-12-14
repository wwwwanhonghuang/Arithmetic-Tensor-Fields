# Gauge-invariant face refinement and the effect of closed strands

**Papers V and VI. Results for review.** A local insertion can have less effect on the retained boundary than its isolated transfer matrix suggests. This note gives a test on finite two-complexes and an exact example in one connected Wick graph of Paper V. The general proofs are written arguments. The executable checks cover finite instances. No assumption about a spacetime metric is required.

## An explicit comparison of cells

Write $G=\mathbb F_3$, $R=\mathbb Z_{(2)}$, $z=1/7$ and $\nu=\nu_2$, with $\nu(0)=\infty$. Give a finite oriented two-dimensional cell complex an exposed subgraph. Assign $G$-valued variables to its edges. A gauge transformation adds the difference of a vertex function at the ends of each edge. The oriented sum $u_f$ around a face is invariant. Give face $f$ the weight

$$
 W_{z^{a_f}}(u_f)=1+z^{a_f}(3\mathbf1_{u_f=0}-1),\qquad a_f\in\mathbb N_{>0}.
$$

The integers $a_f$ are weights in the exponent. A geometric interpretation as areas would be an extra modeling choice. Multiply the face weights and average every unexposed edge with normalized counting measure. Denote the resulting function of the exposed labels by $Z_a$. Averaging rather than summing makes a new unconstrained ternary variable contribute one. Products and averages used here preserve $R$.

Refine a disk face by inserting a diagonal. Keep its old rim fixed and average the diagonal $s$. A direct calculation gives

$$
 \frac13\sum_{s\in G}W_t(x-s)W_v(y+s)=W_{tv}(x+y).
$$

More generally tile the disk by coherently oriented faces with a connected dual graph, using each new interior edge twice in opposite orientations. Assign a Fourier label to each small face. The weight has coefficients $(1,t,t)$ at labels $(0,1,-1)$ for parameter $t$. Each interior edge average enforces equality of the adjacent labels. One label remains, with the product parameter. If a rim edge is itself split, retain its sum and average the extra independent labels. This gives the same calculation. These comparison maps compose by finite averaging. Thus splitting the old exponent additively gives exact agreement, while putting one unit on every tile replaces the old exponent by the tile count. The latter change generally affects the boundary.

## The first binary digit detectable at the boundary

Let $D$ be the oriented edge-by-face incidence matrix over $G$. Split its rows into unexposed and exposed edges. Define

$$
 L=\ker D_{\rm int},\qquad \pi=D_{\rm ext}|_L,\qquad H=\ker\pi.
$$

Thus $L$ consists of conserved face momenta and $H$ consists of the closed two-cycles. For $x\in L$ let $\ell_f(x)=x_f$. Discard zero functionals and group the rest by proportionality on $L$, so $\ell$ and $-\ell$ define one class $j$. For two choices of positive exponents $a,a'$ let

$$
 d_j=\sum_{f\in j}(a'_f-a_f),\qquad
 h=\min_j\nu(z^{d_j}-1).
$$

A minimum over the empty set is infinite. A class is called critical here if its valuation is $h<\infty$. For a boundary function, precision means the minimum valuation of its pointwise difference from the comparison function.

**Proposition.** If $h=\infty$, then $Z_{a'}=Z_a$. Otherwise the precision is at least $h$. It equals $h$ exactly when at least one critical functional vanishes identically on $H$. In particular if $H=0$, testing all the grouped exponent differences gives the exact answer at every precision. The first-digit criterion still holds for the laws normalized by total boundary mass. It need not predict any later digit after the first one is lost from view.

**Proof.** The Fourier coefficient of $Z_a$ at $b\in\pi L$ is

$$
 F_a(b)=\sum_{x\in L:\ \pi x=b}z^{\sum_f a_f\mathbf1_{\ell_f(x)\ne0}} .
$$

Other coefficients are zero. The expression follows by averaging the interior edge characters. One can use $R[\omega]$ with $\omega^2+\omega+1=0$ for the transform. Its inverse has only powers of three in the denominator, and this extension is free on $1,\omega$. Thus congruences on all coefficients and all entries are equivalent. The same test is obtained from all exposed gauge-invariant observables, since the weight is constant on each orbit and orbit sizes are powers of three.

Each summand changes by a factor $\prod_{j:\ell_j(x)\ne0}z^{d_j}$. This proves the initial bound. Divide the difference by $2^h$ and reduce modulo two. Every old summand is odd and every critical factor contributes one when its coordinate is nonzero. The resulting coefficient is

$$
 \sum_{j\ {\rm critical}}\ \sum_{\pi x=b} \mathbf1_{\ell_j(x)\ne0}\pmod2.
$$

If $\ell_j$ is nonzero on $H$, it takes each ternary value equally often on every fiber. The inner sum is even. If it vanishes on $H$, it descends to a nonzero form on $\pi L$ and the odd fiber size leaves its support indicator unchanged. Distinct classes descending to the boundary remain distinct.

These indicators are linearly independent modulo two when indexed by projective directions. In dimension $r\ge1$ index the rows and columns by projective points and dual points. For $M_{b,\ell}=\mathbf1_{\ell(b)\ne0}$ the inverse is

$$
 M^{-1}=3^{1-r}(3M^\top-2J),
$$

where $J$ is all ones. A row has $3^{r-1}$ ones and distinct rows overlap in $2\cdot3^{r-2}$ places for $r\ge2$. Dimension one is immediate. This proves independence and the criterion. In dimension zero no nonzero form descends. Finally $F_a(0)$ is odd because $H$ has odd size. Its change vanishes at the leading digit by the same support count at $b=0$. Dividing by it and by the odd number of exposed configurations therefore preserves the leading test. $\square$

An explicit consequence is that if all closed modes have been excluded, the only allowed exponent changes at precision $k$ are totals divisible by $\operatorname{ord}_{2^k}(7)$ in each class. If all interior face labels are measured separately in the Fourier expansion, every summand is accessible and projective inversion on $L$ restores the exact test. This enlarged observation rule would require separate physical justification.

## A cylinder, and the effect of enlarging the apparatus

Take a graph times an interval. Each edge sweeps out a rectangular face, and vertical edges carry the shifts averaged at the vertices. The two copies of the graph are exposed. There are no closed two-cycles. Here $L$ is the circulation space of the graph and $\pi$ records each circulation with opposite signs on the two copies. The density $Z_a$ divided by $3^{|E|}$ is a column-stochastic transfer matrix, by summing over the upper copy of the graph.

For three parallel edges oriented alike, the difference of the two vertical shifts is uniform. With $a=(1,1,1)$ this gives exactly the bare matrix $C$ of Paper VI because $K[y,x]=W_z(y-x)/3$. The three coordinates on $L=\{x_1+x_2+x_3=0\}$ are pairwise nonproportional, so every exponent is tested separately. Uniform replacement by $m$ tiles recovers $h(m)=\nu(7^{m-1}-1)$.

With just two parallel edges the coordinates are proportional. Replacing both side faces by two tiles each changes the grouped total by two and passes through four bits. Add an untouched third side face, keeping the same vertical shifts as the other two. The three-edge comparison $(1,1,1)\to(2,2,1)$ now passes just one bit. The added face accesses a variable previously summed out. Attaching an integral tensor solely at the already exposed labels would preserve the four-bit agreement. This distinction prevents an erroneous inference of compositional consistency.

## A closed sector with an arbitrarily large effect

Glue $b\ge2$ disks along the same circle. Attach a collar to that circle and expose the other end. This is a branched two-complex. One can use a single loop for each rim and one joining edge on the collar. In the abelian holonomy its two traversals cancel. The common inner rim has holonomy $s$. Refine one of the disks into $m>1$ faces of unit exponent. With outer holonomy $u$ the new boundary profile is

$$
 A_m(u)=\frac13\sum_s W_z(u-s)\,W_{z^m}(s)W_z(s)^{b-1}.
$$

The collar has eigenvalues $1,z,z$ under normalized convolution and is invertible over $R$. It preserves total mass and the precision of every difference. Before the collar, the change at zero has valuation $h(m)+1$ since $1+2z$ is a unit. At either nonzero holonomy it has valuation $h(m)+b-1$ since $\nu(1-z)=1$. Thus the raw precision is $h(m)+1$.

For the normalized law write $r_m$ for the ratio of either nonzero entry to the zero entry before the collar. Then

$$
 r_m=\left(\frac{1-z}{1+2z}\right)^{b-1}\frac{1-z^m}{1+2z^m}.
$$

The difference of the last fractions at $m$ and $1$ has numerator $3(z-z^m)$ over a unit. Since $1+2r_m$ and $1+2r_1$ are units, the difference between the normalized nonzero entries $r_m/(1+2r_m)$ and $r_1/(1+2r_1)$ has valuation exactly $h(m)+b-1$. The zero entry changes at one digit higher. The collar preserves this minimum. Increasing the number of sheets can therefore mask any prescribed finite number of additional digits in a normalized boundary experiment.

## A direct test inside a connected Wick graph

The preceding face model has a precise connection to Paper V. Condition on one common shift for each propagator. Its three slots have kernels $K$. At a vertex, the two slots carrying the same strand label are summed against each other. Along an open strand of length $a$ this composes to $W_{z^a}/3$ at the oriented endpoint difference corrected by the shifts. Around a closed strand the trace gives $W_{z^a}$ at the oriented sum of shifts. Averaging the shifts imposes the same incidence constraints as in the Fourier proof. The open strands contribute three factors of $1/3$ in the raw kernel, canceled in the spectral coefficients. Independent tilings of individual strands need not arise from Wick contractions. A bivalent subdivision of one whole line, as in VI, increases the exponents of its three strands simultaneously.

For the incidence description regard the marks as boundary vertices. Close each open strand by an exposed edge between the marks, oriented to give the endpoint difference $u_j=y_j-x_j$ minus the signed sum of shifts along the strand. The shifts are the unexposed variables. The raw kernel is $3^{-3}Z_a(u)$, so the exposed-edge digit test is the raw-kernel test, and normalizing the constant Fourier coefficient is total-mass normalization. If a shared rim edge is split, retain its total signed label and use that same subdivision at every incident face.

**Fixed diagram.** Take two holomorphic vertices $A,B$ and their conjugate partners. Color one crosses between partners. Colors two and three run straight. Color zero runs straight at $B$, while $A$ and its partner meet the external marks through two color-zero propagators. All propagators initially carry the bare covariance. This is one connected diagram of order two. For $m>1$ replace a selected line by $m$ bare propagators and retain the two external marks.

| Selected line | Raw boundary precision | Precision after zero-mode normalization |
| --- | ---: | ---: |
| An external line | $h(m)$ | $h(m)$ |
| Color two at $B$ | $h(m)+1$ | $h(m)+4$ |

**Proof.** The four rows at one vertex, ordered by color, can be parameterized as

$$
 Q(a,b,c)=\big((a,b,-a-b),(-a,c,a-c),(-b,-c,b+c),(a+b,c-a,-b-c)\big).
$$

The two positive vertices carry $Q(a,b,c)$ and $Q(a,d,c)$. Indeed, at either conjugate vertex the three straight rows determine the fourth by antisymmetry, so the crossed color-one rows must agree. For the partner of $A$, rows two and three alone first fix the parameters $b,c$ and $a-c$, hence fix the remaining rows too. The external mode is $k=(a,b,-a-b)$ and $d,c$ range freely over $G$.

Write $s$ for Hamming weight, $S$ for the total weight of all four rows, and define

$$
 L=s(k)+S(Q(a,b,c))+S(Q(a,d,c)),\quad
 q=(L-s(k))/2,\quad r=s(-d,-c,d+c).
$$

The additional $s(k)$ counts the second external propagator. Each $S$ is even because every edge momentum occurs twice. Put $T=z^2$, $Y=z^{m-1}$ and $F_k(T,Y)=\sum_{d,c}T^qY^r$. For the interior change, the new and old eigenvalues are $z^{s(k)}F_k(T,Y)$ and $z^{s(k)}F_k(T,1)$. Each old eigenvalue is an odd unit. An exterior change just multiplies the old eigenvalue by $Y^{s(k)}$. Taking $k=(1,1,1)$ realizes valuation $h(m)$ and the exterior zero mode remains unchanged.

For the interior change, the nine values of $r$ have counts $1,6,2$ at $0,2,3$, independently of $k$. Consequently

$$
 F_k(1,Y)-F_k(1,1)=6(Y^2-1)+2(Y^3-1)=2(Y-1)(Y+2)^2.
$$

The correction for replacing $1$ by $T$ in this difference is divisible by $(T-1)(Y-1)$. As $\nu(T-1)=4$, the raw difference has valuation exactly $h(m)+1$. For normalization, the cross product

$$
 F_k(T,Y)F_0(T,1)-F_k(T,1)F_0(T,Y)
$$

vanishes at both $T=1$ and $Y=1$. It is divisible by $(T-1)(Y-1)$ in the integer polynomial ring. To test the quotient at odd arguments, evaluate it at $(1,1)$ modulo two. The mixed derivative there is congruent to $\sum_{d,c}q_kr-\sum_{d,c}q_0r$ because $\sum r=18$ and $F_k(1,1)=9$. At $k=(0,1,2)$ those two sums are $145$ and $112$. In lexicographic order on $(d,c)$ the corresponding $q$ lists are $(3,8,7,6,10,8,6,9,9)$ and $(0,6,6,3,8,7,3,7,8)$. Their mixed difference is odd. The normalizing denominators are units, so this mode attains exactly $h(m)+4$. Fourier inversion preserves the minimum valuation. $\square$

At tripling, the four-bit isolated comparison becomes five bits on the raw interior response and eight on its normalized response. A test on a fixed diagram therefore cannot establish the isolated propagator precision or the precision of a sum over graph types. A claim about quantum gravity would additionally require a physical state, causal interpretation and a controlled limit.

## Sources and attribution

- [Bahr, Dittrich and Ryan, *Spin foam models with finite groups*, §§3 and 6](https://arxiv.org/pdf/1103.6264) develop the Fourier constraints and gauge-projected transfer operators underlying the finite gauge calculation.
- [Lévy, *Yang-Mills measure on compact surfaces*, §1.6](https://arxiv.org/pdf/math/0101239#page=27) treats consistency of discrete measures and conditional partition functions under refinement. [Bahr et al., *Operator Spin Foam Models*](https://arxiv.org/pdf/1010.4787#page=10) formalize face splitting with prescribed data. Our unit-per-tile comparison changes the effective weight.
- [Brown Kramer and Sabalka, Proposition 2.1](https://arxiv.org/pdf/0903.4237#page=5) supply the explicit projective inverse used above. The incidence identity is inherited from coding theory.
- The proposed contributions to assess are the first-digit criterion with closed modes, the normalized sheet example and the location dependence of an insertion in a specified Wick graph. Their priority has not been established. The script checks disk composition, transfer matrices, projective inversion, 1,280 linear incidence comparisons, branched collars and the order-two graph by matching the vertex rows directly.
