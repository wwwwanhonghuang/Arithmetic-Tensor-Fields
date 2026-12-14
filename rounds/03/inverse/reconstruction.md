# VII–VIII · Reconstruction from Boundary Observations

*Round 3 candidate results for M07 and M08. These finite arguments have exact computational checks. They have no Lean certification or priority claim.*

## VII · A sharp precision threshold for three arms

How much ordinary precision can an exact arithmetic observation replace? Fix an integer $D\ge 2$. A uniform center in $\mathbb Z/3$ feeds three conditionally independent arms with positive integer lengths $\ell_i$. One step keeps its input with probability $3/7$ and gives each other label probability $2/7$. The leaves are ordered. Write $d_{ij}=\ell_i+\ell_j\le D$, $s=\sum_i\ell_i$ and $P_\ell$ for their joint probability table.

The ordinary observation consists of three real numbers $y_{ij}$ with

$$
|y_{ij}-7^{-d_{ij}}|\le\varepsilon.
$$

The errors may vary arbitrarily within these intervals. The center of each interval is the correlation of the character $W(x)=\exp(2\pi i x/3)$ at one leaf with its conjugate at the other. The arithmetic observation is the **entire** table $P_\ell$ reduced entrywise modulo $2^k$, for a fixed $k\ge1$. Its denominators are odd. This readout requires a separate exact source.

**VII.1 · Residue classification.** Put $M=1$ when $k=1$ and $M=2^{\max(1,k-3)}$ otherwise. Two tables have the same residue if and only if the three labeled distances and $s$ agree individually modulo $M$. Equivalently, the three arm lengths agree coordinatewise modulo $M$.

**Proof.** Set $h(x)=3\mathbf1_{x=0}-1$ on the ternary group. A step multiplies each nontrivial character by $1/7$. In the Fourier expansion, averaging over the center keeps frequency triples with sum zero. Besides the zero triple, there are opposite pairs with the third frequency zero, and two triples with all frequencies equal and nonzero. Combining conjugate terms gives the rational identity

$$
27P_\ell(x)=1+\sum_{i<j}h(x_i-x_j)7^{-d_{ij}}
             +h(x_1+x_2+x_3)7^{-s}.
$$

Each pair marginal at $(0,1)$ equals $(1-7^{-d_{ij}})/9$. Thus the residue determines the three powers without division by two. Subtract their contributions at $(0,0,1)$ to recover $7^{-s}$ as well. Conversely the powers determine the table.

The order of $7$ modulo $2^k$ is $M$. For $k\ge2$, a returning exponent must be even by reduction modulo four. The valuation of $7^2-1$ is four at two. Each subsequent squaring raises the valuation by one because the factor added in the difference of squares is twice an odd number. An odd power leaves the valuation unchanged by the geometric sum formula. This proves the order claim. Finally $\ell_1=s-d_{23}$ and cyclic permutations recover the individual arm residues without halving. ∎

**Why the triple matters.** At $k=2$, arms $(1,1,1)$ and $(2,2,2)$ have identical pair marginal residues. Their total lengths have opposite parity, so the full table distinguishes them. The next result shows that this extra information can still leave a worst-case ambiguity.

**VII.2 · Uniform exact recovery.** If $M>D-2$, the residue alone determines the arms. Otherwise exact recovery for every allowed triple and error vector is possible if and only if

$$
2\varepsilon < 7^{-(D-M)}-7^{-D}.
$$

**Proof.** The distance range is $[2,D]$ in integers. Distinct candidates in one residue class differ by at least $M$ in some distance. The smallest possible separation between their corresponding correlations is the displayed right side, attained nearest $D$. Below half that separation, select the unique compatible distance in each class and use $2\ell_1=d_{12}+d_{13}-d_{23}$ and cyclic permutations. When $M>D-2$ there is at most one distance per class.

For sharpness take $R$ to be the largest integer at most $D$ with the parity of $M$. In the second regime $R\ge M+2$. Consider the two ordered distance triples

$$
(D-M,D,R),\qquad (D,D-M,R).
$$

Both satisfy strict triangle inequalities and have even perimeter, so their half-sums give positive integral arms. They have identical $s$ and agree in each distance modulo $M$. By VII.1 their **full** arithmetic observations coincide. Their correlation vectors differ in maximum norm by precisely the stated gap. At equality or above, the midpoint is an admissible observation for both. ∎

**Example.** For $D=10$ and $k=6$, $M=8$. Arms $(1,1,9)$ and $(1,9,1)$ attain the gap $7^{-2}-7^{-10}$. At $k=7$ no ordinary data are needed. At $k=1$ parity supplies no length information.

The coefficient $1/7$, the arm unit and the star topology were given. Replacing each step with decay $1/49$ and halving even lengths preserves the whole table. The precision result concerns this calibrated family. It gives no general spatial metric or sampling rate. Latent-tree distance recovery is classical in [Choi et al., Proposition 3 and Theorem 5](https://jmlr.csail.mit.edu/papers/volume12/choi11b/choi11b.pdf). The expansion uses the group-based Fourier parameterization discussed by [Baños et al.](https://arxiv.org/abs/1711.08686). The specific comparison here concerns exact dyadic residues together with bounded errors in the three correlations.

## VIII · How the width of a probe changes reconstruction

Let $C\le\mathbb F_q^m$ be unknown, $m\ge1$, with $q$ a prime power. For the ternary gauge model, $C$ can be the image of flat fields on the marked cycles. Every ternary linear code occurs if arbitrary attaching words are allowed. Use one vertex with $m$ marked loops and attach one face per row of a parity-check matrix, with signed loop multiplicities representing the row. Flatness then imposes exactly those equations.

At each request choose $r\le b\le m$ independent linear forms as the rows of $A$, where $b\ge1$. Retain $z$ and adjoin the label $Az$. The oracle returns only the rank, over any fixed coefficient field, of the matrix

$$
T_A[y,z]=\mathbf1_{z\in C}\mathbf1_{y=Az}.
$$

The nonzero rows have disjoint supports. Writing $U$ for the row space, the answer is

$$
|A(C)|=q^{r-\dim(U\cap C^\perp)}.
$$

Indeed, a dependence among the forms restricted to $C$ is precisely a linear combination in $C^\perp$. This counts exact queries. A width bound limits the number of output coordinates, while an individual row may touch all $m$ input labels. Preparing the probe, constructing its table and computing its rank are separate costs.

**VIII.1 · Exact detection budget.** For deterministic, adaptive, error-free protocols, the worst-case minimum number of queries needed to decide whether $C=\mathbb F_q^m$ is

$$
N_q(m,b)=\left\lceil\frac{q^m-1}{q^b-1}\right\rceil.
$$

**Proof.** Follow the transcript on the full code. If the queried row spaces miss a nonzero $v$, the hyperplane $v^\perp$ gives precisely the same answers. Conversely a cover detects every nonzero relation by a drop in rank. Counting nonzero vectors proves the lower bound. The matching upper bound is the classical finite subspace covering theorem of [Khare, Theorem 1.2](https://arxiv.org/pdf/0803.2746). Here is a construction.

For $m=b$ use the whole space. For $m\ge2b$ write the space as $\mathbb F_q^b\oplus\mathbb F_{q^{m-b}}$. Fix a linear injection $J$ of the first summand into the second. The graphs $y=aJx$ for all field elements $a$ cover $x\ne0$. Cover the remaining summand recursively. This costs $q^{m-b}+N_q(m-b,b)=N_q(m,b)$. When $b<m<2b$, quotient by a common subspace of dimension $2b-m$. The quotient is two-dimensional over $\mathbb F_{q^{m-b}}$ after choosing coordinates. Lift its $q^{m-b}+1$ lines to $b$-spaces. This number equals the ceiling above. ∎

**VIII.2 · Recovery bounds.** Let $T$ be the minimum worst-case query count for recovering $C$ exactly under the same rules. Then

$$
\max\left\{N_q(m,b),\left\lceil\frac{\lfloor m^2/4\rfloor\log q}{\log(b+1)}\right\rceil\right\}
\le T\le
\sum_{n=1}^{m}\big[N_q(n,w_n)+q w_n\big],
\qquad w_n=\min(b,n).
$$

For $b=1$, $T=N_q(m,1)$. At fixed $q$, the general upper bound is $O_q(q^{m-b}+mb)$.

**Proof.** Recovery allows detection. The graphs of linear maps from $\lfloor m/2\rfloor$ to $\lceil m/2\rceil$ coordinates give $q^{\lfloor m^2/4\rfloor}$ different codes, and a query has at most $b+1$ answers. This gives the second lower bound. Scalar tests of all projective directions find every line of $C^\perp$, proving the scalar equality.

For the general upper bound, maintain the projection onto $n$ remaining coordinates. Queries there extend by zeros to the original coordinates. Test a cover of width $w_n$. If there is no rank drop, the projection is full. Otherwise delete rows of a deficient block whenever deficiency persists. One pass suffices because subsets of independent rows stay independent. This costs at most $w_n$ more queries.

In the resulting minimal dependence, write the last row $v$ on the code as $\sum_i a_i u_i$ in terms of the other rows. For each $i$, query the rows $u_j$ for $j\ne i$ together with $v-tu_i$. Deficiency holds exactly when $t=a_i$. At most $q-1$ trials per coefficient suffice. A single dependent row already supplies a relation. The rows were independent in the ambient space, so the recovered relation is nonzero there. Solve it for one live coordinate, record the equation and drop that coordinate. Recursion on the projected code loses no information since the deleted coordinate is uniquely determined. Reverse substitution recovers the original code. Summing costs gives the bound, and the cover counts above width $b$ form a geometric upper bound up to additive constants. ∎

**What changes with the charge.** If each width-$r$ query costs $q^r-1$ for its nonzero output labels, detection costs exactly $q^m-1$ in the worst case at every width. The full-code transcript must cover that many vectors and scalar queries attain equality. Thus a saving in queries can disappear under a different, explicitly specified charge.

**Controls.** On three ternary labels the repetition code and the vanishing-sum code both have rank three for every nontrivial original cut. In the former, the three singleton values select distinct columns. In the latter they select three disjoint nonempty sets of columns. The extra form $z_1-z_2$ gives ranks one and three respectively. If only coordinate projections are allowed and $b<m$, even the full code and the hyperplane $\sum_i z_i=0$ agree on all such probes by solving for one omitted coordinate.

When $C^\perp$ is one-dimensional, deficiency asks whether a hidden projective point belongs to a queried subspace, the problem of [Héger, Patkós and Takáts](https://arxiv.org/abs/1309.6731). The detection formula applies the known covering result. The recovery interval leaves general optimality open. Knowing $C$ identifies marked linear relations. Adding a completely unmarked free loop leaves $C$ unchanged and changes the first homology of the interior.

## Reproducibility

Run `python3 check_inverse.py` with Python 3.10 or later and assertions enabled. The script compares direct probability sums with the expansion, classifies residues and searches all indistinguishable pairs for $2\le D\le10$, $1\le k\le8$. It then constructs covers and reconstructs all ternary codes through four coordinates at every admissible width, computing actual binary matrix ranks. The checks cover 72 precision settings and 946 code–width pairs. They test finite instances of the arguments.
