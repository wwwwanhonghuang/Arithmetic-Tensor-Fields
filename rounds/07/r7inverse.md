# Review of Papers VII and VIII

The source locations below refer to the Round 6 tree at `521d7bb`. The threshold, covering count, affine obstruction and elimination algorithm survive review under the stated observation models. The two additional results below are written deductions with finite controls. Their general statements have no Lean certificate in this tree. Priority remains open.

## VII · Calibrated trees

**Observation channel.** In lines 32–39 give the estimator just the chosen residues. An auditor may inspect path enumerations, but giving the estimator a list, its denominator or its length can reveal the latent step count. For instance an unreduced record of $7^d$ elementary paths discloses $d$ without a real measurement. The sender should supply fixed-format residues, with no such side information. The deterministic threshold uses a full box of admissible errors. Empirical correlations need not fill that box.

**Classification and threshold.** Lines 50–61 follow by expanding the conditional law at each leaf. The full probability is the central sum of products divided by 81. Multiplication by 27 gives the displayed scaled law. The marginal at $(0,1)$ recovers the pair power since nine is a unit. The fourth observable follows from $(0,0,1)$ since its total-mode coefficient is minus one. The ternary character computation is made before reducing rational entries. The order formula holds at $k=1$ separately and at $k=2,3,4$ with period two. The worked ambiguity in line 64 requires $D\ge4$.

For the swap in lines 88–92, $b+c=2\lfloor x/2\rfloor+y-x\le y$. Thus it stays within the legal family, including the limiting case $x=2$. At $D=2$ the family consists of a single tree. At $D=p_k+2$ the two candidates are distinct, and the midpoint of the two swapped readings is an admissible observation. Even the extra total cannot distinguish them. The argument agrees with `ATF.Recovery.sharp`, `ATF.Audit.pairs_iff` and `ATF.Audit.pairs_sharp`. The translation between channel observations and the formal powers uses odd units.

**Decoder and sampling.** In line 98 replace “fourth power” by “residue of $7^{-s}$.” Reject an unknown residue class, an empty list or nonintegral reconstructed arm lengths. If arbitrary full tables may be submitted, compare all 27 entries against the recovered model. A perturbation of four cells with alternating signs at fixed third coordinate 2 can preserve the three specified marginals and $(0,0,1)$, yet fail the model. The period bound and the separation proof require only the promised model. Chebyshev and the union bound give the displayed constants for iid triples and the stated sufficient sample counts. For uncertain calibration use an unconditional bound plus the error probability for calibration. The error conditional on a selected correct transcript can differ if calibration and samples are coupled.

### A matching order for the sampling budget

Suppose the observation consists of the exact residues and $m$ iid boundary triples. For $D\ge p_k+2$ put $\Delta=7^{-D}(7^{p_k}-1)$. The two swapped trees with $x=D-p_k,y=D$ have identical residue records and laws $P,Q$ satisfying

$$
P(w)-Q(w)=\frac{\Delta}{27}\big(h(w_1-w_2)-h(w_1-w_3)\big).
$$

Under the uniform law the two terms in parentheses are independent, centered and of variance two. Every $Q(w)$ is at least $(1-3/49-1/343)/27=321/(343\cdot27)$ by the scaled boundary formula. Consequently
$$
\sum_w(P(w)-Q(w))^2=4\Delta^2/27,\qquad
\chi^2(P\Vert Q)\le(1372/321)\Delta^2 .
$$

The product likelihood argument of Paper II gives $4\operatorname{TV}(P^m,Q^m)^2\le\exp(1372m\Delta^2/321)-1$. Indeed the second moment of the likelihood ratio is $(1+\chi^2)^m$ and Cauchy–Schwarz bounds its absolute centered first moment. Success at least $9/10$ on both trees implies total variation at least $4/5$ by considering the event of reporting the first tree. Hence the least sample size for uniform error at most one tenth obeys

$$
\frac{321}{1372}\log(89/25)\,\Delta^{-2}
\ \le\ m_*\ \le\
\left\lceil\frac{2430}{16\Delta^2}\right\rceil .
$$

Here the logarithm is natural. The upper bound uses $\varepsilon=\Delta/3$ for general $D$. For $D<p_k+2$ exact residues suffice. The order comparison counts samples for the stated observation model without charging for arithmetic certification. It concerns a different experiment from the adversarial box threshold.

## VIII · Boundary queries

**Rank and covers.** The row supports of the probe matrix are disjoint. The numerical flattening rank counts nonempty fibers, whereas $r-\dim(U\cap C^\perp)$ is a label-space dimension. These remain distinct in characteristic dividing $q$. Arbitrary ternary code realizations require the allowed loop multiplicities. The two examples in lines 37–40 correctly separate original flattenings, linear probes and coordinate-only probes.

On the full-code path the alternative $v^\perp$ gives identical answers whenever $v$ is uncovered. This is the scope of `ATF.Boundary.Test.budget`, under the translation from the two possible responses of the restricted oracle. The recursion in lines 54–58 terminates, has a valid injection when $m=2b$ and lifts subspaces of dimension $(2b-m)+(m-b)=b$ for the final quotient. The proper-subspace case is the finite instance of [Khare, Theorem 1.2](https://arxiv.org/pdf/0803.2746). Width $m$ uses the identity directly.

**Recovery.** Counting graphs and the adversarial misses argument are valid. A hit preserves all current candidate lines. At the end the missed subspaces cover every point except the survivor. Enlarging to hyperplanes avoids the survivor, so the polynomial identity applies. Its reduced right side retains the monomial of the claimed degree even over $\mathbb F_2$. This argument restricts the alternative class to zero and a line. [Héger, Patkós and Takáts](https://arxiv.org/pdf/1309.6731) study a promised marked point. The additional hit handles the zero alternative.

In lines 109–113 distinguish the actual ambient query rows from their restrictions to the code. Delete a row only if a nonempty dependent set remains. Stop at a singleton without requesting width zero. To test $a_i$ use the ambient representative of $v-tu_i$ along with the representatives of the other $u_j$. Independence before restriction follows from the nonzero coefficient of the original last row. Record any nonzero relation, eliminate one live coordinate and stop also if no live coordinates remain. Projection then has a unique lift. At line 142 the weighted cost $q^m-1$ is exact for both detection and full reconstruction. The width-one projective strategy gets both answers at that cost.

### Exact three-coordinate recovery for every prime power

In fact $T_q(3,2)=T_q(3,3)=2q$. The existing affine lower bound gives $2q$ for both. The following protocol uses width at most two. Regard $H=C^\perp$ in the projective plane. The oracle gives $\dim(H\cap U)$ for a projective point or line $U$, where dimensions always count the underlying vector spaces. First query the line at infinity $U$.

1. If the answer is two, $H$ is $U$ or the whole space. One affine point suffices.
2. If the answer is zero, $H$ is zero or a single affine point. Test the $q$ parallel lines of a fixed direction. A hit leaves $q$ points, resolved by at most $q-1$ point queries. All misses identify zero.
3. If the answer is one, $H$ is a point at infinity or an affine line with its point at infinity. Query $q-2$ distinct points at infinity, stopping on a hit. A hit leaves that point or one of the $q$ lines of its direction. Test those lines for equality by looking for answer two. If all tested points miss, three directions remain. Query $q-1$ distinct affine points on a line of one excluded direction. For $q=2$ use one arbitrary affine point. A hit leaves one line of each surviving direction, resolved by two equality tests. If all miss, each direction has exactly one surviving affine line since the tested points exclude $q-1$ distinct parallels of each direction. For $q=2$ the one point likewise excludes one of the two parallels.

In this last branch label the three remaining points at infinity $P_i$ and their surviving lines $L_i$. Query $L_1$. Answer two gives $L_1$. Answer zero leaves $P_2,P_3$, resolved by testing $P_2$. Answer one leaves $P_1,L_2,L_3$. Their intersections with $L_2$ have dimensions zero, two and one respectively. Thus at most $1+(q-2)+(q-1)+2=2q$ queries suffice. The first two branches also meet that bound.

## Executable controls

The accompanying `check_r7inverse.py` computes full laws directly by propagating integer channel counts. It checks identical residues, squared distances and the Pearson bound for 98 swaps. It runs the width-two search on all 1,052 codes in dimension three over fields of orders 2, 3, 4, 5, 7, 8, 11 and 13. The two extension fields use irreducible binary polynomials of degrees two and three. The probe answers are generated from intersections and converted to ranks. Every output equals the input relation space and for every field the largest observed depth is $2q$. The earlier independent minimax computations still supply a different check at orders two and three.
