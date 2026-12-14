# Boundary Cost and Reconstruction

The five claims survive the audit under the stated observation models. Two controls narrow their interpretation. A local contraction exposes the matching obstruction in I-B. Three pair marginals suffice for the worst-case accuracy threshold in VII-A. An additional argument strengthens the recovery lower bound in VIII-B.

## I-A · Multiplicity at a join

Modulo two, the face factors reduce to 1 on flat data and 0 elsewhere. Restrict the marked map to the flat space. By `Boundary.parity`, each nonempty fiber has odd size. The image itself has odd cardinality, so total normalization preserves the indicator. The input is counting measure on assignments. The argument also permits a fixed odd unit rescaling.

The kernel in `Boundary.join_iff` imposes equality of all supplied interface coordinates. Completeness is a model obligation. For ternary loop labels take left face sums $x-u,z$ and right face sum $y-u-z$. When $u,z$ are shared the reduced boundary has $x=y$. If only $u$ is matched and the right side has its own copy of $z$, every pair extends. The integer-weight check finds three versus nine surviving entries.

## I-B · The scope of the geometric comparison

[Appendix A of Arithmetic Tensor Geometry](https://raw.githubusercontent.com/openai/math/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex) applies to a subgroup of a product of finite abelian groups over any coefficient field, with an ordinary spectral system on the whole Euclidean flat. This includes the ternary code indicator over the binary residue field. Use the [Euclidean spectral system](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/README.md) for multiplicativity, monotonicity, block additivity and shared-label values. These remain external inputs.

For a unit square the projection gaps have weighted sum $2\max(|g_1|,|g_2|)\log_2 N$. The Gaussian factor gives $2\sqrt2\log_2 N$. A three-corner lift has exponent $(2+\sqrt2)/4$. The translation cover need only exist. A local mask at the tested site assigns each row to its first translated copy, avoiding any division by overlap multiplicity. Apply the code formula to the full indicator. A restricted row subset can lose the subgroup property. The deduction requires a decomposition over the residue field at the claimed cost. Integrality of the sum alone gives no such termwise reduction.

**An elementary competing test.** Fix a tested corner at a value on a least-damaged row. Sum over the opposite corner. For the square code, either adjacent value now determines the other bijectively, giving an $N$ by $N$ permutation matrix. Each pure horizontal or vertical matching gives an outer product after this contraction, whatever its wire dimensions. At most $\lfloor e_0/K\rfloor$ corruptions remain. Consequently

$$
 M\ge N-\lfloor e_0/K\rfloor .
$$

For $N=9,K=8,e_0=1$, nine matching terms are necessary. The example separates the joint inequality from the original uncontracted cut tests. A claim that spectral geometry is necessary to exclude these matchings would overreach. The geometric bound also treats more general shared labels.

## VII-A · A sharper reading of the threshold

In P00 (27), each length-$a$ conditional law is $(1+7^{-a}h(x-s))/3$. Multiplying these three factors and averaging gives the factor $1/81$ before the sum over the center. Thus `Recovery.center` yields the scaled table $27P$. As 27 is a unit, `Recovery.separate`, `residue_table` and `Dyadic.residues` apply at all positive precisions. The three distance powers and the total power distinguish the same residue classes as the complete table. Subtraction of the opposing distance from the total recovers an individual arm without halving.

The new [pair-only proofs](Audit5/PairObservations.lean) establish equivalence for uniform identification. The forward implication of `Recovery.sharp` uses a difficult pair of models obtained by swapping arms. Their total lengths agree. The reverse implication uses the three pair readings alone. In particular each pair marginal at $(0,1)$ gives $(1-7^{-d})/9$, so these three residue entries already yield the same uniform accuracy threshold as the full table. The full table distinguishes additional individual cases. For example $(1,1,1)$ and $(2,2,2)$ have identical pair residues modulo four and distinct total powers. Positive integral lengths, calibrated transition, ordered leaves and independently bounded errors are essential to the statement. The midpoint at equality remains ambiguous.

## VIII-A and VIII-B · Detection and recovery

Retaining the original labels makes distinct nonempty rows disjoint. The rank oracle therefore returns $q^{r-\dim(U\cap C^\perp)}$ for an $r$-dimensional query space $U$. On a full code or a single relation line this reduces to the binary tree in `Boundary.Test.budget`. On the full-code branch the query spaces must cover every nonzero relation. [Khare, Theorem 1.2](https://arxiv.org/pdf/0803.2746) with codimension $m-b$ gives the matching cover for $b<m$. For $b=m$ one full query suffices.

For recovery, the graph-count lower bound and scalar optimum hold. In the recursive upper construction, deleting rows until the remaining dependence is minimal takes at most $w$ tests at width $w$. Each coefficient then takes at most $q-1$ queries, since the other rows are independent on the code. The cost $w+(q-1)(w-1)$ fits within $qw$. The extracted relation determines the dropped coordinate uniquely, so later tests may operate on the projection. These directions are written arguments.

**Additional lower bound for review.** For $m\ge2$, the unrestricted recovery budget satisfies

$$
 T\ge (m-1)(q-1)+2 .
$$

Restrict the unknown relation space to zero or one line. Keep every candidate line initially. Answer a miss whenever some remaining line lies outside the query, discarding the lines inside it. Otherwise answer a hit. A hit eliminates zero and keeps every remaining line. Correct recovery ends with one line and requires at least one hit. All missed query spaces together cover every other line. Choose coordinates so the survivor is spanned by $e_1$. Enlarge every missed space to a hyperplane avoiding $e_1$, written $x_1+a\cdot x'=0$. Every $(x_1,x')$ with $x'\ne0$ is covered. Thus the vectors $a$ meet every affine hyperplane in dimension $m-1$. The [affine blocking theorem of Jamison and Brouwer–Schrijver](https://doi.org/10.1016/0097-3165(78)90013-4) forces at least $(m-1)(q-1)+1$ misses. The hit gives the additional query. This argument extends the [marked-line comparison](https://arxiv.org/abs/1309.6731) to an unknown zero relation space as well. At $m=2$ scalar queries attain $q+1$ for either width.

A direct polynomial check gives the same count. Write $d$ for the number of misses. It is positive since at least two candidate lines were available. Over $\mathbb F_q$ form the product of the $d$ linear forms $x_1+a\cdot x'$ from the enlarged spaces. As a function on the field it equals

$$
x_1^d\prod_{j=2}^m (1-x_j^{q-1}).
$$

Reduce each variable using $x_j^q=x_j$. This cannot increase total degree. The reduced polynomial of individual degrees below $q$ is unique by the one-variable root bound applied successively. The displayed product reduces to degree $1+((d-1)\bmod(q-1))+(m-1)(q-1)$, so $d\ge1+(m-1)(q-1)$.

## Independent finite checks

The script `check_boundaries.py` tests the join and all 729 single flips on contracted rows. It iterates the integer transition kernel directly and compares exact gaps for the two readouts at 99 range and precision settings. It also enumerates the subspaces, computes the oracle answers and minimizes worst-case decision depth over all query partitions, including the extension field of order four.

| Field size | Dimension | Number of codes | Optimal (detection, recovery) by increasing width |
| --- | --- | --- | --- |
| 2 | 3 | 16 | (7, 7), (3, 4), (1, 4) |
| 3 | 3 | 28 | (13, 13), (4, 6), (1, 6) |
| 4 | 2 | 7 | (5, 5), (1, 5) |

These finite optima and the additional bound have no Lean certificate here. General optimal recovery at intermediate width remains open in this audit.
