# Finite Group Fields, Refinement and the Scope of a Spacetime Claim

**Papers V and VI · B12–B16 and B24.** A change to a line can be measured in three places. One can examine its own kernel, insert it in a fixed graph and observe the outer boundary, or alter one line in each of several graphs and normalize the sum. The distinction determines both the mathematical claim and the potential experiment. Here the coefficient ring is $R=\mathbb Z_{(2)}$, so a rational reading with odd denominator has a well-defined residue modulo each $2^k$. Precision means the number of agreeing low binary digits in these residues.

## The origin of the field and the observables

[Reisenberger and Rovelli](https://arxiv.org/pdf/gr-qc/0002095#page=11), theorem and equations (6)–(7), express a formal field expectation as a sum over two-complexes with a specified boundary and symmetry weights. This is a direct precedent for generating histories by perturbation theory. In [Baratin and collaborators](https://arxiv.org/pdf/1307.5026#page=2), equations (1)–(5) and (8)–(9), the colors, diagonal invariance and shared pair arguments already give the simplicial pattern. Convolution accumulates heat-kernel time around each face. Their group is compact, connected and Lie. Paper V uses a finite group, a marked pair and a particular covariance. The graph generation mechanism belongs in the attribution paragraph before any new arithmetic claim.

A clean way to display the relationship is to put $U=J/3$, where $J$ has all entries one, and to use the positive semidefinite generator $I-U$ on one ternary slot. Its two spectral projections give

$$
 \exp[-t(I-U)]=U+e^{-t}(I-U),\qquad K=\exp[-(\log 7)(I-U)].
$$

The field covariance is $C=P K^{\otimes3}$, where $P$ averages simultaneous translations. Thus the ternary slot has an ordinary continuous Markov semigroup. The chosen time gives rational coefficients in $R$. Counting contractions in Paper V and normalized edge averages in the face model differ by explicit powers of three. Such factors are units here, yet they affect exact amplitudes and the relative weights of graphs. The manuscript should retain them through the entire normalization calculation.

[Ben Geloun, Krajewski, Magnen and Rivasseau](https://arxiv.org/pdf/1002.3592#page=6), Theorem 2.1 and the discussion of external momenta on PDF page 8, use the face count minus an incidence rank in a cutoff exponent of linearized group field theory. Here the rank is computed over $\mathbb F_3$. A consistent affine system with $f$ unknowns and rank $r$ has $3^{f-r}$ solutions. Existence of a lift at every allowed external momentum still needs the colored construction. Importing a real rank can even change the integer answer when reduction loses rank.

## Refinement and observability

The finite Abelian transform from face weights to constrained representation labels is standard. [Bahr, Dittrich and Ryan](https://arxiv.org/pdf/1103.6264#page=8), equations (3.1)–(3.5), give the lattice gauge calculation. Two other comparisons help distinguish the claims. [Lévy](https://arxiv.org/pdf/math/0101239#page=24), Theorem 1.6.1 and Proposition 1.6.5, treats subdivision of Yang–Mills measures and conditional expectations on surfaces with prescribed data. [Bahr and collaborators](https://arxiv.org/pdf/1010.4787#page=6), sections II.B.3–4, give rules for splitting faces and edges of operator spin foams. In equation (2.26) the two internal operators must compose to the original one.

Splitting a total face exponent additively gives a consistency control. Giving every new tile the same original exponent changes the total heat time. For a path of $m$ pieces, choosing $t/m$ per piece restores the original real kernel exactly. At $t=\log 7$ this replaces the selected rational eigenvalue by $7^{-1/m}$, outside the specified rational ring for $m>1$. A fair experiment compares both prescriptions, reporting which coefficient systems admit them. A discrepancy after increasing the total time is a response to a changed weight.

For B12 the strongest local result concerns visibility. At the first candidate digit each changed factor contributes a ternary support indicator. A direction varying on a hidden shift contributes zero after summing the fiber modulo two. The surviving projective supports are independent. The complementary incidence inverse appears in [Brown Kramer and Sabalka](https://arxiv.org/pdf/0903.4237#page=5), Proposition 2.1. At $q=3$ its denominator is odd. The proof in the Fibers module uses three translates to eliminate supports directly. The arithmetic application requires odd original factors, a common clearing of denominators and separation of the surviving kernels. For B13 the pre-collar weights exhibit an unbounded difference between raw and normalized precision as sheets are added. Interpreting this as an observable boundary result still uses invertibility of the collar.

B14–B16 show the importance of where a replacement takes place. The stated interior lists at order two give five raw and eight normalized bits at tripling. A selected color-zero line at order six gives two normalized bits at doubling, below the five-bit prediction for a full projected plane. The two comparisons involve different graphs and moves. The checked polynomial facts acquire their field interpretation through the separate strand reduction.

## A finite sum with a common replacement rule

**Conditional proposition for B24.** Consider a finite collection of the marked diagrams of Paper V. In each choose one line, insert the same factor $m>1$ and keep the same graph weight $w_i\in R$ before and after the move. Compare the two sums after dividing each by its own zero mode. Use a common boundary $P_3=\{k\in\mathbb F_3^3:\sum k_j=0\}$ and the fixed-diagram Fourier reduction of B15. The argument assumes its lift and uniform coset claims. It concerns a single simultaneous assignment of moves.

Put $z=1/7$, $T=z^2$, $Y=z^{m-1}$ and $h=\nu_2(Y-1)$. After removing the common external unit $z^{s(k)}$ with $s$ the Hamming weight, write the summed mode as

$$
 S_k(T,Y)=\sum_i w_i F_{i,k}(T,Y),\qquad
 F_{i,k}(T,Y)=\sum_{x\in L_{i,k}}T^{(\ell_i(x)-s(k))/2}Y^{r_i(x)}.
$$

Here $L_{i,k}$ is the assignment fiber, $\ell_i$ counts all active slots and $r_i$ counts active slots on the selected line. The old value uses $Y=1$. Write $H_i$ for the projected zero-boundary row space on that line. The row runs over a coset of $H_i$ with multiplicity $N_i=|L_{i,0}|/|H_i|$. Assume $D=\sum_i w_i |L_{i,0}|$ is odd. Both zero modes are then odd because $T,Y$ are odd units. Define $\delta_{i,k}$ as the sum of $Y^{s(a)}$ over the coset at $k$ minus its sum over $H_i$. It vanishes on the zero coset. The other possibilities are as follows.

| Row space | Difference for a nonzero coset |
| --- | --- |
| Zero subspace, singleton row $a$ | $Y^{s(a)}-1$ |
| A coordinate-zero line | $Y^3-1$ |
| The constant line | $-(Y-1)^2(2Y+1)$ |
| Full plane | No nonzero coset |

The cross product that tests agreement satisfies

$$
 \begin{aligned}
 E_k(T,Y)&=S_k(T,Y)S_0(T,1)-S_k(T,1)S_0(T,Y),\\
 E_k(T,Y)&\equiv D\sum_i w_i N_i\delta_{i,k}(Y)\pmod{2^{h+4}}.
 \end{aligned}
$$

**Proof.** On a coordinate-zero line the zero-coset polynomial is $1+2Y^2$ and the other polynomial is $2Y^2+Y^3$. For the constant line they are $1+2Y^3$ and $3Y^2$. These counts give the table. Every $S_k(1,1)$ equals $D$. Setting $T=1$ therefore gives the right side exactly. The polynomial $E_k(T,Y)-E_k(1,Y)$ vanishes identically at $T=1$ and at $Y=1$, so it is divisible by $(T-1)(Y-1)$. As $\nu_2(T-1)=4$, the congruence follows. The removed external factors and the two denominators are units. Fourier inversion over the odd-order label group preserves the minimum precision across modes. This proves the claimed test.

The right side gives the exact depth whenever its minimum valuation is below $h+4$. Otherwise it gives a lower bound. With full planes alone the bound is $h+4$. With full planes and constant lines the bound is $\min(2h,h+4)$. At $h<4$ equality with $2h$ holds precisely when at some $k$ the sum of $w_iN_i$ over constant lines translated off zero is odd. These statements allow cancellation. Even total mass requires a separate analysis of the denominators.

## A reproducible experiment at order two

The seven marked types correspond to the seven nonempty subsets of the three colors that exchange partners. Set all weights to one. At the positive vertex away from the mark choose one of four colors in each type. There are $4^7=16{,}384$ placements. The resulting count is over declared choices of lines, with no probability interpretation. The zero-mode count at $(T,Y)=(1,1)$ is $D=45$.

| Subdivision factor | Depth $h$ | Depth $h+1$ | Depth $h+2$ |
| --- | ---: | ---: | ---: |
| Even | 14,336 | 1,616 | 432 |
| Odd, greater than one | 14,336 | 1,568 | 480 |

**Computer-assisted deduction.** Divide the congruence by $D(Y-1)$ and reduce modulo eight. The remaining polynomial on the right depends only on $Y\equiv-1$ for even $m$ and $Y\equiv1$ for odd $m$. For each parity the finite enumeration finds a nonzero component modulo eight at every placement. Hence the first three possible depths exhaust the experiment. This parity argument extends the counts beyond the tested factors.

There is a short check on the first count. Put $e_j(k)=\mathbf1_{k_j\ne0}$ for the three boundary slots. In a graph exchanging only color $j$, selecting color zero or $j$ contributes $e_j$ at the leading digit. The other two choices contribute zero. In each of the remaining graphs, selecting a nonzero color contributes its corresponding $e_j$ and selecting zero contributes $e_1+e_2+e_3$ modulo two. These finite row identities are checked at every momentum by the script. The three indicators are independent, as evaluation on the permutations of $(0,1,2)$ and then on $(1,1,1)$ shows. Fix the four choices in the last four graphs. The three single-exchange graphs now give all eight possible leading sums equally often. Exactly one eighth of the placements cancel, leaving $16{,}384-2{,}048=14{,}336$ visible at depth $h$.

The companion script enumerates the strand assignments, evaluates the cross products directly modulo $2^{32}$ at factors 2, 3 and 5, and checks a second count using four projective representatives. It also checks 312 signed weight choices per factor using four row classes, with an order-six parametrization for the constant line. An even-mass control must be excluded. In total the script checks 50,088 mixtures at nine modes each. A discrepancy at any mode falsifies the proposed congruence for those inputs. A placement with depth at least $h+3$ would falsify the table. The calculation leaves open arbitrary compatible moves, changing graph weights and normalization after an infinite sum.

## The physical claims that remain

**The literal positive tilt diverges.** In Paper V take conjugate couplings $u,\bar u$ with $u\ne0$. On the support of the free Gaussian, choose four constant fields and rotate one phase so that $\operatorname{Re}(uV)>0$. The tetrahedral sum then has $3^6$ identical nonzero terms. After rescaling to a unit vector, continuity gives a positive-measure angular patch with $\operatorname{Re}(uV)\ge c>0$. At radius $r$ the quartic grows as $r^4$ while the negative Gaussian exponent is bounded below by $-Cr^2$. The radial integral on this cone diverges. Thus the proposed exponential density cannot be normalized at those couplings. This direct argument is independent of the zero radius of the real perturbation series. Formal coefficients and the two-adic quotient remain meaningful in their respective settings.

[Freidel and Louapre](https://arxiv.org/pdf/hep-th/0211026#page=15), sections IV–V, modify the interaction to obtain positivity and a summability result. [Magnen and collaborators](https://arxiv.org/pdf/0906.5477#page=16), section II.B and Theorem V.1, control the modified free energy per degree of freedom in a cutoff-dependent domain. Adding a stabilizing interaction here would require a fresh graph expansion and an arithmetic audit.

[Dittrich](https://arxiv.org/pdf/1205.6127#page=12), equations (6.1)–(6.4), distinguishes coherent embeddings from consistency of a family of functions. [Bahr](https://arxiv.org/pdf/1407.7746#page=4), equation (2.8) and the subsequent discussion of diffeomorphisms, imposes push-forward consistency for measures and examines the further symmetry requirements. The present tests cover selected paths and incidences. A chosen subdivision count has no calibration as physical time. [Marchetti and Wilson-Ewing](https://arxiv.org/pdf/2412.14622#page=13), sections 3.2–3.3 and 4.2, give a concrete comparison involving quantum reference fields and measurement resolution. A future experiment should specify the reference degree of freedom, condition on its reading and compare the resulting boundary laws at fixed resolution, recording the valuation of the conditioning mass.

**Manuscript recommendation.** Describe a finite colored group field model generating weighted histories with arithmetic tests of observable retention. Reserve claims of emergent spacetime for a construction of geometric observables, a controlled limiting regime and independent physical evidence. This targeted review followed the primary sources for group field combinatorics, gauge duality, subdivision, projective incidence and constructive stability. It establishes no priority for the particular residue criterion or the finite mixture calculation.
