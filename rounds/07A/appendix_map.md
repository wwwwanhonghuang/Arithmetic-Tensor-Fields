# Technical appendices for the six focused papers

This specification assigns each proof, calculation and failure case to one paper. It describes the expanded editions. The baseline is the revised text in `rounds/06/tex`, indexed by `rounds/06/Evidence.csv` and `rounds/07/Review.csv`. All numbered directories below are relative to `rounds/`. Each appendix should supply its own assumptions, input data, derivation and expected result. Give the reader a hand calculation before the larger executable check.

Keep three kinds of evidence distinct. Match formal claims against the exact declarations in `05/Statements.txt` and `07/Statements.txt`. Explain the remaining analytic steps in print. Use the experiments to expose fragile assumptions. From the repository root, `python3 rounds/07/check_review.py` repeats the review checks and `sh verify.sh --external` runs the extended proof audit with the pinned environment. The common check of 432 cells over 16 lengths belongs in the shared reproducibility notes.

## II · Shared randomness and measurement

**A. Calibrating one arm.** Derive $K(t)=P+t(I-P)$ with $P$ the uniform reset and prove the multiplication law. Enumerate the nine products of two uniform trits. Rejecting $(0,1),(0,2)$ gives shift counts $(3,2,2)$, keeping everything gives $(5,2,2)$. Show why known inputs allow calibration while a single detector with a hidden uniform input reports the same marginal at every length.

**B. Testing two known laws (II-B).** Partition the 27 outputs into distinct, exactly two equal and all equal. At one step compare masses $(72,228,43)/343$ against $(2,6,1)/9$. Derive the likelihood second moment, then sum the larger multinomial likelihood at each histogram under equal priors. Reproduce the crossing of $2/3$ between 305 and 306 triples in `07/r7channel.py`. Compare the 2,401-trial pair test in `05/check_channels.py`.

**C. The damaged table (II-A).** For $N=3^n$, $M=2^k$, $7^L\equiv1\bmod M$ and $0\le h\le N$, prove the lower bound $N-h+\mathbf1_{M\nmid h}$. Scale the flattening by $N$, exhibit an untouched identity minor and border it once to force the mass correction. Treat $h=N$ separately. State the factorization consumed by `ATF.Alphabet.shared_lower` and prove the extension from vanishing real minors for reducible final entries.

**D. Attainment at equality.** Delete $h$ or $h-1$ words and transfer the mass to a survivor. Derive a finite choice of the conditional multiplier $1/(1+Ma)$ that fixes every comparison sign. Prove strict improvement over uniform via the ordered equality patterns. Reconstruct all 729 cells for $n=L=h=2$, obtaining seven labels modulo two and eight modulo four. Explain the separate exact construction at $h=0$.

**E. Changing the resource.** Reproduce the eight-error obstruction for two labels at $n=L=1$, $M=4$ under factorwise integrality. Contrast it with the on-period entropy infimum by varying weights through $q\equiv1\bmod M$. A fresh nonconstant draw driven solely by fair bits must read at least one bit. State this qualification before discussing entropy rates. End with the Walsh basis change and the primitive ranks four and one.

## III · Repeated observations and return

**A. Which state is prepared (F05).** Give dimensions, column conventions and a timing diagram for $LE=I$, $LT^{nj}E=K^j$ and $T^nE=EK$. Derive the telescoping bound $j\lVert T^nE-EK\rVert_1$ without intermediate resets. Exhibit the four-cycle failure of iteration and the odd-block examples attaining the bound. Reproduce the 304 equality checks and signed control from `05/check_foundations.py`.

**B. Dimension of a return (D1–D2).** Prove the centered rational degree obstruction from $X^n-7$, then derive the primitive-vector obstruction modulo four. Pair each lower bound with a positive stochastic construction. At twelve subdivisions compare thirteen states for exact return, five for positive tolerance at two or more bits, and three for parity alone. Record where the approximating rationals depend on precision.

**C. Reading only a finite horizon (D3).** Divide a minimal vector relation by $X-1/7$ on the two-dimensional contrast space to recover the bound $\min(\max(3,n+1),2H+3)$. Explain the binary basis test on $1,X^n,\ldots,X^{Hn}$ modulo a monic polynomial of degree $H+1$. Distinguish the independence statement in `ATF.Review.Time.independent` from the written stochastic interpolation.

**D. Seven states at twelve steps.** Carry $X^3+X+1$ from binary remainders to the rational matrices. Compare every numerator and denominator produced by `07/r7_time.py` with `07/Review7/Twelve.lean`. Test time zero, steps 12 and 24, the first subsequent failure at 36 and the encoded mismatch at 12. Place the eight-step minima five, seven and nine alongside them.

**E. Exceptional subdivision counts (D4).** Derive universal idempotence modulo four at 156,240, then apply it to the two requested readouts. Supply pseudocode for the 5,460 monic moduli and five companion witnesses of `05/check_dynamics.py`. Separate minimality of the universal exponent from the unresolved earliest stochastic obstruction.

## IV · Compatible resolutions and effective tables

**A. A commuting finite diagram (D5).** Write both forward intertwining identities with dimensions. Multiply the normalized geometric split weights by collecting final offsets and prove the decoder composition by integer division. Trace the paths through four and ten from resolution two to twenty on individual columns. Show where the largest chosen resolution enters the simultaneous positivity argument.

**B. Extending a fixed chain (D5a).** Preserve the old transition while adding a ratio $r$. Derive the window $a<c^r<1-\delta$ and compute the wrap and reset margins before perturbing the split ratio to even-over-odd $u>c$. Tabulate the smallest positive margin at each link of $2,6,12,60$ using `05/check_dynamics.py`. Include the vanishing interior margin at $u=c$.

**C. Incompatible branches.** Compare a fixed two-way split with the two orders of subdivision by two and odd $s$. Derive $b/a=q_s^s$ for the ratio of its two masses. Use prime valuations over unbounded odd $s$ to force equal masses and explain the forbidden denominator. Reproduce 50 finite ratio tests in `07/check_review.py`. Specify consecutive offsets and parent independence throughout.

**D. Completing the grid (D6).** Prove isometry from the contractive left inverse, extend mass and positivity, and derive the common-level continuity estimate for one fixed preparation. Then vary the preparation to obtain operator norm distance two at nonintegral times and $2(1-7^{-l})$ at integers $l\ge0$. Explain why this real completion supplies no automatic reduction map.

**E. Pricing a single table (IV-A).** For $Q=7^L$ derive the least allowed $q\equiv Q\bmod 3\cdot2^k$ above or equal to $(1/Q+3\eta/2)^{-1}$ under $\eta\le2/(3Q)$. Verify the cleared floor in `ATF.Audit.real_feasible`. At $Q=49$ the cap gives $25,25,25,49$ across four precisions. Outside it, $Q=7$, parity and $\eta=8/35$ admit $K(-1/5)$.

## VI · Subdivision of field observables

**A. Observable class (VI-A).** Define the unnormalized path sum, prove $F_d(1)=27$ and compose the pullbacks retaining every $m$th vertex. Sum unobserved labels explicitly. A probe fixing the first two retained labels recovers an entry of $C^m$. The constant probe gives identical readings at every subdivision. Include both so the reader sees why the observable class matters.

**B. Exact precision.** Split the translation average into sectors with zero, two and three nonconstant factors. Use $3\mathbf1_{\sum x_i=0}-1$ to witness sharpness of $\nu_2(7^{m-1}-1)$ for $m>1$. Treat $m=1$ as equality. Compare two triplings with a direct ninefold test. Reproduce the convolution checks of `05/check_diagrams.py` alongside `ATF.Wire.bare`.

**C. Two limiting experiments.** Compare $m_j=1+2^j$ with a nested sequence starting at three and squaring. Give the first three precisions and the real decay in each surviving nonconstant sector. Prove convergence to $C$ in binary precision and to the constant projector in real norm. Identify which coefficients would change if the elementary attenuation were retuned at every scale.

**D. Normalized orders (VI-B).** Import only the spectra and normalization hypotheses from V. Use the all-bare list and one first-order insertion to prove the uniform four-digit ceiling subject to the bare period. Reproduce the $000$ to $001$ discrepancies for $C^3,C^2B_1,B_2$ after four, five and seven bits. Compare 3,905 lists against `ATF.Wire.fixed_orders` and the fifth-digit witness.

**E. Conditioning after subdivision.** From $000$ retain $\{000,111,001,002\}$ and request $001$. Derive the conditional probabilities $19/81$ and $2241867/8967697$ at lengths one and three. Account for their residues 3 and 11 modulo sixteen through the valuation of the conditioning mass. Explain why agreement of unconditioned entries cannot justify a normalized prediction at the same precision.

## VII · Calibrated distance recovery

**A. Arithmetic fibers (VII-A).** Expand the ternary star law and extract the three distance powers and total power with unit coefficients. Prove the order of seven at each binary precision and compute the kernel of the pair-sum map. Separate $(1,1,1)$ from $(2,2,2)$ at two bits using the total. Identify exactly what the certified record reveals.

**B. Sharp separation.** Minimize the gap inside one residue class and realize the minimum by exchanging two arms. Include the closed midpoint case and the range with no collision. Compare `ATF.Recovery.sharp` and `ATF.Audit.pairs_sharp` with the 99 range and precision checks in `05/check_boundaries.py`. Explain why a stronger record still permits this exchange.

**C. Accepting or rejecting a submission.** At $D=10$, six bits, decode $(10,26,16)$, check triangle and perimeter constraints, and reconstruct all 27 cells. Explain the correction to the former fixed-plane perturbation in §5 by alternating over $\{0,1\}^2\times\{0,2\}$. Verify positivity, unchanged pair tables and unchanged $001$. Compare with every one of the 215 admissible ordered triples.

**D. Sampling.** Derive the upper bound from empirical agreement counts and the lower bound from the Pearson divergence of the exchanged laws. Reproduce 98 swaps in `07/check_r7inverse.py`. For the six-bit experiment calculate both rounded sample bounds, then show how the sufficient budget changes when a certified record can fail. Charge independent triples once across all three pairs.

**E. Identifiability limits.** Repeat the reconstruction after removing detector order and after allowing attenuation $1/49$ with halved even lengths. Specify the equivalence classes each change creates. Supply a table of permissible conclusions about lengths, calibration, ordering and topology. Keep the assumed star graph explicit.

## VIII · Boundary relations and rank probes

**A. Realizing a query (VIII-A).** Derive the flat ternary image by counting odd fibers. Retain each input label when adjoining $Az$ and prove the rank formula by disjoint supports. Test repetition and zero-sum codes with $z_1-z_2$, then restrict to coordinate projections. Separate the label field from the field used to compute rank.

**B. Detection.** Follow the full-code transcript in `ATF.Boundary.Test.budget`. Supply the graph and quotient constructions attaining the covering number, including $b=m$. Use the three binary planes through one common point as a hand check. Recompute detection and reconstruction costs when each width $r$ costs $q^r-1$. Both totals then equal $q^m-1$.

**C. Recovery bounds (VIII-B).** Give the affine blocking argument with the zero alternative, the graph-count information bound and a complete elimination trace. Keep ambient representatives when testing coefficients of a restricted dependence. Demonstrate singleton termination without a zero-width query. Reverse the saved equations to prove uniqueness of every lift.

**D. Projective search.** Develop all three first responses, the three surviving directions and the binary exception. Work one full eight-query transcript over the field of four elements. Compare the optimal depth $2q$ with `07/check_r7inverse.py` on 1,052 codes over eight fields. Distinguish worst-case depth of the proposed tree from exhaustive minimax search in the smaller cases.

**E. Observable equivalence.** Add one unconstrained unmarked loop. Calculate the change in raw fiber size, normalized boundary probabilities, parity and first homology. Repeat after marking the loop to identify the additional experimental access required. Specify which inverse questions remain open for larger dimension, intermediate width and noisy measurements.
