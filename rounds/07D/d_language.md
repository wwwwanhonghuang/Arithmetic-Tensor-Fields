# Arithmetic Readings and Periodic Interpretation in Paper IX

**Scope.** This review covers B21–B23 and one restricted case of B25. It treats a rational linear device that emits a single score at every depth. A real observer tests the score against a periodic target. An arithmetic observer checks its exact residue against an integer count. The distinction between a printed decimal and an exact fraction is essential. Two fractions can be arbitrarily close in ordinary distance and disagree modulo two.

## What the earlier theorems supply

**State dimension.** For a series on ranked trees, form the matrix with entries $f(c[t])$ indexed by trees $t$ and contexts $c$ with one hole. Over a field, finite rank characterizes recognizability and gives minimum linear dimension. [Kiefer, Marušić and Worrell, Theorem 2.4 and Remark 2.5](https://arxiv.org/pdf/1410.5352#page=6) trace the tree and word versions to earlier work. [Aristote and Petrişan, Remark 25 and Theorem 26](https://etaps.org/files/2026/fossacs-2026.pdf#page=49) construct the tree structure on a minimal context automaton under hypotheses that include modules. The column construction in IX-C belongs to this tradition.

For $R=\mathbb Z/p^k\mathbb Z$, Paper IX charges free coordinates. Let $M$ be the span of the observation columns in the function module on contexts. When $M$ is finitely generated, the proposed cost is $\dim_{\mathbb F_p} M/pM$. This quotient can differ from reducing each column entry modulo $p$. For instance, $2R$ at $R=\mathbb Z/4\mathbb Z$ requires one generator although all its elements reduce to zero. For a submodule of $R^d$ take its inverse image in $\mathbb Z_{(p)}^d$. A basis of this free submodule has at most $d$ elements, whose reductions generate the original submodule. A free cover of $M$ can therefore be compared directly with any competitor's reachable submodule. Conversely, define each table on generator tuples by lifting its value in $M$ and extending multilinearly. This uses independent substitution into sibling slots.

[Aristote, van Gool, Petrişan and Shirmohammadi, Proposition 15 and Corollary 16](https://arxiv.org/pdf/2504.16596#page=8) relate minimal word automata under localization and give a state bound over Dedekind domains. The local argument here starts with rational internal weights and assumes integrality at $p$ only for completed readings. Selecting separating rows embeds the span of completed columns over $\mathbb Z_{(p)}$ in a finite free module. Reduction must then use every context coordinate. Selecting rows for the embedding gives no license to discard the other tests.

**One matrix and one sequence.** [Huang, Lv and Wang, Lemmas 2.1–2.2](https://arxiv.org/pdf/1705.04610#page=3) record the Smith form and inner rank over prime-power residue rings. For IX-D the real comparison is the classical least-squares problem of [Eckart and Young, pp. 211–218](https://doi.org/10.1007/BF02288367). The step requiring explanation is the simultaneous lift of two factors in prescribed residue classes. That argument supplies a real infimum and leaves attainment to be checked. A single matrix factorization places no consistency conditions on the matrices at later lengths.

[Reeds and Sloane, §§2–4](https://neilsloane.com/doc/Me111.pdf#page=2) synthesize shortest linear recurrences for a supplied finite sequence modulo a composite integer. Paper IX requires a common rational transition for all lengths. Finite agreement can miss real drift. For example, with $Q\equiv1\bmod 2^k$, the sequence $(1+1/Q)^n$ has the residues of $2^n$ and tends to one on each fixed finite window as $Q$ increases. Every such sequence with positive finite $Q$ eventually exceeds any fixed upper bound.

**Approximation.** [Lacroce, Balle, Panangaden and Rabusseau, §§4.1–4.2 and Theorems 21–22](https://arxiv.org/pdf/2306.00135#page=11) assume a stable real transition in their one-letter problem and optimize a Hankel operator norm. [Rabusseau, Balle and Cohen, Theorems 2–3 and the truncation construction](https://proceedings.mlr.press/v51/rabusseau16.pdf#page=4) use a singular value representation for strongly convergent tree series. A nonzero periodic pulse already has infinite squared sum along a single unary ray. Directly importing either objective would change the admissible signals or the loss.

## The divisor minimum and its hypotheses

Write $S$ for the forward shift, $m=p^k$, $D=\mathbb Z_{(p)}$, $f$ for the integer sequence and $h$ for an $L$-periodic real target. Require $u_n=\ell A^n v$, with rational data, $u_n-f_n\in mD$ for every $n\ge0$, and $\sup_n|u_n-h_n|<\varepsilon$. For a sequence $g$, let $b(g)$ count generators of its residue shift module, with value infinity if no finite set generates it. The proposed IX-E price is

$$
\min_q\{\deg q+b(q(S)f)\},
$$

over monic rational divisors $q$ of $X^L-1$ whose kernels contain an $L$-periodic real sequence $y$ within strict tolerance of $h$. This combination of an eligible periodic factor and the residual arithmetic cost is the claim to foreground.

**Averaging.** Mean payoffs on bounded orbits have a broader theory, including [Aghamov and collaborators, §3.2 and Theorem 14](https://arxiv.org/pdf/2405.06512#page=20). Here boundedness of the scalar output suffices. For any annihilator $P$ of $u$, average $u_{i+jL}$ over $0\le j<N$ and take a convergent subsequence on the first $L$ positions simultaneously. Shifting the average by $L$ changes it by $(u_{i+NL}-u_i)/N$. This tends to zero for each fixed $i$, giving a periodic limit $y$ along the same subsequence. Its error is bounded by the original strict supremum. Finite linear combinations commute with this limit, so $P(S)y=0$.

Taking the characteristic polynomial for $P$, Bézout gives $q(S)y=0$ for $q=\gcd(P,X^L-1)$ over the rationals. The quotient $P/q$ annihilates $q(S)u$. The rational observation lattice then bounds the filtered residue cost by $\deg P-\deg q$. Gauss's lemma makes $q$ integral, ensuring that filtering preserves congruences. Performing the gcd over the rationals keeps the argument valid when $p$ divides $L$.

For the reverse direction one must show that a small filter output is realizable in the claimed number of coordinates. Divide integer lifts of the transition and the readout by separately chosen large integers congruent to one modulo $m$. The transition can have maximum absolute row sum at most $1/2$. The readout can make the innovation at most $\eta 2^{-n}$. The monic filter recurrence propagates all residues. For $s=\deg q$, choose the first $s$ rational outputs in their prescribed classes within $\eta$ of $y$, using density. The recurrence bounds first-period errors by $\eta(1+\sum_{i<s}|q_i|)^L$ by induction. With $a=(X^L-1)/q$, the additional uniform error after the first period is bounded by $2\eta\sum_j|a_j|$. Choose the initial errors and $\eta$ using the common strict slack. The zero filter-output dimension and the divisor $1$ both require their elementary zero-state conventions.

These checks revealed no counterexample under the stated assumptions. The 7C proofs cover selected steps. The general minimum remains a written result for review. For an arbitrary integer sequence the finite divisor list does not make $b(g)$ computable from a finite sample.

## Two deductions on output size for B25

The following arguments apply to one family. They are written deductions for assessment, outside the 7C theorem inventory. Let $f_n=2^n$, $m=2^k$, $k\ge1$, $h_n=\mathbf1_{L\mid n}$, $L\ge1$, and $0<\varepsilon\le1/L$. Include $n=0$. For a reduced fraction $r=a/b$, $b>0$, write $\operatorname{den}(r)=b$ and let $H(r)=\log_2\max(|a|,b)$. Bounded real outputs satisfy $H(r)=\log_2 b+O(1)$.

**The forced factor.** Apply the averaging argument to any rational annihilator $P$. The block $(y_{i+j})_{0\le i,j<L}$ differs from a permutation matrix by less than $1/L$ per entry. Permuting columns gives the identity plus an error of maximum absolute row sum below one, hence an invertible block. A nonzero annihilator of degree below $L$ would give a nontrivial dependence among its columns. Therefore $\gcd(P,X^L-1)=X^L-1$. The argument includes $L=1$. In addition, $w_n=u_{n+L}-u_n$ has $w_0\equiv 2^L-1\bmod m$, an odd unit. Thus $X^L-1$ alone cannot annihilate $u$, and the width is at least $L+1$.

**Minimum output growth at width $L+1$.** At this width the characteristic polynomial has the form $(X^L-1)(X-\alpha)$, $\alpha\in\mathbb Q$. Consequently $w_n=w_0\alpha^n$. The quotient $w_1/w_0$ gives $\alpha\equiv2\bmod m$ since $w_0$ is a unit. Boundedness of $w$ gives $|\alpha|\le1$. Both $1$ and $-1$ are odd and fail the congruence. For reduced $\alpha=a/b$, $b$ is odd and

$$
m\le |a-2b|<3b.
$$

Here $a-2b$ is a nonzero multiple of $m$ because $|\alpha|<1$. Write $b_*$ for the smallest odd integer strictly above $m/3$. Every such realization satisfies

$$
\log_2\operatorname{den}(u_n)=n\log_2 b+O(1),\qquad b\ge b_*.
$$

Indeed $u_n=c_{n\bmod L}+C\alpha^n$ with $C=w_0/(\alpha^L-1)\ne0$ and rational periodic $c$. Subtracting $C\alpha^n$ cancels the difference at lag $L$ identically. Multiplication or division by fixed nonzero $C$ changes a reduced denominator by at most a constant factor. The same holds for adding or subtracting one of finitely many fixed fractions. For example, adding a fixed rational of denominator $d$ changes a denominator $r$ to a divisor of $dr$. Subtracting that same rational gives the reciprocal bound. For $\alpha=0$ the output is periodic from step one and $b=1$.

The bound is attained. Choose $\alpha=(2b_*-m)/b_*$. Since $b_*<m$ (check $m=2$ separately), this fraction has modulus below one and is reduced. Choose a positive $Q\equiv1\bmod m$ with $Q>2/\varepsilon$. An $L$-cycle and one scalar transition give

$$
u_n=(1-1/Q)h_n+\alpha^n/Q.
$$

The first coefficient vanishes modulo $m$, the second term supplies $2^n$, and the uniform error is at most $2/Q$. At $k=1$, $\alpha=0$ and its zeroth power is one. This also proves the unrestricted width $L+1$ independently of the general IX-E formula.

A related constraint applies to the stored transition. Its trace is $\alpha+\mathbf1_{L=1}$. Thus $b$ divides the least common multiple of the diagonal denominators in every rational basis. Storing each entry separately requires at least $\log_2 b_*$ bits for those denominators in total. This counts ordinary binary encodings of reduced fractions. It gives no lower bound for all symbolic encodings.

**Minimum width at sublinear output height.** Impose $H(u_n)=o(n)$. The generating function $\ell(I-XA)^{-1}v$ is rational. By [Bell, Nguyen and Zannier, arXiv version, Proposition 3.5, p. 8](https://arxiv.org/pdf/1905.06450#page=8), every pole is a root of unity. Partial fractions give an eventual polynomial on each residue class of a common period, and boundedness makes those polynomials constant. A polynomial generating function has an eventually zero tail and satisfies the same conclusion.

Extend the eventual period $T$ of $u$ back to index zero to obtain $c$. Every $c_n$ has residue zero, by comparison with sufficiently late occurrences. Hence $t=u-c$ has finite support with last nonzero index $J\ge k-1$. For the characteristic polynomial $P$, $P(S)c$ is periodic and equals zero eventually, so it vanishes everywhere. Thus $P(S)t=0$. If the lowest nonzero coefficient of $P$ had index $i\le J$, evaluation at $J-i$ would leave just that coefficient times $t_J$. Therefore $X^k$ divides $P$. The earlier factor $X^L-1$ is coprime to $X^k$, giving width at least $L+k$.

Conversely take the periodic part $(1-1/Q)h_n$ and append the first $k$ values of $\alpha^n/Q$ from the preceding construction, using zero thereafter. A nilpotent shift of width $k$ supplies this correction. All tests pass and the outputs take finitely many values. The minimum under sublinear output height is exactly $L+k$.

## Transfer and limits

For ordered full binary trees with one leaf symbol, count leaves starting at one. The 7C transfer identifies the unary index with the leaf count minus one. A comb that repeatedly appends a leaf realizes the unary transition $x\mapsto B(x,v)$. In reverse, choose a linear section of the map $p\mapsto p(A)v$ on its image, extend that section to a linear map $g$ from the state space to rational polynomials, and define $B(x,y)=A g(x)(A)y$. For reachable powers the result is $B(A^i v,A^j v)=A^{i+j+1}v$. Thus every shape with the same leaf count gets the same score.

For $n$ leaves prescribe the residue $2^n\bmod 2^k$ and the pulse $\mathbf1_{L\mid n}$. With a uniform sublinear output height over all shapes the minimum is $L+k-1$. Indeed the comb gives a shifted pulse whose cyclic block is still a permutation matrix. In the shifted indexing the final forced transient occurs at $k-2$ for $k\ge2$. Conversely, use the shifted periodic term and $k-1$ transient corrections, then apply the transfer. At $k=1$ all prescribed residues vanish, and the periodic component alone suffices. A shape-dependent query changes the problem.

**A finite budget comparison.** In the unary experiment fix $L=3$, $\varepsilon=1/16$ and $k=4$. The smallest admissible odd denominator is seven, and one admissible scalar transition is $-2/7$. Choose $Q=49$. For the four-state device the denominator of the correction at $n=128$ is $7^{130}$, which requires 365 binary digits. The pulse is zero at that index. The tested seven-state device uses periodic part $512h_n/513$ and correction $2^n/513$ for $n<4$, then zero correction. The first four corrections and the periodic tail then require at most ten denominator bits per reduced output. Both devices meet the same accuracy and congruence tests.

The program checks both constructions for $L\in\{1,2,3,5,8,16\}$, $k=1,\ldots,10$ and $0\le n\le128$. Its 7,740 paired comparisons count index triples. A larger state space here buys a uniform bound on the length of the transmitted rational. The amount of memory required for an actual parser also depends on how many states must be live at once.

This targeted search covered tree and word minimization, residue recurrences, operator approximation, mean payoffs and coefficient heights. It did not cover every language or all unpublished work on rational approximation. It establishes no priority for IX-E or these deductions. Fixed parameter budgets, intermediate storage and parsing time remain separate questions. A useful experiment reports dimension, stored parameter bits and exact output bits at each tested depth separately.
