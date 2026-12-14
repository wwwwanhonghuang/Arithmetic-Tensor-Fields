# Return, Reuse and Continuous Time

**Papers III–IV, D1–D6 including D5a.** The dimension claims survive the audit for the stated experiments. The lower bounds and the eight-step certificates have separate Lean proofs. Their identification and the general constructions below are mathematical arguments. D6 remains outside Lean. The [original constructions](../03/refine/refinement.md), [horizon argument](../03/reuse/Horizon.md) and [continuous-time analysis](../03/refine/ContinuousTime.md) give the parameter choices used below. The new finite check sharpens the exponent used in D4, with a restricted conclusion.

## D1 and D3 · What the dimension counts

Take $P=\mathbf1\mathbf1^\top/3$, $c=1/7$, $K=P+c(I-P)$ and $R=\mathbb Z_{(2)}$. The encoder $E$, decoder $L$ and transition $T$ are column-stochastic over $R$, with $LE=I_3$. A common $T$ is applied $n$ times per interval. Full return requires $T^nE=EK$. Observation through horizon $H$ requires $LT^{nj}E=K^j$ for $1\le j\le H$ on separately prepared runs without intermediate resets.

For $D$ fine states, $f_i=e_i-e_0$ ($1\le i<D$) are a free basis of the mass-zero space over $R$ and its residue rings. The inverse coordinate map simply drops entry zero. All three operations preserve mass, so restriction commutes with extension to $\mathbb Q$ and reduction modulo powers of two. The two coarse contrasts acquire multiplier $c$. The split supplies time zero. These facts supply the assumptions of `Dimension.full_states` and `Dimension.states`. They give $D\ge\max(3,n+1)$ for full return and

$$
D\ge \min\{\max(3,n+1),2H+3\}
$$

for observations. The latter proof needs the relation on contrasts. It does not require positivity of an inverse.

The finite lists in `Witness.lean` use a common denominator per matrix. Correct dimensions matter because the evaluator pairs entries by list position. The independent script verifies every shape and column total, then propagates each encoded basis column one step at a time with integers. It compares the decoded result with $(7^j-1+3\mathbf1_{i=x})/(3\cdot7^j)$ at step $8j$. The five-state witness passes only the first positive time through $j=3$, the seven-state witness passes the first two and the nine-state witness satisfies full return. Thus the three costs at $n=8$ are exactly 5, 7 and 9 in this experiment.

### General attainment

For a cycle of length $b$, put $Tf_i=p_i f_{i+1}$ cyclically and fix a probability vector $w$ partitioned into three blocks of mass $1/3$. If $\prod p_i=t$, then $T^b=tI+(1-t)w\mathbf1^\top$. Splitting into conditional block laws and forgetting the within-block label give both intertwining identities. The equal real factors $t^{1/b}$ and equal cycling weights from Round 3 give strictly positive columns for even $b$ and odd $b\ge5$. The block sum and product corrections are continuous at the chosen positive point. Approximate all free weights by elements of $R$ and the free factors by units of $R$, then impose those corrections exactly. For $b=3$, only $t=1/7$ is needed. The stated special weights and factors give minimum cycling margin $1/5-81/525>0$ and reset entry $2/15+5/27+27/175+1/9>5/9$. For $n=1$ use $K$.

For D3 put $d=H+1$. In the transient construction the exponents $jn$ for $1\le j<d$ land at $e_{2+((jn-1)\bmod(d-1))}$. Coprimality to $d-1$ gives all tail indices. The cyclic version uses coprimality to $d$. Consequently the orbit matrix of $(bI+q^{-1}C)^n$ from the horizon note is invertible modulo two for even numerator $bq$ and odd $q$. To check real boundedness, use the rescaled difference $G=q[(bI+q^{-1}C)^n-b^nI]$. The limit of $G$ is $n c^{(n-1)/n}C$. Since $v,Cv,\ldots,C^{d-1}v$ form the standard basis, the orbit matrix has an invertible limit even for singular $C$. The prescribed readout has coordinates $[q(c-b^n)]^j$ in that basis. These are bounded for $|b-c^{1/n}|\le2/q$ and fixed $n,H$. The change of basis has determinant one, so its inverse is bounded too. The limiting transition $c^{1/n}I+(1-c^{1/n})w\mathbf1^\top$ has strictly positive entries. This proves attainment under the stated coprimality alternatives without a uniform bound on denominators.

## D2 and D4 · Distinct modular tests

For D2, $v=E(e_1-e_2)$ remains primitive modulo four since $L(2v)=2(e_1-e_2)\ne0$. Full congruence at any $k\ge2$ gives $T^nv=-v$ there. Thus `Mixed.mixed_lower` gives $D-1\ge m=2^{\nu_2(n)}$. At $n=4$ the script exhausts all $4^9$ three-dimensional matrices with the primitive vector fixed to the first coordinate. This suffices because any primitive vector has a unit entry and extends to a basis. A signed cycle attains the four-dimensional module test.

For the mixed upper bound, $s=n/m$ is odd. The power $s$ permutes the units modulo $2^k$. For any required residue $r$, an odd denominator $q$ permits a numerator in $rq+2^k\mathbb Z$ within $2^k$ of $q7^{-1/s}$. The resulting $t$ gives $t^s\equiv c$ and arbitrarily small real error. Use the length-$m$ cycle above or $K(t)$ for $m=1$. At parity alone choose an odd numerator near $q7^{-1/n}$. These are existence statements at positive tolerance and fixed finite precision.

The other-prime variant is a written result. At $p\ne3$ and $v_p(1-\tau)=1$, the analogous obstruction modulo $p^2$ uses $A=T^s-I$, $m=p^{v_p(n)}$, and $u(X)=((1+X)^m-\tau-X^m)/p$. Its coefficients are $p$-integral and $u(0)$ is a unit. If the characteristic polynomial is $X^a h+pg$ with $a<m$ and $h(0)$ a unit, multiply the characteristic relation by $A^{m-a}$ and substitute $A^m v=-p u(A)v$. After cancellation modulo $p$ the annihilator has nonzero constant and $A$ is nilpotent on the cyclic subspace, a contradiction. The upper bound uses the principal units modulo $p^k$, where raising to $s=n/m$ is bijective. This does not extend the exact Eisenstein argument to arbitrary $\tau$.

For D4 take the same $v$ in centered coordinates. From an endomorphism $A$ read the first coordinate of $LAv$ after restoring the dropped entry. The first two observations would give 3 and 1 modulo four. At $n=156240$ in dimension at most six, `Obstruction.mod_four` makes the two powers coincide and `Obstruction.two_times` gives the contradiction. One can avoid division by two in the lift. If $B=T^{n/2}$ and $C=B^2-B$ is even, then $B^4-B^2=C^2+2BC=0$ modulo four.

**Additional finite certificate.** This $n$ is the least positive exponent forcing $A^{2n}=A^n$ for *all* matrices of dimension at most six modulo four. The script checks $X^{2n}=X^n$ modulo every one of the 5,460 monic polynomials of degrees one through six. Cayley–Hamilton suffices. For each prime $p=2,3,5,7,31$ dividing $n$, it exhibits a monic polynomial with unit constant term for which $X^n=1$ but $X^{n/p}\ne1$. Multiplication by $X$ is invertible in each quotient. The least common multiple of the five orders divides $n$ and fails to divide each $n/p$, hence equals $n$. Every universal exponent is a multiple of this value. The first failure of stochastic attainment could still occur earlier.

## D5 and D5a · Diagram and chain

In the finite divisibility diagram, a coarse offset $h$ followed by a fine offset $j$ becomes $sh+j$ for second ratio $s$. The geometric totals factor accordingly. Over $r=D/M$ steps the fine level $2D$ multiplies centered pairs by $c_D^r=c_M$ or, across the wrap, by $c_D^{r-D}A_2=c_M^{1-M}A_2$. The stationary lines match. Both intertwinings follow. Strict positivity is open simultaneously on a finite diagram.

For the fixed chain, $a=\max p_i<1-\delta$ leaves an open interval for $c^r$. At the provisional split $u=c$, wrap and reset margins are strictly positive. They remain so for nearby $u>c$, where each interior margin is now positive too. Choosing odd-over-odd $c$ and even-over-odd $u$ is possible by density. Every geometric denominator is one modulo two. A block starting at any offset traverses one wrap, so its product is precisely $p_i$. Repeating the construction retains earlier levels. The chain is D5a, despite the D5 subheading in the Round 3 continuity note. Existence along a chain gives no simultaneous extension to all divisibility branches.

## D6 · A real completion

Each split is an isometry in the column $\ell^1$ norm. Intertwining makes the grid operators independent of the chosen finer level. For a fixed coarse state $j>0$ at level $b$, its level-$n$ image is stationary mass restricted to a contiguous block and divided by $w_{b,j}$. Interior successors are distinct. Their overlap contribution is at least $\sum_{i\text{ interior}}w_{n,i}p_i/w_{b,j}$. Thus missing overlap is at most $(\delta_n+7/n)/w_{b,j}$, using $\max_i w_{n,i}\le7/n$ on the cycle. The last estimate follows by following partial products, all at least $1/7$. Also $\delta_n<(\log 7)/n$. For state zero missing overlap is $\delta_n$.

Telescoping gives a Lipschitz bound on each fixed level. For grid times $h\ge g$ and arbitrary $x$ approximated by $y$ at that level,

$$
\|U(h)x-U(g)x\|_1\le2\|x-y\|_1+C_b(h-g)\|y\|_1 .
$$

This yields the unique strong extension by density. Contractivity passes products to limits. The closed cone and continuous mass functional preserve positivity and mass. Level one embeds in level two.

For nonintegral $t$, take $1/b<\operatorname{dist}(t,\mathbb Z)$. At nearby grid times the moving block is disjoint from its original location, leaving at most stationary mass $w_{b,j}$ there by the signed-contrast formula. First take the time limit with that column fixed. Then send $b$ to infinity. The norm distance from identity equals two. At integer $l\ge0$ the reset formula gives $2(1-7^{-l})$ by testing columns of vanishing stationary mass. These are real operator statements. The script checks finite overlap and intertwining on a new diamond and chain. It cannot certify the infinite limit.
