# Paper IX · Derivation Multiplicity and Arithmetic Precision

**Round 3 research note.** The statements below have hand arguments and finite tests. Independent review, Lean proofs and a priority assessment remain open.

## A finite translation

[Huang’s group field-theoretical linguistics draft](https://philarchive.org/rec/HUATGF), §§3.3–3.4, separates generation of a structure from interpretation. Retain an ordered boundary, a finite set of active interaction types and a sum over histories. Here every history is a chain. There is no assumed quantum dynamics, group integral or interpretation of the coefficient as a probability.

Start with three empty blocks. Each of $n$ interactions prefixes the same bit to each block. There is one rule for 0 and two distinct rules for 1, each with weight one. The latter can be implemented through two differently named intermediate symbols. Every rule consumes one ordered triple and produces one ordered triple. Read the result as $u\#v\#w$, with all three words of length $n$. The supplied depth fixes the number of prefix operations.

Deleting the outer prefix recovers a unique previous triple. At each position with a 1 the rule identity remains free. Thus for $s(u)$ the number of ones, the full count table and its squared norm are

$$
T_n(u,v,w)=[u=v=w]2^{s(u)},\qquad \|T_n\|_F^2=5^n. \tag{IX.1}
$$

A packed representation may share the predecessor. Its two outgoing alternatives must still contribute twice. At each step a single shared bit with local weight 1 or 2 applied at exactly one site generates the next layer. This is a direct ordered tensor translation of the rules. The resource question concerns the cost of replacing all such shared choices by pairwise indices and a charged global choice.

## A measurable comparison

Place the three blocks at the vertices of a unit equilateral triangle. Each of $m\ge1$ alternatives computes a table via three pairwise latent indices of sizes $a,b,c\ge1$ and unrestricted rational local maps, for example

$$
Z_j(u,v,w)=\sum_{i=1}^a\sum_{t=1}^b\sum_{l=1}^c
 A_j(u,i,t) B_j(v,t,l) C_j(w,l,i).
\tag{IX.2}
$$

Sizes may vary by alternative. Set $Z=\sum_j Z_j$, $W=\max_j\log_2(a_j b_j c_j)$ and charge $C=W+\tfrac32\log_2 m$. The shared choice costs half the triangle perimeter times its bit length. No auxiliary sites are allowed. Tables, coefficient size and preprocessing time are free. Require both

$$
\|T_n-Z\|_F\le\varepsilon_n\|T_n\|_F,\qquad
T_n-Z\in 2^{k_n}\mathbb Z_{(2)}^{2^{3n}},
\quad k_n\ge1. \tag{IX.3}
$$

The precision $k_n$ is an integer. Here $\mathbb Z_{(2)}$ consists of rationals with odd denominator. Congruence applies to the final table. Individual rational factors may have even denominators. This is simultaneous approximation of the same output. P00 equation (16) instead permits a split into two separate errors. The argument below is independent of that external estimate.

## Candidate IX-A · Finite lower bounds

Write $B(n,k)=\sum_{0\le t\le n,\ t<k}\binom nt$. Let $S_r$ be the sum of the $r$ largest entries in the list $4^{s(u)}$, capped at the whole list. For any representation satisfying (IX.3), put $r=\lfloor 2^{2C/3}\rfloor$. Then

$$
r\ge B(n,k_n),\qquad 3 S_r\ge (1-\varepsilon_n^2)5^n. \tag{IX.4}
$$

**From wires to slices.** A slice is a function of one word times a function of the other two. Group a term of (IX.2) by the pair of indices incident on a chosen site. The cheapest site gives at most $\min(ab,bc,ca)\le(abc)^{2/3}$ slices. Summing the counts over alternatives gives at most $r$ slices, even when the preferred site changes between terms.

**Arithmetic bound.** Restrict every word to the set $s(u)<k_n$ of size $N=B(n,k_n)$. Write the restricted output using $r_x,r_y,r_z$ slices in the respective orientations with total at most $r$. If $r_x\ge N$ we are done. Otherwise find a vector $d\in\mathbb Z_{(2)}^N$ orthogonal to the $r_x$ first-site factors, with at least $N-r_x$ coordinates equal to 1.

For this step, put the factors in rows of a rational matrix. For each nonzero row choose a nonzero entry of smallest 2-adic valuation, divide the row by that entry and eliminate that column from other rows. Subsequent pivot rows have zeroes in earlier pivot columns. At each step the normalized row has odd-denominator entries. After eliminating above and below, the pivot rows remain in this ring. Give every free variable value 1 and solve for the pivot variables. This proves the assertion even when the original slice factors do not reduce modulo $2^{k_n}$.

Contract the first site against $d$. The remaining matrix has rational rank at most $r_y+r_z$. On the principal submatrix indexed by the free coordinates, row $u$ equals $2^{s(u)}$ times the corresponding unit row modulo $2^{k_n}$. Divide that row by $2^{s(u)}$. The resulting matrix reduces to the identity modulo two, so its determinant is nonzero over the rationals. Hence $r_y+r_z\ge N-r_x$. Direct reduction of the original table modulo two would see just one word. The row divisions are essential.

This reasoning also gives the exact slice rank of any three-way diagonal over $\mathbb Z/2^k\mathbb Z$ when slices are products over that ring. Lift a putative decomposition to integers and apply the same argument using the valuations of the nonzero diagonal entries. One slice per nonzero entry attains the bound. The rank meant here counts slices, without any freeness assumption on their spans.

**Real bound.** In each mode project orthogonally onto the span of its single-word slice factors, using projectors $P_x,P_y,P_z$ extended by identities on the remaining modes. Their complementary product $Q=(I-P_x)(I-P_y)(I-P_z)$ kills $Z$. The three projections commute, so $I-Q\le P_x+P_y+P_z$ in positive semidefinite order. For each $P_i$ the captured energy is a sum of $4^{s(u)}$ times diagonal projection entries in $[0,1]$ with total at most $r$. It is at most $S_r$. Meanwhile $\|QT_n\|_F\le\|T_n-Z\|_F$. Together these give (IX.4).

**Sharper real comparison.** One can remove the factor three. Let $N_0=2^n$, let $R_i$ be the three complementary projectors on their individual mode spaces, and let $D$ be the diagonal matrix of count weights. Put $H=R_x\circ R_y$ for entrywise product. This is the compression of $R_x\otimes R_y$ to the diagonal, a positive contraction with trace at least $N_0-r_x-r_y$ by the diagonal entries. Here $r_i$ count slices before restriction. Use real factors and projections throughout this calculation.

The squared residual after projecting out the slices is $\mathrm{tr}(R_z D H D)=\|H^{1/2}D R_z\|_F^2$. Let $M$ project orthogonally off the range of $H^{1/2}D(I-R_z)$. Projecting on the left can only decrease this norm, and $M H^{1/2}D R_z=M H^{1/2}D$. Therefore the residual energy is at least $\mathrm{tr}(D^2 H^{1/2} M H^{1/2})$. The second factor is a positive contraction whose trace is at least $N_0-r$ since the discarded rank is at most $r_z$. Its diagonal entries lie between zero and one. Pairing them with the squared weights costs at least the sum of the smallest $\max(0,N_0-r)$ weights squared. This yields $S_r\ge(1-\varepsilon_n^2)5^n$. Keeping the largest diagonal weights attains the real error for a slice budget. This last construction has no modular guarantee.

## Candidate IX-B · Optimal asymptotic cost

Let $k_n/n\to\alpha\ge0$ and let $h$ denote binary entropy in bits, with $h(0)=h(1)=0$. Every sequence with $\varepsilon_n\to0$ satisfies

$$
\liminf_{n\to\infty}\frac{C}{n}\ge
\frac32\max\{h(4/5),h(\min\{\alpha,1/2\})\}. \tag{IX.5}
$$

A sequence attains this limit, including under the restriction $m=1$. The tolerance here may vanish at a rate chosen by the construction. A preassigned exponentially small tolerance would be a different problem.

**Lower bound.** The exponential rate of $B(n,k_n)$ follows by bounding the sum between its largest binomial coefficient and $n+1$ times that coefficient, and applying Stirling's formula. The normalized squared weights $4^{s(u)}/5^n$ are a Bernoulli product distribution with probability $4/5$ of a 1. The window $|s(u)-4n/5|\le n^{3/4}$ has probability tending to one by Chebyshev's inequality. Inside it every word has probability $2^{-n h(4/5)+O(n^{3/4})}$. Consequently any set carrying at least a fixed positive mass needs $2^{n h(4/5)-o(n)}$ words. Apply (IX.4).

**Upper bound.** Keep the union of that window and $s(u)<k_n$. Discarding the remaining diagonal entries preserves the residue and loses at most $4/(25\sqrt n)$ of the squared norm by Chebyshev's inequality. The number $M$ retained has logarithm equal to $n$ times the maximum in (IX.5), up to $o(n)$. One product per retained word gives $W=0$, $m=M$.

For one alternative use the classical progression-free construction. In $[1,L]$ choose a set $D$ of size $L^{1-o(1)}$ with no nonconstant three-term arithmetic progression. Select $M$ triples $(x,x+d,x+2d)$ with $1\le x\le L$ and $d\in D$, taking $L= M^{1/2+o(1)}$ large enough. Assign each triple a distinct retained word. Use the three coordinates as latent indices of size at most $3L$. Each incident pair determines a unique selected triple when it occurs. Output its word, with its entire count weight at one site, and give unused pairs zero. Any surviving contraction has successive differences $d_1,d_2$ and half its total difference $d_3$ all in $D$. The equation $d_1+d_2=2d_3$ forces equality. Hence only the selected triples survive, with the required coefficients. This achieves $W\le\tfrac32\log_2 M+o(n)$. Local tables can be exponentially large.

**Consequence.** The first increase above the real-only rate occurs for $\alpha>1/5$, since $h(4/5)=h(1/5)$. At $\alpha\ge1/2$ the full leading cost $3n/2$ returns. A grammar with only one rule for 1 recognizes precisely the same language. Its count table is uniform on the diagonal and already costs $3n/2+o(n)$ for vanishing real error alone. Ambiguity changes the precision trade-off while membership stays fixed.

## Failure tests and proof priorities

| Proposed inference | Finite obstruction |
| --- | --- |
| Zero parity means rejection | The three blocks 1, 1, 1 have two derivations. Reversing the sign of the second rule also makes the signed total zero. |
| High average classification accuracy suffices | Rejecting every triple has accuracy $1-2^{-2n}$ and relative Frobenius error 1 on the count table. |
| Modulo two captures all precision levels | At length four, $k=1,2,3,4,5$ requires respectively 1, 5, 11, 15, 16 surviving diagonal entries. |
| A small grammar gives a small charged network automatically | Expanding one alternative per accepted triple makes all pairwise wires trivial and uses $2^n$ alternatives. Recognizing a single triple needs only two string comparisons. |

Prioritize the history bijection, the arithmetic contraction lemma and the projection inequality for formalization. A simpler first target fixes one alternative. Then ordinary matrix flattenings and row division suffice for the arithmetic bound. Variable slice orientations are the reason for the more general argument. The one-alternative upper bound invokes an external progression-free set theorem. No conclusion about the cost of human interpretation, parser runtime, a quantum field, or free shared hyperedges follows from the stated comparison.

## Prior work and scope

- [Seki et al.](https://doi.org/10.1016/0304-3975(91)90374-B), [Goodman](https://aclanthology.org/J99-4004/) and [Chiang and Riley](https://arxiv.org/abs/2010.12048) supply tuple grammars, semiring parsing and grammar-generated factor graphs. The finite translation here specializes established ideas.
- [Tao, Lemma 1](https://terrytao.wordpress.com/2016/05/18/a-symmetric-formulation-of-the-croot-lev-pach-ellenberg-gijswijt-capset-bound/) gives the diagonal slice argument over fields. The valuation-sensitive lift and the simultaneous precision trade-off are the parts to compare further with prior work.
- [Arithmetic tensor geometry](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex) motivates the placement and cost. Its discussion of the triangle inequality for the three-site diagonal cites the progression-free extraction. See also [Gowers and Janzer, §1](https://doi.org/10.1017/S0963548320000589) for the graph construction. The extraction itself is established.
