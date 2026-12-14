# Paper IX · Technical Referee Report

**Disposition.** Revise the computational and interpretive claims. The joint minimum and asymptotic rate survive under the stated resource assumptions. They concern the complete coefficient table of a particular synchronous grammar. I found no counterexample to either theorem. I checked the original draft at commit `521d7bb`. This report gives an AI-assisted mathematical review. External peer review and a priority assessment remain open.

## Necessary revisions

1. **Information loss in §2, line 52.** In the fixed grammar, the count $d$ determines the even and odd totals. For $d=0$ they are $(0,0)$, for $d=1$ they are $(1,0)$, and for $d>1$ they are $(d/2,d/2)$. In the last case toggling a fixed one-position pairs the two classes. Loss arises when the marking convention is unknown. Erase all marks while retaining both rule identities. Every total stays the same at every depth, yet the pair for 101 changes from $(2,2)$ to $(4,0)$. This is a clean identifiability comparison of two complete tables.
2. **Memory in §3, line 68.** The deterministic state of a $D$-state automaton can be named in $\lceil\log_2 D\rceil$ bits, so the separated prefixes require at least $n$ bits of state. An exact forward state of a rational weighted automaton is a vector of $D$ coefficients. Its bit cost also depends on their sizes. The cut argument establishes linear dimension for that model. In §4 call the logarithms idealized index charges. Contraction sums over all alternatives and no transmission or sampling protocol has been specified.
3. **Support in §8, line 264.** Changing weights alone keeps support within the equal-triple diagonal, since each allowed history outputs such a triple. A rule that emits $(0,1,0)$ at one step can introduce an off-diagonal entry. State this rule change explicitly. A contextual weighting can already create repeated minimal weights and invalidate the unique-minimum argument while keeping diagonal support.
4. **Proof scope in the last paragraph.** The original Lean record counts marked subsets at a word, proves support, energy and visibility, and supplies the valuation and integer wire bounds. The formal word is a subset of positions. The interpretation of a chain of prefix productions as that subset and a chosen sub-subset is a written bijection. The original file has no separate total of $3^n$ or polynomial identity. The optional supplementary proofs establish these under the subset encoding. Distinguish that addition from the earlier archived evidence.
5. **Definitions.** In §2 use the free $\mathbb Q$-space on words and extend scalars to $\mathbb Q[z]$. The polynomial ring is not a field. Specify $n,k$ as positive integers for the network problem, as well as integer $k_n\ge1$ in §7. Choose positive integers $q\equiv1\pmod{2^k}$ in §6 and repeat this progression in §8. An arbitrary odd $q$ fails at $k=2$, since $1/3\equiv3\pmod4$. Call the numerical trials five- and six-product constructions. The numerical work does not minimize over all decompositions of the displayed approximants.

## Mathematical checks

**Arithmetic lemma.** Each pivot row is normalized by a least-valuation entry. Re-eliminating earlier pivot rows preserves integrality, since their multipliers are already integral. The hitherto unprocessed rows need no denominator restriction. The free coordinates of the annihilator are exactly one. After contraction each free row can be divided by its own target weight, leaving the identity modulo two. This uses the strict cut $s(u)<k$ and the congruence of the final sum.

**Real lemma.** The projected flattening is $A D R_z$ because the projections are symmetric. The left projection $M$ eliminates $A D(I-R_z)$ and costs at most $r_z$ in trace by $A A^\top\le I$. The resulting diagonal weights have capacity one each. The exchange argument gives the tail even at ties and for signed target weights. Call $\operatorname{tr}(A^\top A)$ the squared Frobenius norm to distinguish it from the operator norm. If $r\ge N$ the lower bound is zero and all words may be kept.

**Endpoint and denominator control.** A stronger version of the perturbation makes the storage qualification testable. Let $r<N$, let $c=Z(o,o,o)$, and write $e=\lVert T-Z\rVert_F^2-E_r$. Perturb the smallest target from one to $1+\delta$ with $\delta=\pm1$. The replacement is zero or two, still among the $N-r$ smallest weights even in a tie. Thus the tail changes by $2\delta+\delta^2$. The squared error against the same output changes by $2\delta(1-c)+\delta^2$. The real lemma gives $e\ge2\delta c$ for both signs, hence

$$
 \lVert T-Z\rVert_F^2\ge E_r+2|c|\ge E_r+2/H
$$

whenever the final entry $c$ has reduced denominator at most $H$. Congruence forces $c$ to be nonzero. In the common-$q$ lift, the final denominator divides $q^3$, giving a gap of at least $2/q^3$. This is a necessary condition, with no assertion of sharpness for a fixed denominator. The original exact minimum remains valid since local coefficient heights are free. At zero tolerance or $B=N$ the full diagonal is feasible and necessary. The lower bound constrains the slice budget. Eleven required slices at $n=4,k=3$ need not mean eleven network alternatives outside a construction with trivial wires.

**Rate.** The typical set captures all but $O(n^{-1/2})$ of the squared mass for the Bernoulli parameter $4/5$. Visibility counts low-popcount words without this probability weighting. Their union realizes the larger rate. For the single-network construction, $d(q-1)^2+1\le (d+1)q^2$ gives $L|S|\ge 2^{2d^2-d}/(d+1)$. A midpoint cannot introduce a spurious triple because digit addition has no carries and each pair in a chosen triangle recovers its unique original triple. Keeping a subset preserves this property. There is no implication that a single network realizes the exact finite minimum. The one-bit example correctly separates these statements.

## Independent finite test

The accompanying Python check calculates the norm from pairwise scalar products of the local vectors, then compares with direct enumeration. All 4,096 residuals vanish modulo the requested modulus in each of 20 tests. The gap above was checked with exact fractions. Real truncation uses descending weights with increasing binary word as tie breaker. Visible entries use increasing binary word, followed by zero products.

| Precision $k$ | Products | $q=5$ | $q=17$ | $q=65$ | $q=257$ | $q=4097$ |
|---|---|---|---|---|---|---|
| 1 | 5 | 242.0956 | 122.5027 | 113.6174 | 113.0390 | 113.000153 |
| 1 | 6 | 229.1932 | 106.7374 | 97.6328 | 97.0399 | 97.000156 |
| 2 | 5 | 1469.0048 | 193.5467 | 117.8363 | 113.2985 | 113.001161 |
| 2 | 6 | 1491.9424 | 179.9071 | 101.9790 | 97.3073 | 97.001195 |

Entries are squared errors with budget 113. The two five-product sequences remain above the boundary. Both six-product trials pass by $q=65$. These finite checks complement the theorem.

## Literature and scope

The [earlier GFT linguistics draft](https://philarchive.org/rec/HUATGF), §§3.3–3.4, motivates the separation between generating a structure and interpreting it. Its symmetric Fock construction in Eq. (22) supports the specific warning about untagged modes. The chain of ordered prefixes is a chosen translation. It does not derive the grammar from a GFT action.

The comparison with [Arithmetic tensor geometry](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex) should mention its planar two-error theorem by name. That result allows a decomposition $Y=Z+G+L$ with a dyadic denominator bound on $Z$, a divisible integer error $G$ and a real-small residual $L$. Here the single residual meets both conditions, odd denominators are uncharged in the final output, and the target has nonconstant multiplicities. The distinct assumptions preclude a blanket claim of strengthening.

The [weighted automata notes](https://arxiv.org/abs/2009.01217), [tensor and automata correspondence](https://arxiv.org/abs/2010.10029), [factor graph grammars](https://arxiv.org/abs/2010.12048) and [Ruzsa–Szemerédi constructions](https://arxiv.org/abs/2003.02754) support the respective background comparisons. A targeted literature check did not resolve priority for the weighted projection lemma or the sharp joint optimum. Present them as results for this explicit model and avoid a priority claim.
