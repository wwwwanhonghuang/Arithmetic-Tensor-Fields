# The Cost of Closing a Line

## Two operations on one state space

An open boundary can hide almost the entire transfer matrix. Sewing its two ends together sums over all intermediate labels, including ones that a single preparation and readout cannot distinguish. How many states are then necessary? We give an exact test for one repeated operation, and a strictly positive family for which one extra digit forces an arbitrarily large increase.

Work over $A=\mathbb Z/p^k\mathbb Z$, $p$ prime, $k\ge1$. A realization consists of a free space $A^d$, one matrix $T$, a column $v$ and a row $\ell$. Its measurements are

$$
 f_j=\ell T^j v\quad (j\ge0),\qquad z_j=\operatorname{tr}(T^j)\quad (j\ge1).
$$

The second experiment closes the same operation into a ring of length $j$. We deliberately exclude the empty loop, which would reveal $d$ modulo $p^k$. A realization must use the same $T$ in both experiments. The observable is the unnormalized sum of diagonal entries with counting measure. It need not be a probability. We charge free coordinates. Positive stochastic realizations are a restricted subclass when rational lifts are specified.

[Im and Khovanov](https://arxiv.org/pdf/2202.13398#page=49) study interval and circular evaluations in topological theories of automata. General circular evaluations may be specified independently. We impose the ordinary matrix trace and optimize the common representation. The algebraic inputs are classical, in particular the recurrence for a one-letter linear machine and the power-trace form of Newton's identities. [Deep congruences and the Brauer–Nesbitt theorem](https://arxiv.org/abs/2207.07108) provides related context on power sums and the loss of information at a prime. The optimization and family below are proposed deductions for review.

## A finite linear test for the joint minimum

Suppose the two sequences come from a known source of dimension $D\ge1$. Set $F(X)=\sum_{j\ge0} f_j X^j$ and $Z(X)=\sum_{j\ge1} z_j X^j$. For a positive candidate dimension $d$, seek a polynomial $P=1+c_1X+\cdots+c_dX^d$. Trailing coefficients may vanish.

**Criterion.** Dimension $d$ is feasible for unrestricted linear realizations exactly when

$$
 [X^j](PF)=0\quad(d\le j<d+D),\qquad
 [X^j](PZ+XP')=0\quad(1\le j\le d+D).
$$

These are simultaneous linear congruences in the same coefficients. The zero-dimensional option is handled separately by testing whether both series vanish.

**Necessity.** Put $P=\det(I-XT)$. The adjugate formula gives $PF$ of degree below $d$. Formal differentiation of the determinant gives $Z=-XP'/P$. These identities are polynomial or formal-series identities over any commutative ring. The constant term of $P$ is one. No division by a positive integer is needed.

**Why a finite window suffices.** The coefficients of $PF$ from index $d$ onwards obey the source recurrence of length $D$, by applying it to every shifted summand. Thus $D$ zeros suffice. For $PZ+XP'$ the same argument starts at $d+1$ since the trace series starts at 1 and $XP'$ has degree at most $d$. Its first $d$ coefficients must be checked separately. To test dimension zero it suffices to use the first $D$ coefficients of each sequence starting at its respective initial index.

**Sufficiency.** Keep the window $(f_j,\ldots,f_{j+d-1})^\top$. Shift it, filling its last coordinate with $-\sum_{i=1}^d c_i f_{j+d-i}$. This companion transition has $\det(I-XT)=P$, even when $c_d=0$. The initial window and first-coordinate readout reproduce the open series. The trace identity forces every ring reading. This construction carries no stochastic or integrality promise beyond the given residue ring. If the empty loop is measured, add the independent condition $d\equiv D\bmod p^k$.

## A strictly positive family with an exact cost

Fix $N\ge1$ prime to $p$ and $K\ge2$. There is a single strictly positive rational column-stochastic source of size $1+Np^K$ with denominators prime to $p$. Its open minimum is one at every precision. Its joint minimum, even among unrestricted residue machines, is

$$
 d(k)=
 \begin{cases}
 1 & k=1,\\
 1+N p^{\min(k,K)} & k\ge2 .
 \end{cases}
$$

The same minimum holds for strictly positive rational stochastic competitors tested through their residues. At any prescribed tolerance the source can be chosen so that all its nonempty real trace readings differ from one by less than that tolerance, uniformly over all lengths.

**Construction.** Write $q=p^K$, $D=1+Nq$ and $s=1/(1+p)$. Make one absorbing site and $q$ disjoint cycles of length $N$. On $q-1$ of them use the cyclic permutation $P_N$. On the last, follow $P_N$ with probability $s$ and send the remaining mass to the absorbing site. Call the resulting matrix $T_0$. Put $J_D=\mathbf1\mathbf1^\top/D$ and choose

$$
 \delta=(1+b p^K)^{-1},\qquad T=\delta T_0+(1-\delta)J_D
$$

with a positive integer $b$. All entries of $T$ are strictly positive. Use the uniform preparation and the all-ones row. Then $f_j=1$ exactly. The all-ones row deliberately forgets the endpoint. The loop experiment retains it until the contraction.

On the sum-zero subspace $T$ acts by $\delta T_0$. On the one-dimensional quotient it acts by the identity. The block triangular form of $T_0$ gives

$$
 z_j=1+\delta^j N\,\mathbf1_{N\mid j}\big(q-1+s^j\big)\qquad(j\ge1).
$$

The absolute difference from one is at most $Nq\delta$. Thus the real discrepancy can be made arbitrarily small. For $k\le K$ the factor $\delta$ disappears on reduction. At $k=1$ all measurements equal one. At $2\le k\le K$ replacing $q$ by $p^k$ in the construction gives the required smaller stochastic machine, since the omitted cycles contribute a multiple of $p^k$. For $k>K$ the original machine is an upper bound.

## A lower bound from the derivative in a residue ring

Take $2\le k\le K$ and any joint realization of dimension $d$. Its polynomial $P$ satisfies $P(1)=0$ because the open sequence is constantly one and the recurrence holds. Write $P=(1-X)H$ with $H(0)=1$ and degree at most $d-1$. The residual traces have generating series

$$
 -XH'/H=N\left(\frac{aX^N}{1-aX^N}-\frac{X^N}{1-X^N}\right),\qquad a=s^N.
$$

Use the identity after multiplication by $H$ and retain only coefficients of degree divisible by $N$. The right factor multiplying $H$ contains only such degrees. With $Y=X^N$ and $h(Y)=\sum_{j\ge0}[X^{Nj}]H\,Y^j$, cancel the unit $N$ and the indeterminate $Y$. This gives the polynomial identity

$$
 -(1-aY)(1-Y)h'=(a-1)h.
$$

Because $p\nmid N$, the binomial theorem gives $\nu_p(a-1)=1$. Evaluation at $Y=1$ forces $h(1)\equiv0\bmod p$. On the other hand, as a formal series over $A$,

$$
 W=h\,\frac{1-Y}{1-aY}\quad\text{satisfies}\quad W'=0 .
$$

For each $i\ge1$, $i[Y^i]W=0\bmod p^k$. Unless $p^k\mid i$, that coefficient vanishes modulo $p$. Since $a\equiv1\bmod p$, reduction of $W$ is precisely reduction of $h$. The polynomial $h\bmod p$ has constant term one, vanishes at one and has no positive exponent smaller than $p^k$. Consequently $d-1\ge\deg H\ge Np^k$. For $k>K$ reduce any competitor to precision $K$. This proves the exact minimum. The proof uses the open recurrence and positive-length loops, with no empty-loop reading.

**Example.** For $p=2,N=3,K=3$ the minimum runs through $1,13,25,25,\ldots$. At two bits the trace of the third power is three modulo four and the first two traces are one. The evidence is compatible with a single open coordinate for every power. The joint realization of both full sequences requires thirteen. Requiring only the scalar readings of a separately fitted machine for the loops would change the optimization.

**Boundaries of the result.** The competitor reproduces all the modular observations with one common matrix. Uniform real closeness is a separate property of the supplied source. The theorem does not assert exact real equality for those smaller realizations. Rate bounds on height, a requirement of reversible transitions, arbitrary higher-valence vertices, or a normalized trace would give other problems. In particular this example does not infer the amount of physical memory in a field from an ordinary probability estimate.

## Removing the open constraint

**Further comparison.** Charge only the nonempty loop readings $z_j$. In the same family, with the same strictly positive source, the unrestricted minimum is

$$
 d_{\rm loop}(k)=
 \begin{cases}
 1 & k=1,\\
 1+(N-1)p^k & 2\le k\le K,\\
 1+Np^K & k>K.
 \end{cases}
$$

For a column-stochastic competitor it remains $d(k)$ at all precisions. Such a competitor can add the constant open reading for free using the all-ones row and any preparation of total mass one. This identifies the extra $p^k$ coordinates at intermediate precisions with a conservation constraint.

**Proof for $k\le K$.** At the first digit the constant series is nonzero and a single coordinate suffices. Let $2\le k\le K$, $M=p^k$ and $\Phi=1+X+\cdots+X^{N-1}$. The determinant polynomial of the source, reduced modulo $M$, is

$$
 P_0=(1-X)(1-X^N)^{p^K-1}(1-aX^N),\qquad a=s^N.
$$

Equality of all positive trace powers is equivalent to $(P/P_0)'=0$ as a formal series. Factors raised to the $M$th power have zero derivative here. Since $P_0=(1-X^N)^{p^K}(1-aX^N)/\Phi$, the condition becomes

$$
 W' =0,\qquad W=P\Phi/(1-aX^N).
$$

Reducing modulo $p$ shows $P=(1-X)S(X^M)$ there, with $S(0)=1$. Indeed $W\bmod p$ has only multiples of $M$ in its support and $P$ is polynomial, so $W\bmod p=P/(1-X)$ is polynomial too. To see the last step, beyond the degree of $P$ the coefficients of $P/(1-X)$ are constant and every coefficient off the multiples of $M$ is zero.

Clear denominators in $W'=0$ and reduce modulo $\Phi$. This gives $(1-a)P\Phi'=0\bmod\Phi$. For $N>1$, $\Phi'$ is invertible modulo $\Phi$ over $A$ since $N$ is a unit and $X^N-1$ is separable modulo $p$. An inverse modulo $p$ lifts by a finite geometric series. As $\nu_p(1-a)=1$, the reduction of $P$ modulo $p$ vanishes at all $N-1$ nontrivial $N$th roots of unity in a splitting field. Raising these roots to $M$ permutes them, giving $\deg S\ge N-1$. For $N=1$ this inequality is automatic. Thus $\deg P\ge1+(N-1)M$. The polynomial

$$
 P=(1-aX^N)\Phi^{M-1}
$$

attains this bound since $W=\Phi^M$. Its companion realizes the loop tests. Its value at one is $(1-a)N^{M-1}\ne0$ in $A$, which precludes the open reading.

**Proof for $k>K$.** Use the actual determinant polynomial $P_0$ with the mixing included. Modulo $p$ it is $(1-X)(1-X^N)^{p^K}$. Write $M=p^k$. As before $(P/P_0)'=0$ implies support only at multiples of $M$ after reduction modulo $p$. Thus $P P_0^{M-1}\bmod p$ is a polynomial in $X^M$, by multiplying the series by $P_0^M$. All root multiplicities of that polynomial are divisible by $M$. Hence at each root of $P_0\bmod p$ the multiplicity in $P\bmod p$ is congruent to the source multiplicity modulo $M$. Source multiplicities are $p^K$ or $p^K+1$, both below $M$. They cannot decrease. The degree is therefore at least $D$. The original construction attains it.

For $p=2$, $N=3$, $K=3$, the loop-only sequence of dimensions is $1,9,17,25,\ldots$. The smaller dimensions require unconstrained linear realizations. The determinant method has a precedent in [Berstel and Reutenauer, Proposition 2](https://www-igm.univ-mlv.fr/~berstel/Articles/1990Zeta.pdf). Here the derivative constraints are imposed directly over the residue ring to avoid division by a nonunit.
