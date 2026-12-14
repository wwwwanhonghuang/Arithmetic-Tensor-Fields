# Observation Horizon and the Cost of Repeated Refinement

**Paper III · D3 and D4 · Candidate statements for formal review.** This note gives a proposed bound and a counterexample to a broader formula. The general claims have not been checked in Lean. The [exact tests](check.py) instantiate the constructive branch, including failure at the next time, and check a finite polynomial certificate.

## The experiment

Let $R=\mathbb Z_{(2)}$ consist of rational numbers with odd denominator. Every matrix below representing a physical operation is nonnegative and column-stochastic over $R$. Use $P=J_3/3$, $c=1/7$, $K=P+c(I-P)$. An encoder $E$ has size $D\times3$, a readout $L$ has size $3\times D$, and the same fine transition $T$ of size $D\times D$ runs throughout. Require $LE=I_3$. Compare the full transition tables at each of $H\ge1$ observation times, with $n\ge1$ fine steps per interval.

$$
LT^{nj}E=K^j,\qquad j=1,\ldots,H. \tag{1}
$$

The initial condition is prepared once per experimental run. Different readout times may use independent runs. No reset, readout back-action or access to a joint path distribution is assumed. Let $D_H(n)$ minimize the number of fine states. Denominator size is unrestricted. Full return $T^n E=EK$ suffices for every $H$ by induction.

## D3 · A proposed sharp bound

Put $d=H+1$. Then

$$
D_H(n)\ \ge\ \min\{\max(3,n+1),\,2H+3\}. \tag{2}
$$

Equality is proposed whenever either $\gcd(n,d)=1$ or $\gcd(n,d-1)=1$, using the full-return construction in the [refinement note](../refine/refinement.md) for the first branch. In particular equality holds for all powers of two including 1, and for $H=1$ at every subdivision count. If even denominators are also admitted, the same equality holds over $\mathbb Q$ for every $n,H$. Over the reals, three states suffice via $P+c^{1/n}(I-P)$.

### Lower bound by a polynomial relation

The sum-zero subspace $U$ on three states has dimension two. Its image lies in the fine sum-zero space $V$, of dimension $D-1$. Write $A=T^n|_V$. If $c$ is an eigenvalue of $A$, some eigenvalue $\lambda$ of $T|_V$ has $\lambda^n=1/7$. Its inverse has degree $n$ by Eisenstein at seven for $X^n-7$. Thus $D-1\ge n$. Also $D\ge3$ by the split.

Otherwise $A-cI$ is invertible. Suppose that for $u_i\in U$ a nonzero relation of least degree $s\le H$ exists.

$$
\sum_{i=0}^s A^i E u_i=0. \tag{3}
$$

Applying $L$ and (1) gives $\sum c^i u_i=0$. Thus the vector polynomial $\sum u_i X^i$ is $(X-c)q(X)$, with $q$ nonzero of lower degree. Evaluating its coefficients after encoding factors (3) by $A-cI$. Cancellation contradicts minimality. Degree zero is impossible since $LE=I$. The $H+1$ copies of $U$ are independent, giving $D-1\ge2(H+1)$. This argument uses neither a positive inverse nor a continuous-time generator.

### Constructing the short-horizon branch

Here is a recipe for $2d+1$ fine states. Its internal changes of basis can have negative entries. Only the resulting $T,E,L$ are stochastic operations.

1. Use the standard columns $e_1,\ldots,e_d$ and start at $v=e_1$. Let $C$ send each $e_i$ to $e_{i+1}$ for $i<d$. For $\gcd(n,d)=1$, wrap $e_d$ to $e_1$. For $\gcd(n,d-1)=1$, wrap it to $e_2$ instead. In the second case the first state is transient. In either case $v,C^nv,\ldots,C^{n(d-1)}v$ are a permutation of the standard basis.
2. Set $t=c^{1/n}$. For growing odd $q$, take $\delta=1/q$ and $b$ an even numerator over $q$ within $2/q$ of $t$. Write $B=bI+\delta C$ and $A_0=B^n$. Then the matrix $M=[v,A_0v,\ldots,A_0^{d-1}v]$ is invertible over $R$ by its reduction modulo two. Choose
   $\ell=(1,c,\ldots,c^{d-1})M^{-1}$. In particular $\ell v=1$.
3. The row $\ell$ stays bounded in the real norm as $q$ grows. Indeed, $G=(B^n-b^nI)/\delta$ tends to $n t^{n-1} C$, whose first $d$ iterates on $v$, starting at power zero, form a basis. Meanwhile $\ell G^jv=((c-b^n)/\delta)^j$ stays bounded for $j<d$ by the mean value theorem. This step controls the change of basis even though $M$ approaches a singular matrix.
4. Pick a strictly positive probability column $\alpha$ over $R$ on $d$ states, for example $(1,2,\ldots,2)^\top/(2d-1)$. Take $S$ with first column $\alpha$ and columns $e_i-e_1+\ell_i\alpha$ for $i>1$. Subtracting multiples of the first column gives determinant one. Hence $S$ and its inverse lie in $R$ and stay bounded. Write $F=SBS^{-1}$. Since $\mathbf1^\top S=\ell$ and $Sv=\alpha$, we get

$$
F\longrightarrow tI,\qquad \mathbf1^\top F^{nj}\alpha=c^j\quad (0\le j\le H). \tag{4}
$$

### Passing from two contrasts to a positive transition

Use a singleton state 0 and two blocks of size $d$. Encode the three coarse states by the point mass at 0 and by $\alpha$ on each of the two blocks. Decode by block membership. Write $w=E(1,1,1)^\top/3$. Let $T$ fix $w$ and act on the contrast basis $f_i=e_i-e_0$ by $F\oplus F$. Explicitly, for $U_0=F\oplus F$ and $Jz=\sum_i z_i f_i$, put

$$
Te_0=w-JU_0w_{\mathrm{tail}},\qquad Te_i=Te_0+JU_0 e_i^{\mathrm{tail}}\quad(i>0). \tag{5}
$$

The columns sum to one and have entries in $R$. In the real limit this is $tI+(1-t)w\mathbf1^\top$, strictly positive. Thus sufficiently large odd $q$ gives strictly positive columns. Equation (4) yields (1) on the two coarse contrasts. Stationarity gives it on the remaining uniform vector. These vectors span. The full-return branch for $D=\max(3,n+1)$ and the smaller of the two constructions now give (2) with equality under the stated condition.

Over unrestricted rational coefficients replace $C$ by the shift ending at zero. The boundedness argument still applies, since $v,Cv,\ldots,C^{d-1}v$ is a basis. The columns for $G$ then form a basis for large $q$ and the triangular change between powers of $G$ and $A_0$ is nonsingular over the rationals. This removes the modular condition on $M$.

## D4 · Failure at general subdivision counts

At $H=2$ the second branch in (2) gives seven. Yet $D_2(156240)>7$ over $R$. To see why, let $D\le7$ and restrict $T$ to the free sum-zero module on $D-1\le6$ generators. Set

$$
r=8\,\operatorname{lcm}_{1\le i\le6}(2^i-1)=78120,\qquad n=2r. \tag{6}
$$

Over $\mathbb F_2$, any monic polynomial of degree at most six divides $X^{2r}-X^r$. A nonzero root of degree $i$ has multiplicative order dividing $2^i-1$, every multiplicity is at most six and taking eighth powers supplies at least eight copies. Zero is already covered. Apply Cayley–Hamilton, so $B=T^r$ on this module satisfies $B^2-B=2C_0$ with $C_0$ commuting with $B$. Then $B^4=(B+2C_0)^2\equiv B^2\pmod4$. Hence $LT^{2n}E$ and $LT^nE$ agree modulo four on contrasts, whereas $c^2\equiv1$ and $c\equiv3$. This contradiction uses the second time point.

For any fixed dimension ceiling the same argument works by replacing six with the largest contrast rank and eight with a sufficiently large power of two. Thus even at horizon two the required dimension is unbounded over general subdivision counts. By contrast, for dyadic subdivisions at horizon two it is at most seven. No optimality of 156240 as a counterexample is asserted.

## Why the hypotheses matter

- At $n=8$, the proposed costs for one observation, two observations and full return are respectively 5, 7 and 9. Matching observations across separate runs remains weaker than returning to the encoding.
- Allowing a different fine transition at each substep permits $I,\ldots,I,K$ on three states. Resetting through $EL$ after every interval composes any one-interval solution. Both changes alter the problem.
- Across resolutions the construction may alter the maps and the denominator. It does not by itself define a compatible family, a claim about spacetime, or a lower bound on physical qubits.

## Precedents and remaining risk

[Higham and Lin](https://doi.org/10.1016/j.laa.2010.04.007) study roots on the given state space. [Farina and Benvenuti](https://www.sciencedirect.com/science/article/abs/pii/0167691195908863) give the positive-realization context. The finite observation protocol also resembles the partial-trace power tests in [Levick and Martin](https://arxiv.org/abs/1808.04677), in a different operator class. The proposed combination to audit is split stochastic compression of successive powers of one rational root, with a fixed coefficient lattice. The dimension argument, cyclic matrices and lifting an idempotence congruence are standard techniques. Priority of the specific minimum is open.

For formal review, isolate the lower-bound dichotomy, the cyclic-column determinant, boundedness of the transformed matrix and the positivity argument. The [script](check.py) constructs exact rational matrices and checks all entries of (1) on selected cases. It also checks all 126 monic binary polynomials of positive degree through six for the obstruction. These tests do not prove the infinite families.
