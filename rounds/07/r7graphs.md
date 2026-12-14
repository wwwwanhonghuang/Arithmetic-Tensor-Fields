# Referee report on Papers V and VI

**Recommendation.** Retain both finite theorems, with revisions to the Fourier conventions, the status of the coupling expansion and the interpretation of the limits. I found no counterexample to V-A, V-B, VI-A or VI-B under the printed conventions. This report evaluates the Round 6 text at commit `521d7bb`. The proposed extensions below are written arguments with finite tests. They are outside the earlier Lean proof set.

## Paper V

### Measure, signs and graph weights

The covariance is positive definite on the nine-dimensional invariant subspace and singular on its orthogonal complement. Its interpretation depends on counting measure at each argument. Independent circular complex Gaussian coordinates on that subspace suffice to define every moment used here.

In §4 separate the character $\chi_k(x)=\exp(2\pi i k\cdot x/3)$ from the counting-orthonormal basis vector $e_k=\chi_k/\sqrt{27}$. This resolves the normalization change between §§4 and 7. The modulation taking values $2,-1$ in §7 uses $\chi_{111}+\chi_{222}$. The corresponding sum of the two basis vectors is smaller by $\sqrt{27}$.

The vertex sum imposes opposite momenta between slots because the two incident characters use the same argument. A line between conjugate fields equates the momenta. The six factors of three from vertex summation cancel the twelve single-slot normalization factors. Each open two-color path switches signs an even number of times. The antisymmetric assignment in §4 extends every allowed external triple, so the affine fiber size is independent of that triple. Pairing opposite modes before arithmetic reduction avoids using a nonexistent reduction of arbitrary complex phases.

For the recurrence in §5, the complement of the marked component can have several components and can be empty. Replace “the two components” by “the marked component and its vacuum complement.” Fixing the two ordered external marks and every color forces connected automorphisms to be trivial. Vacuum removal precedes division into graph orbits. Reducing the separate exponential factors at order two would try to reduce $1/4$. This is an essential order of operations.

The external melonic count uses the unit-weight rooted colored trees of [Bonzom et al., Section IV.A and Eq. (4.25)](https://arxiv.org/pdf/1105.3122). Take $D=3$ there. Define the restricted class recursively by inserting a two-vertex melon on an active line, with the root fixing the direction of successive insertions. The count series is distinct from the sum of model-dependent amplitudes. Parity links the two because every graph contributes an odd scalar in the theorem.

### Scope of the perturbation series

The analytic limitation in §2 can be made decisive. Fix a color-one matching in $n!$ ways, order its pairs in $n!$ ways along a path from the first mark to the second, then use color zero for the connections between consecutive pairs and the two ends. The vertex types fix the orientation. Colors two and three can be matched arbitrarily. These $(n!)^4$ labeled contractions are distinct and connected. The orbit formula gives at least $(n!)^2$ graph types. At boundary momentum zero every graph contributes at least one from the zero assignment. Thus $\lambda_n(0)\ge(n!)^2$. The real or complex connected zero-mode series has radius zero. This argument concerns ordinary series convergence, leaving alternative summation methods open.

### A sharp arithmetic comparison after summation

Let $A_0=C$, $d_n=\lambda_n(0)$, and $0\ne t\in2\mathbb Z_{(2)}$ with $m=\nu_2(t)$. Put $D(t)=\sum_{n\ge0}t^nd_n$ and $M(t)=D(t)^{-1}\sum_{n\ge0}t^nA_n$ in the two-adic completion. The sums converge entrywise, since the coefficients have nonnegative valuations. Equivalently, calculations modulo $2^k$ require at most the terms of index $n<\lceil k/m\rceil$. The denominator is one modulo two. By §5, $A_n-d_nC$ belongs to $16R$ entrywise. Consequently

$$
 D(t)(M(t)-C)\equiv t(A_1-d_1C)\pmod {2^{m+5}}
$$

because $2m+4\ge m+5$. On the integral vector $v=\chi_{111}+\chi_{222}$ the operator in parentheses on the right has eigenvalue $3z^{13}-(1+2z^6)z^3$, $z=1/7$. This is $16$ modulo $32$, using $1+2z^6\equiv3$ and $z^{10}-1\equiv16$ at that modulus. Since $v$ has at least one unit entry, the minimum entry valuation of $M(t)-C$ is exactly $m+4$. The normalized sum here uses the unnormalized coefficients in both series. Summing the separately normalized operators would be a different experiment. When $t$ is a unit the scalar terms $t^nd_n$ fail to tend to zero. At $t=0$ there is exact equality.

### Fresh enumeration and a truncation control

I fixed the external neighbors, then matched the remaining color-zero lines by identical indices. Each colored type appears $(n-1)!$ times from the free simultaneous permutation of the internal pairs. I contracted permissible vertex rows directly, checking the conjugate rows independently and discarding disconnected pairings. This avoids using the occupation expansion as an oracle. The three mode representatives suffice because permuting the three unmarked colors and reversing all signs preserve the full ensemble and its melonic restriction.

| Order | Connected types | Assignments at zero | Valuation on 012 after normalization and subtraction of C | Valuation on 111 |
| --- | ---: | ---: | ---: | ---: |
| 1 | 1 | 3 | 5 | 4 |
| 2 | 7 | 45 | 9 | 7 |
| 2, melonic subset | 4 | 36 | 4 | 3 |
| 3 | 97 | 1035 | 5 | 4 |

The melonic subset is an informative control for §6. The three eigenvalues of its unnormalized sum, in order $000,012,111$, are

$$
\begin{aligned}
\mu_{000}&=4+10z^6+10z^{12}+6z^{14}+6z^{16},\\
\mu_{012}&=z^8+5z^{14}+7z^{16}+9z^{18}+6z^{20}+8z^{22},\\
\mu_{111}&=6z^{19}+6z^{21}+24z^{23}.
\end{aligned}
$$

The first has valuation two. Subtracting its multiple of the bare spectrum leaves valuations six and five on the two nonconstant sectors. After cancellation the normalized melonic matrix has odd-denominator entries and agrees with $C$ through exactly three bits. Indeed the paired inverse transform has denominator 27, and the unit entry of $v$ detects the failure. The full order-two matrix passes seven. This is a finite example of why a shared zero-mode divisor requires a separate check. The accompanying script also checks 108 truncations at 36 even rational couplings.

## Paper VI

The first two retained labels supply matrix units for any fixed path length because all subsequent transitions have column sum one. This explains the necessity in §2. Restricting to endpoint functions of a long path without observing the first interval gives a different necessity argument. The proof of §3 uses a unit entry of $v$, whose contrast multiplier has an odd cubic cofactor. The displayed formula follows for every $m>1$. Include $m=1$ separately when invoking it in §4.

Revise the final sentence of §1. Both displayed sequences converge in ordinary real norm to the constant projector. Their agreement in increasing arithmetic precision fails to imply convergence **to the original covariance**. For the nested sequence the ratios between successive path lengths are themselves the previous path lengths. This supplies a concrete nested comparison.

In §4 define the fields as centered, give the expansion as the coefficient of the formal quotient, and specify integer $k\ge1$. For an independently readable theorem take $B_0=C$, $B_j\equiv C\pmod{16}$ for all $j$, and $B_1v=3z^{13}v/(1+2z^6)$. For $j>1$ the argument requires no symmetry beyond these hypotheses. The two lists witnessing the fifth-digit obstruction have all entries bare or precisely one first-order entry. An individual product can do better. Supply an explicit link to the eigenvalue table in V §6 or reproduce its entries for the $B_2$ test. At output 001 the character sums for the three classes are $1,0,-1$. For input 000, multiply those sums by the three spectral differences, add and divide by 27 to obtain the printed residues.

The conditional example in §4 uses an event of valuation one in both experiments. The selected probabilities are $3$ and $11$ modulo sixteen. Their difference has valuation three. Other conditional entries leave the integral lattice. The result concerns particular externally chosen observations and bivalent substitutions. It supports a comparison of finite dynamical descriptions. A continuum geometry or invariance under more general changes of cells would require a separate construction.

## Formal evidence

The actual statements in the previous export use a supplied power-of-three count and parity hypotheses for `strand_sum`, a supplied recurrence for `count_parity`, and supplied reductions for `connected_rank`. The bare matrix criterion is supplied by `bare`. The normalized substitution theorem uses `fixed_orders`, `fifth_digit` and `distinguish_orders` together with the written identification of the integral mode. The formal checks do not construct the graph expansion, the full perturbative sum or an interpretation in quantum gravity.
