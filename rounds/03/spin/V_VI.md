# V–VI · Diagram sums and a finite subdivision test

**Round 3 candidate statements for M05 and M06.** These are mathematical arguments and reproducible finite checks. Independent review and formal verification remain open. The comparison is between the full connected two-point coefficient and a restriction to melonic diagrams. The subdivision test uses the same covariance but a separately declared class of moves.

## V. A finite colored group field

Use $G=\mathbb Z/3$ for labels and $R=\mathbb Z_{(2)}$ for coefficients. A matrix has output rows and input columns. All index contractions use counting measure. Put $J_{ij}=1$ for the three-by-three matrix $J$, and define

$$
K=(I+2J)/7,\qquad
P[y,x]=\frac13\sum_{h\in G}\prod_{j=1}^3 \mathbf{1}_{y_j=x_j+h},\qquad
C=P K^{\otimes3}.
$$

The 27 labels are raw triples. The simultaneous translation projector $P$ commutes with the product kernel. The single-index eigenvalues are $1,1/7,1/7$. Thus $C$ is positive definite on the nine-dimensional invariant space and zero on its orthogonal complement.

Take four independent centered circular complex Gaussian fields $\phi_i$ supported on that invariant space with covariance $C$. The only nonzero Wick pairing is between a field and its conjugate of the same color, with the displayed covariance. Use the holomorphic interaction

$$
V=\sum_{(g_{ij})_{i<j}\in G^6}\prod_{i=0}^{3}
\phi_i((g_{ij})_{j\ne i}),\qquad g_{ji}=g_{ij},
$$

where each tuple is in increasing order of the other colors. Its conjugate uses the same ordering. For two independent formal parameters $u,v$, define

$$
\frac{\mathbb E[\phi_0(y)\overline{\phi_0(x)}
                 \exp(uV+v\overline V)]}
     {\mathbb E[\exp(uV+v\overline V)]}
      =\sum_{n\ge0}(uv)^n A_n[y,x].
$$

Color balance forces equal numbers of both vertex types. Each coefficient needs only finitely many Gaussian moments. No analytic convergence of the interacting integral is required. The marked external fields are ordered and remain attached to their propagators. Both marks must lie in the same component by color balance at colors 1–3. Division by the vacuum series cancels disconnected vacuum components, as follows by choosing which labeled vertices belong to the marked component on either side of the bipartition.

### V.1 · Each connected diagram has a common matrix factor modulo 16

In a rooted connected Wick diagram $\Gamma$ let $f$ count closed two-color strands. After choosing one sign convention on each strand, each propagator imposes the vanishing of the sum of its three incident momenta. Let $r$ be the rank **over $\mathbb F_3$** of the matrix taking the $f$ closed strand variables to these line sums, with the open momenta fixed to zero. Then the diagram contribution without any coupling factor satisfies

$$
A_\Gamma\equiv 3^{f-r}C \pmod {16R}.
$$

**Argument.** Work first in the orthonormal character basis on $G$. A line with momentum triple $k$ has eigenvalue zero unless $\sum_j k_j=0$. On that sector its eigenvalue is $7^{-s(k)}$, where $s(k)$ counts its nonzero coordinates. Each vertex imposes opposite momenta on the two ends of each shared pair variable. The twelve factors $3^{-1/2}$ at a vertex cancel the six factors 3 from the sums over pair variables. A propagator identifies matching field and conjugate momenta. This leaves no scalar Fourier normalization at internal vertices.

A closed pair strand alternates colors and has even length. For each $j=1,2,3$ the pair $(0,j)$ has one open strand from one mark to the other, of odd length including both external ends. The two endpoint momenta agree because the number of vertex sign changes is even. The resulting operator is diagonal. Every allowed boundary triple $k$ extends to a momentum assignment. For example, give every line of color $i$ the same row of an antisymmetric matrix $q$, indexed by the other colors. Take

$$
q_{0j}=k_j,\qquad q_{12}=0,\qquad q_{13}=k_1,\qquad q_{23}=k_2.
$$

All row sums vanish. Hence the closed momenta solving the line equations form an affine space of size $3^{f-r}$ for each allowed $k$. For a solution $a$, write $L(a)$ for the sum of the lengths of all strands with nonzero momentum. The exact eigenvalue is $\sum_a 7^{-L(a)}$. The length parities give $L(a)\equiv s(k)\pmod 2$. Since $7^2\equiv1\pmod {16}$, every term reduces to $7^{-s(k)}$.

To return to the integral label basis, inverse Fourier transformation of a translation kernel uses the denominator 27. Pair $k$ with $-k$. Their eigenvalues agree and the two phases sum to either 2 or $-1$. The zero mode contributes once. This gives entrywise congruence in $R$ without a choice of square root or a reduction of complex numbers. The case $n=0$ is the bare covariance.

### V.2 · Every full connected coefficient has residue rank nine

Every connected rooted graph here has trivial color- and orientation-preserving automorphism group fixing the external marks. A fixed vertex has one incident line of each color, which fixes its neighbors. Connectivity propagates this to every vertex. The $(n!)^2$ labelings therefore cancel the two factorials from the exponential. Each such graph has combinatorial weight one. Its **numerical amplitude** still depends on its strand system.

Let $a_n$ count these graphs, with $a_0=1$. To count only, replace every contraction by the number 1. There are $(n!)^4$ vacuum pairings and $(n+1)!(n!)^3$ pairings with both marks before division by $(n!)^2$. Separating the marked component gives the formal identity

$$
\left(\sum_{n\ge0}a_n t^n\right)
\left(\sum_{n\ge0}(n!)^2t^n\right)
=\sum_{n\ge0}(n+1)(n!)^2t^n.
$$

The second factor becomes $1+t$ modulo two and the right side becomes 1. Thus every $a_n$ is odd. By V.1,

$$
A_n\equiv b_n C\pmod {16R},\qquad
b_n=\sum_{\Gamma\ {\mathrm{connected\ at\ order}}\ n}3^{f(\Gamma)-r(\Gamma)}
\equiv1\pmod 2.
$$

The reduction of $C$ is the reduction of $P$ because $K\equiv I\pmod2$. Its nine translation orbits give nine all-ones blocks of size three, each of rank one over $\mathbb F_2$. In particular $\operatorname{rank}_{\mathbb F_2}\rho_1(A_n)=9$ at every order. The ordinary rank is also nine, since every allowed eigenvalue is positive. If normalization by the column sum is desired, that sum is the zero-mode eigenvalue, congruent to $b_n$ modulo 16 and hence a unit. The resulting matrix agrees with $C$ modulo 16.

### Explicit coefficients and failure under graph selection

Write $z=1/7$. At order one, choose the momentum $a=q_{12}$ freely. The other two internal pair momenta are $k_1-a$ and $k_2+a$. Each nonzero internal pair contributes two powers of $z$, and each nonzero open momentum contributes three. This gives the first column of coefficients below. The second is a finite enumeration in the accompanying script.

| Boundary momentum representative | Eigenvalue of $A_1$ | Eigenvalue of $A_2$ |
| --- | --- | --- |
| $(0,0,0)$ | $1+2z^6$ | $7+10z^6+16z^{12}+6z^{14}+6z^{16}$ |
| $(0,1,2)$ | $z^8+z^{10}+z^{12}$ | $z^8+8z^{14}+7z^{16}+12z^{18}+6z^{20}+11z^{22}$ |
| $(1,1,1)$ | $3z^{13}$ | $6z^{19}+6z^{21}+33z^{23}$ |

The orbit multiplicities under permutation and simultaneous negation are 1, 6 and 2. Direct label contraction gives $A_1[000,000]=3588546683/96889010407$. The script checks all 27 entries of this column against the momentum computation.

At order two fix the marked vertex on each side. The remaining vertices are paired by color 0. Each other color either pairs straight or swaps the two vertices. At least one swap is needed for connectivity. Exactly one or three swaps produce the four diagrams with an elementary three-line melon. Two swaps give the other three diagrams. At zero boundary momentum the four melonic graphs each have nine allowed assignments, the other three each have three. Thus $b_2=4\cdot9+3\cdot3=45$, and $A_2\equiv13C\pmod {16R}$. The melonic contribution alone is $36C$ modulo 16 and vanishes modulo two.

More generally the rooted melonic count has generating function $F=1+tF^4$ by the colored tree decomposition [2]. In characteristic two this reads $F=1+tF(t^4)$. Its coefficients are odd only at $n=(4^j-1)/3$ for $j\ge0$. The common reduction in V.1 makes this **count** a parity test for the restricted sum. It does not make the real amplitudes equal. Even the full-coefficient conclusion fails for a different observation such as $A_0+A_1$, whose reduction vanishes. Keep perturbative order, graph selection and normalization explicit.

## VI. Exact precision of a repeated wire subdivision

Let $X=G^3$. A coarse path of $d\ge1$ steps has a test module of all $R$-valued functions on $X^{d+1}$. Define

$$
F_d(f)=\sum_{x_0,\ldots,x_d} f(x_0,\ldots,x_d)
             \prod_{j=1}^d C[x_j,x_{j-1}].
$$

For $d\mid e$, embed a test by retaining the vertices at multiples of $e/d$ on the finer path. These pullbacks are injective because any coarse sequence extends, and they compose exactly along chains of divisors. This supplies explicit comparison maps for the functional test in P00. Each inserted bivalent vertex is a counting contraction. These refinements enlarge the allowed presentations beyond the original tetrahedral Wick graphs.

### VI.1 · Sharp uniform criterion for a class of moves

Fix $m>1$ and a precision $k\ge1$. Equality $F_{md}E_{d,md}=F_d$ modulo $2^k$ for **every** $d$ holds precisely when $C^m\equiv C\pmod{2^kR}$. The first failure occurs at precision $k=1+h(m)$, where

$$
h(m)=\min_{x,y}\nu_2((C^m-C)[y,x])
=\nu_2(7^{m-1}-1)=
\begin{cases}
1 & m\text{ even},\\
3+\nu_2(m-1) & m\text{ odd}.
\end{cases}
$$

Set $\nu_2(0)=+\infty$. For a fixed precision the allowed uniform factors are closed under multiplication, equivalently $7^{m-1}\equiv1\pmod{2^k}$. On any chain using these factors the functional comparisons hold after reduction. The same local congruence suffices in any finite integral contraction that replaces selected $C$ lines by such chains.

**Argument.** Sum the inserted labels in each interval to obtain $C^m$. Conversely take $d=1$ and a delta test at each endpoint pair. For the valuation, put $U=J/3$ and $W=I-U$. Decompose $P$ by multiplying it with the eight products of $U$ or $W$ in its three slots. These commuting orthogonal idempotents over $R$ group by the number $s$ of $W$ factors, with only $s=0,2,3$ surviving. On each group $C$ acts by $7^{-s}$, so every difference entry is divisible by $7^{m-1}-1$ in $R$. The $s=3$ group has a vector with a unit entry, for instance the function of $x$ equal to 2 if $\sum_j x_j=0$ and $-1$ otherwise. It is translation invariant with each slot average zero. Applying the difference to it attains the stated valuation because $7^{3(m-1)}-1$ differs from $7^{m-1}-1$ by an odd factor multiplicatively. For an odd exponent $a$, $7^a-1$ has valuation one. The first doubling adds three since $7^a+1$ has valuation three. Each further doubling adds one.

**Failure beyond the stated precision.** Tripling preserves the functional through modulus 16, but

$$
(C^3-C)[001,000]=13072/121060821\equiv16\pmod{32}.
$$

For every $m>1$ the positive real eigenvalue $7^{-3}$ changes. The constant test alone misses this because each column always sums to one. Hence neither a single coarse observation nor four preserved residue digits imply ordinary consistency for all tests. A choice of scale-dependent weights can change the conclusion. For example, using the positive real kernel $U+7^{-1/m}W$ in each fine factor gives exact return with the same projector.

This criterion concerns repeated bare propagation with a fixed integral lattice and explicit comparison maps. It does not establish invariance under general cellular moves, equality between refinement and summation, or a continuum spacetime limit.

## V–VI · A test combining interactions and subdivisions

Let $B_j$ be the connected coefficient $A_j$ divided by its column sum, including $B_0=C$. The zero-frequency eigenvalue is odd in the coefficient lattice by V.2. The coefficients before normalization have nonnegative entries by the connected expansion in the label basis. Thus the following is a comparison of normalized nonnegative kernels. It does not identify a probability law for the interaction order.

Replace one bare line by $m$ successive kernels $B_{j_1},\ldots,B_{j_m}$, for arbitrary fixed nonnegative orders. Modulo 16 the product equals $C^m$ by V.2. For $k\le4$, agreement with the bare line modulo $2^k$ for every order list therefore holds exactly when $7^{m-1}\equiv1\pmod{2^k}$, including the trivial factor $m=1$. A bare subdivision with odd $m$ passes the four-digit test. Inserting arbitrary normalized connected orders preserves this result.

**Sharpness.** At order one, $1+2\cdot7^{-6}\equiv3\pmod{32}$. On the mode $(1,1,1)$ the difference between $A_1$ and $3C$ is $3\cdot 7^{-3}(7^{-10}-1)$, of valuation four. The integral vector from VI.1 detects the same difference. Thus $B_1$ and $C$ differ modulo 32 even at length one. For every odd $m$ the two order lists with products $C^m$ and $C^{m-1}B_1$ differ modulo 32, because the multiplier $7^{-3(m-1)}$ is a unit. At least one fails to equal the original bare line at this precision. For even $m$ the bare list already fails at modulus four. This establishes the uniform ceiling for this family of substitutions. It makes no assertion about summing arbitrary orders first and normalizing later.

## Reproduction and sources

Run **python3 check_gft.py** with Python 3.10 or later. No external packages are required. The script compares two independent evaluations at first order, enumerates the second coefficient, checks the rooted counts through order four and tests the subdivision formula for factors 2 through 40. An independent enumeration in **check_momenta.py** imposes the black vertex equations directly and obtains scalars 3, 45, 1035 and 30741 through order four. The finite tests supplement the arguments above.

1. [Baratin, Carrozza, Oriti, Ryan and Smerlak, *Melonic phase transition in group field theory*, equations 3–7](https://arxiv.org/pdf/1307.5026). The tetrahedral pair identification and gauge average motivate the model. Here the group, counting contractions, covariance and external marks are specified independently. Their closed-graph symmetry formula does not supply the marked weights.
2. [Bonzom, Gurau, Riello and Rivasseau, *Critical behavior of colored tensor models in the large N limit*, §IV and Proposition 4](https://arxiv.org/pdf/1105.3122). Source for rooted colored melonic counting. No dominance limit is assumed.
3. [Ben Geloun, Krajewski, Magnen and Rivasseau, *Linearized Group Field Theory and Power Counting Theorems*](https://arxiv.org/pdf/1002.3592). Face-incidence nullity occurs in earlier power counting. The rank here uses the label field $\mathbb F_3$ and counts exact finite extensions.
4. [Dittrich, *From the discrete to the continuous*](https://arxiv.org/abs/1205.6127) and [Bahr, *On background-independent renormalization of spin foam models*](https://arxiv.org/abs/1407.7746). Background for cylindrical consistency and comparison maps.
5. [Bruno, Colafranceschi, Mele and Rovelli, *The Structure of the Continuum Limit of Spin Foams*](https://arxiv.org/abs/2603.16999). Continuum convergence requires additional structure and assumptions beyond this finite test.
