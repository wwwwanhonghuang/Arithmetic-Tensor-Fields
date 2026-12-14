# Paper IX · Recursive Counts and Periodic Interpretation

**Status.** These are written arguments for review. The checks accompanying this note cover finite instances. Priority and formal verification remain open. The main result is an exact dimension formula for a single rational output carrying two readings at every depth. The same counting series is used as the real and arithmetic target in the earlier fixed-matrix problem. Here two observers can request different functions on the same grammar. The distinction is essential when the number of derivations grows and the interpreter returns a bounded answer.

## A grammar and two observers

In [Huang, §3.4](https://philarchive.org/archive/HUATGF#page=20), a generated structure is passed to an interpretive system. A finite experiment can retain this separation. Take an ordered sequence of ambiguous clauses such as “I saw the student with a telescope.” Admit precisely two attachment histories in a controlled grammar, noun and verb. Assume different occurrences have independent choices. A derivation attaches one mark to each verb reading, so the history polynomial at length $n$ is $(1+z)^n$. Evaluation at one gives $f_n=2^n$. The empty sequence has one history.

A second observer checks a formatting constraint. A record is ready to close when the number of clauses is a multiple of a prescribed block length $L\ge1$. Its score is $h_n=\mathbf1_{L\mid n}$. For $L=1$ this is also support recognition on the specified unary domain. Both observers read **one scalar** $u_n$. Ordinary distance is used for $h_n$ and an exact residue test for $f_n$. This requirement makes the problem different from sending two independent outputs. A real measurement at finite precision does not by itself recover the residue of a rational number. The second observer needs an exact representation or an independent audit of that representation.

These rules are an explicit restricted interpretation inspired by the earlier proposal. They do not reconstruct its Fock space, field amplitudes or semantic dynamics. The clause example supplies a repeatable test for a parser. No claim about human comprehension follows.

## Arithmetic preparation and the status of IX-C and IX-D

Fix a prime $p$, a precision $k\ge1$, $m=p^k$, $R=\mathbb Z/m\mathbb Z$ and $D=\mathbb Z_{(p)}$, the rationals with denominator prime to $p$. Let $\mu(M)=\dim_{\mathbb F_p}M/pM$ for a finitely generated $R$-module. This counts the least generators. Lifts of a basis generate since $M=N+pM$ implies $M=N+p^kM=N$ for the span $N$ of the lifts. A submodule of $R^d$ needs at most $d$ generators by lifting it to a submodule of the free $D$-module $D^d$ and reducing a basis.

For a series $g$ on trees, let $M_g$ be the $R$-span of its columns $(g(c[t])\bmod m)_c$ over all one-hole contexts $c$. For a unary series $g_n$ these are the shifts $S^j g$ with $(Sg)_n=g_{n+1}$. Write $b(g)=\mu(M_g)$ and assign $+\infty$ if the module is not finitely generated.

**IX-C survives the audit for independent branches.** The least free linear dimension for residue agreement is $b(g)$. Replacing one child at a time respects relations between the columns, because the remaining arguments are themselves part of the test context. Thus constructors descend to multilinear maps on the module. Lift the values on generator tuples to free coordinates, and extend multilinearly. Conversely, reachable states in any free realization map onto the module by context evaluation. The submodule bound just proved gives the lower estimate. Zero dimension is permitted for zero output.

The same lower bound holds with rational internal coefficients if all completed outputs lie in $D$ and have the prescribed residues. For a $d$-coordinate rational realization, the rational rank of its context columns is at most $d$. Pick at most $d$ context rows separating their rational span, by successive elimination of the kernel of evaluation. Their $D$-span $U$ of complete columns embeds in $D^d$ by these evaluations, so is free of rank at most $d$. Reduction in **all** coordinates maps $U$ onto $M_g$. This argument will also apply to differences of scores.

**IX-D survives the audit for one cut.** For an integer block $H$, a rational approximant congruent to $H$ entrywise must have rank at least the count of its target's Smith factors of valuation below $k$. In Smith coordinates divide the corresponding square minor row by row by these factors. The scaled minor reduces to the identity modulo $p$. The retained Smith factors themselves supply an integral feasible product. At or above this rank threshold the squared Frobenius infimum is the singular-value tail in the original coordinates. Indeed, approximate each factor of a real optimum by fractions with denominator $Q$ prime to $p$ in the chosen integral factor's class, incurring entry error at most $m/(2Q)$. The converse is the usual [Eckart–Young bound](https://doi.org/10.1007/BF02288367). A strict gap between singular values can force a unique real optimum that fails the arithmetic condition. An infimum can therefore remain unattained. No single matrix factorization supplies a reusable recursive device without compatibility conditions.

## An exact minimum over every unary depth

Let $f_n$ be any integer sequence, $h_n$ any real $L$-periodic sequence and $\varepsilon>0$. Charge the dimension $d$ of a **single** rational representation

$$
u_n=\ell A^n v,\qquad n\ge0,
$$

where $A$ is a fixed $d$ by $d$ rational matrix. Require $u_n-f_n\in mD$ for all $n$ and $\sup_{n\ge0}|u_n-h_n|<\varepsilon$. No bound is placed on stored heights and no sign restrictions are imposed. For a polynomial $q$, $q(S)$ acts by a finite linear combination of shifts.

**Proposed theorem IX-E.** The least dimension is

$$
\boxed{\displaystyle
 \min_{q}\bigl(\deg q+b(q(S)f)\bigr)}
$$

over monic rational divisors $q$ of $X^L-1$ whose kernel on real $L$-periodic sequences contains a $y$ with $\|y-h\|_\infty<\varepsilon$. All these divisors have integer coefficients by Gauss's lemma. The divisor $1$ permits only $y=0$. The test on $y$ is a finite system of real linear inequalities. For rational data one can use rational linear programming. The formula charges the periodic part and the arithmetic correction after filtering out the periodic part.

**Lower bound.** Suppose $u$ is feasible. The characteristic polynomial $P$ of $A$ annihilates $u$ by Cayley–Hamilton. For $d=0$ take $P=1$. The bounded sequence of averages

$$
 y^{(N)}_i=\frac1N\sum_{j=0}^{N-1}u_{i+jL}
$$

has a subsequence converging on the first $L$ indices. For every fixed $i$, the difference of the averages at $i+L$ and $i$ equals $(u_{i+NL}-u_i)/N$, which tends to zero. The same subsequence therefore converges pointwise to an $L$-periodic $y$. Its error is at most $\|u-h\|_\infty<\varepsilon$. Each average obeys the recurrence $P$, so $P(S)y=0$. Bézout's identity gives $q(S)y=0$ for $q=\gcd(P,X^L-1)$ over $\mathbb Q$.

The rational sequence $w=q(S)u$ obeys the monic recurrence $P/q$ of degree $d-\deg q$. It therefore admits a rational shift register of that dimension. Its outputs reduce to $q(S)f$ because $q$ has integer coefficients. The rational lower bound in IX-C yields $b(q(S)f)\le d-\deg q$. This argument handles coincident roots after reduction modulo $p$, including $p\mid L$.

**Upper bound.** Fix an eligible $q=\sum_{i=0}^s q_iX^i$ with $q_s=1$, a corresponding $y$, and finite $b=b(q(S)f)$. First construct a $b$-coordinate rational realization of a summably small sequence $w$ congruent to $q(S)f$. Lift the residue transition, initial vector and readout to integer representatives. Divide the transition by an arbitrarily large integer congruent to one modulo $m$ so that its maximum absolute row sum is at most $1/2$. Divide the readout by another such integer. Then $|w_n|\le\eta\,2^{-n}$ for any chosen $\eta>0$, and all residues are unchanged. If $b=0$ use $w=0$.

Choose $s$ rational initial values $u_i$ in their required classes arbitrarily close to $y_i$ and generate the rest by

$$
 u_{n+s}=w_n-\sum_{i=0}^{s-1}q_i u_{n+i}.
$$

This uses $s$ register coordinates in addition to the $b$ states for $w$. For $s=0$ read $u=w$ directly. Induction gives the correct residue at every depth. Write $a=(X^L-1)/q$ and $e=u-y$. The first $L$ errors can be made arbitrarily small because only finitely many steps are involved. Moreover

$$
 e_{n+L}-e_n=(a(S)w)_n,\qquad
 \|e\|_\infty\le\max_{0\le i<L}|e_i|+2\eta\sum_j|a_j|.
$$

Here the subscript on $a_j$ denotes a polynomial coefficient. Choose the two error terms smaller in sum than the slack $\varepsilon-\|y-h\|_\infty$. This completes the proof.

**A quantitative choice.** Set $C=1+\sum_{i<s}|q_i|$. If the initial errors are at most $\eta$ and the innovation bound above holds, the first $L$ errors are at most $C^L\eta$ by induction. A common denominator $Q$ prime to $p$ with $Q\ge m/(2\eta)$ suffices for rounding the initial values. The readout denominator must separately meet the innovation bound. These estimates control stored parameters. The exact denominator of a computed output can grow with depth.

## Consequences and counterexamples

**Pulse interpreter.** If $h_n=\mathbf1_{L\mid n}$ and $0<\varepsilon\le1/L$, a feasible periodic $y$ has rank $L$ on the block $(y_{i+j})_{0\le i,j<L}$. After a column permutation it differs from the identity by a matrix of maximum absolute row sum strictly below one. Hence no recurrence of order below $L$ annihilates $y$. The exact cost becomes

$$
 L+b\bigl((S^L-I)f\bigr).
$$

For $f_n=a^n$ with integer $a\ge1$, the difference series is $(a^L-1)a^n$. Its residue minimum is zero if $a^L\equiv1\bmod m$, and one otherwise. At $a=3$, $p=2$, $L=2$, the total cost is two through precision three and three thereafter. A parity check alone misses this transition. At $a=2$ and $p=2$ the minimum is always $L+1$.

**Strictness of the tolerance.** At $L=2$ the pulse block is $(1,0)$. The kernels of $X-1$ and $X+1$ both have distance $1/2$ from this target. For $a=2$ and $p=2$, the dimensions for strict tolerances $\varepsilon\le1/2$, $1/2<\varepsilon\le1$ and $\varepsilon>1$ are respectively three, two and one. For a non-strict tolerance the construction would require a separate attainment test.

**Finite horizons can mislead.** At $a=2$, $p=2$, $L=1$ a one-coordinate model $u_n=(1+1/Q)^n$ with $Q\equiv1\bmod m$ has the right residues and converges to one on every fixed finite window as $Q\to\infty$. A scalar model $c\alpha^n$ must have $c\equiv1$ and $\alpha\equiv2\bmod m$. Thus $|\alpha|\ne1$. The uniform error is at least one and equals one for $c=1,\alpha=2/(1+m)$. With two coordinates, let $x=1-1/Q$ and use $u_n=x+(1-x)\alpha^n$. The uniform error is $1/Q$ and every arithmetic test still passes. At zero tolerance the desired constant score fails already at $n=1$.

**Nonfree arithmetic correction.** Take two disjoint derivation families with $f_n=2^n+4^n$. At $L=2$ their difference is $3\cdot2^n+15\cdot4^n$. Modulo four its leading Hankel block is $\left(\begin{smallmatrix}2&2\\2&0\end{smallmatrix}\right)$. Its image requires two generators even though all entries vanish at parity. Two exponential terms give the matching upper bound. The pulse costs four coordinates at precision two.

## Branching and the scope of a repeated context

A finite rational device makes $M_f$ finitely generated by the lattice argument above. For any fixed one-hole context $C$ in a tree grammar, write $T$ for the induced transition on $M_f$. Suppose a real target takes values in $[0,1]$ and satisfies $h(C^n[t])=\mathbf1_{L\mid n}$ on some ray. Any uniform approximation of error below $1/L$ satisfying the residue tests everywhere requires at least

$$
 L+\mu\bigl((T^L-I)M_f\bigr)
$$

coordinates. Indeed, act by $C$ on the rational observation lattice $U$ in IX-C. Its characteristic polynomial contains $X^L-1$ by the pulse argument on that ray. These roots are distinct in characteristic zero, so the rank of the image of the corresponding $L$th power minus the identity is at most $\operatorname{rank}_D U-L$. Reduction maps the image onto $(T^L-I)M_f$, proving the bound. In particular it is $L+b(f)$ if $T^L-I$ is onto. Invertibility modulo $p$ on $M_f/pM_f$ suffices, by the generator lifting argument.

If $h$ itself has an $L$-coordinate rational realization with completed scores in $D$, the upper bound $L+b(f)$ follows by direct sum. Choose nonnegative integer lifts of the residue realization. Divide each table by an integer congruent to one modulo $m$ until the row sums are at most one, counting all input tuples. Do the same for preparations and readout. Every state coordinate and the resulting score $v$ lie in $[0,1]$ by induction. With $Q\equiv1\bmod m$ positive, the score $(1-1/Q)h+v/Q$ has the required residues and uniform error at most $1/Q$. This gives equality in the surjective case.

For a concrete branching test concatenate clauses along any ordered binary tree. Count histories separately per tree. The multiplicity is $2^n$ at $n$ leaves. The interpreter keeps the leaf count modulo $L$ by cyclic convolution on $L$ states. A context appending one leaf multiplies multiplicity by two, so at $p=2$ the difference multiplier $2^L-1$ is a unit. For $k\ge2$, $b(f)=1$ and the cost is $L+1$. The ray starts at a tree with $L$ leaves. At $k=1$ the arithmetic series on nonempty trees vanishes and the cost drops to $L$. Including an empty clause sequence as a separate legal leaf would change that conclusion. Reuse of a latent attachment decision at several leaves also changes the count.

## A full binary tree extension

Suppose every ordered full binary tree with $n\ge1$ leaves has the same prescribed count $f_n$ and the same periodic real target $h_n$, independent of shape. Allow one leaf and one ordered binary constructor. Apply IX-E to the shifted sequences $F_j=f_{j+1}$ and $H_j=h_{j+1}$ for $j\ge0$. The resulting unary minimum is also the exact tree minimum at every strict tolerance.

A tree device restricts to the comb obtained by repeatedly appending a leaf on the right. This gives the unary lower bound. Conversely let $u_j=\ell A^j v$ realize a feasible unary approximation of positive dimension $d$. Use the rational algebra $\mathbb Q[X]/(P)$, with $P$ the characteristic polynomial of $A$. The leaf has state 1. Combine children $x,y$ by $Xxy\bmod P$. Read the basis element $X^i$ as $\ell A^iv$ for $0\le i<d$. Cayley–Hamilton makes this prescription consistent on every power. A tree with $n$ leaves has state $X^{n-1}\bmod P$ by induction. It gives the required rational output independently of shape. The zero device handles dimension zero. The construction relies on the freedom of rational internal tables. Queries that distinguish the two attachments of a particular phrase or mark the left and right branches differently require additional analysis.

**Reducing the search.** For monic divisors $q$ and $q'=qr$ of $X^L-1$ with $\deg r=t$, the map $r(S)$ sends $M_{q(S)f}$ onto $M_{q'(S)f}$. Its kernel embeds by its first $t$ entries in $R^t$ since the recurrence is monic. The kernel therefore needs at most $t$ generators. Lifting generators of the image gives

$$
 b(q(S)f)-t\ \le\ b(q'(S)f)\ \le\ b(q(S)f)
$$

in the finite case. A finite image also implies a finite source. The objective in IX-E cannot decrease on passing from $q$ to a multiple, so inclusion-minimal eligible divisors suffice.

## Prior work and limits

- [Aristote and Petrişan, Remark 25 and Theorem 26](https://etaps.org/files/2026/fossacs-2026.pdf#page=49) give the categorical tree minimization framework including modules. [Localization of weighted automata, Proposition 15](https://arxiv.org/pdf/2504.16596#page=8) concerns changes of scalars for word automata. The objective here counts free coordinates, including the case of torsion in the image.
- [Huang, Lv and Wang, Lemmas 2.1–2.2](https://arxiv.org/pdf/1705.04610#page=3) connect inner rank over prime-power residue rings to the nonzero Smith factors. [Reeds and Sloane](https://neilsloane.com/doc/Me111.pdf) address shortest shift registers modulo a composite integer. The period test in IX-E uses arithmetic corrections after a rational recurrence factor has been selected.
- [Rabusseau and collaborators](https://proceedings.mlr.press/v51/rabusseau16.pdf) study low-rank approximation of weighted tree automata. [Lacroce and collaborators](https://arxiv.org/abs/2306.00135) optimize a unary Hankel spectral norm and analyze square-summable error. A nonzero periodic pulse is outside the square-summable target class. The criterion here is a strict supremum over every output together with a congruence at every depth.

The divisor minimum and its tree bound deserve further comparison with recurrence synthesis and arithmetic automata. No priority claim is made. Tests cover 160 unary constructions, three strict-tolerance tables, a nonfree difference module and all 197 ordered full binary shapes with one through seven leaves. These finite tests do not prove the infinite-depth statements.
