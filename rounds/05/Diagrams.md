# Papers V and VI · Marked coefficients and repeated propagation

The four claims survive the audit under the specified counting measure, ordered external legs and fixed odd-denominator lattice. The precision limit in VI-B requires a universal quantifier over lists. An individual interaction can even improve agreement with the coarse line.

## V-A · Extension counts and signs

Use the unitary ternary characters before reduction. The pair identification at a holomorphic vertex sums two incoming indices to zero. Conjugation reverses both signs and gives the same equation. The twelve inverse square-root factors at each vertex cancel the six factors of three. A contraction between opposite vertex types equates the two mode labels. Of the 27 triples only the nine with zero total survive the simultaneous translation average.

For each color pair the strand graph has degree two at internal vertices. The pair $(0,j)$ has exactly two ends, one on each marked leg. Its unique open path starts and finishes with a color-zero propagator. Alternation gives odd length, with an even number of vertex sign flips, so the output momentum equals the input. Every cycle has even length. For an allowed triple $k$, the assignment $q_{0j}=k_j$, $q_{12}=0$, $q_{13}=k_1$, $q_{23}=k_2$ extended by antisymmetry has zero row sums. Using the same row on every line of its color satisfies all vertex and propagator constraints. The closed variables therefore form a nonempty affine fiber of size $3^{f-r}$ over the ternary field.

Write $s(k)$ for the number of nonzero slots. Every exponent $L$ has parity $s(k)$ because each active closed strand contributes an even number and each active open one contributes an odd number. Thus $7^{-L}=7^{s(k)}$ modulo 16. This supplies the hypotheses of `Orders.strand_sum`. Pair the modes $k$ and $-k$ in the inverse transform. Their eigenvalues agree by negating assignments and their phases add to 2 or $-1$. Division by 27 is permitted. Consequently the congruence holds entrywise in the original label basis.

## V-B · Marking, division and rank

Work first with formal series in characteristic zero. At order two the individual expansion factor $1/(2!)^2$ cannot be reduced at two. Any component containing an external mark has balanced internal vertex counts by color 1. Balance of color 0 then places both marks in that component. Isolating $j$ internal vertices of either kind for the marked component gives $\binom nj^2$ choices. This converts the two factorial denominators exactly into those of the marked and vacuum series. Their convolution proves vacuum cancellation.

An automorphism fixing a mark fixes its unique neighbor and then each incident neighbor by color. Connectivity fixes every vertex and line, giving orbit size $(n!)^2$ for each connected marked graph. This restores integral combinatorial weights before reduction. Counting all labeled pairings gives $(n!)^4$ in the vacuum and $(n+1)!(n!)^3$ with marks. After factorial division the vacuum count series reduces to $1+t$ modulo two and the marked numerator to 1. Every coefficient of the quotient is odd. Each surviving graph has the same reduction modulo two by V-A. This supplies the inputs to `Orders.connected_rank` and gives rank nine. The zero-mode sum is odd, so each order can be normalized separately. The conclusion depends on including every connected graph with ordered marks.

## Independent coefficient calculation

The checker expands the 27 allowed Fourier monomials of the interaction without enumerating diagrams for its coefficients. Let $c_a$ count the multiplicity of occupation vector $a$ in $V^n$, with one slot per color and invariant mode. Put $z=1/7$ and $d(a)=\sum_{i,k}a_{ik}s(k)$. The unscaled vacuum moment is

$$
\sum_a c_a^2\left(\prod_{i,k}a_{ik}!\right)z^{d(a)}.
$$

For a diagonal insertion of mode $k$, multiply each term by $(1+a_{0k})z^{s(k)}$. Matching the other colors fixes the total momentum of color zero coordinate by coordinate. Distinct external modes therefore cannot contribute. Divide both moments by $(n!)^2$ and perform formal series division by exact arithmetic. This recovers both low-order spectral tables. Evaluation of the connected polynomials at $z=1$ gives the assignment sums $1,3,45,1035,30741$ through order four. A separate labeled orbit census gives $1,1,7,97$ connected types through order three. These finite checks complement the general argument.

## VI-A · Path functionals

Sum the omitted vertices interval by interval. A retained path has weight $\prod_j (C^m)[x_j,x_{j-1}]$. Matrix equality modulo $2^k$ suffices for every test. Conversely, even at any one fixed path length $d\ge1$, an indicator prescribing the first two retained labels and leaving all others free recovers the corresponding matrix entry by unit column sums. Restricting tests to constants loses this implication.

The cleared factor 9261 in `Covariance.all_entries` is odd. The coordinate change is bijective. Hence `Covariance.bare` and `Dyadic.period_iff` yield the claimed path criterion. Raw-label convolution confirms the first failure through $m=257$.

## VI-B · A uniform guarantee and two exceptions to pointwise sharpness

At a passing precision through four digits every individually normalized coefficient reduces to $C$. This is the premise of `Orders.fixed_orders`. At five digits the mode $(1,1,1)$ gives $z^{13}$ after normalizing the first coefficient because its zero mode reduces to 3. The difference from $z^3$ is 16 modulo 32. Further bare factors are units on this mode. Thus the all-bare list and the list with one order-one insertion cannot both agree with the target. Even lengths already fail uniformly at modulus four.

Individual lists behave differently. Exact inverse transforms of the first two coefficient tables give the following largest passing precisions. The last column uses the difference from $C$ at output 001 and input 000.

| Product | Passing bits | First failing residue |
| --- | ---: | --- |
| $C^3$ | 4 | 16 modulo 32 |
| $C^2B_1$ | 5 | 32 modulo 64 |
| $B_2$ | 7 | 128 modulo 256 |

The checker tests all 3,905 lists of lengths one through five with orders zero through four. These statements concern fixed normalized coefficients and repeated lines. They yield no probability distribution on order, invariance under arbitrary cellular moves or emergence of spacetime.
