# Observation costs and transfer roots

## Paper II, section II.A3

A specificity check led to a stronger answer to the sampling question. Cross multiplication at height at most $D$ gives a generic $1/D^2$ spacing. A known sampling grid has gap $1/D$. For odd denominators bounded by odd $D\ge3$, distinct unequal denominators have product at most $D(D-2)$. The central fractions $r/(2r+1)$ and $(r-1)/(2r-1)$ attain the smaller spacing at $D=2r+1$. Their residues differ even at the first digit. This is why relaxing the goal from exact recovery to one digit does not improve the worst-case rate over these parameter sets.

The comparison uses the classical reduction to testing and a second-moment bound. The proof deals with the entire string of samples, allowing a randomized terminal decision. It makes no claim of optimal constants. The specified grid allows cancellation of a common factor. Both comparison witnesses already have reduced denominator $D$ in the grid case, so the same lower bound holds if the reduced denominator is given exactly. For even upper bounds one first takes the largest permitted odd denominator. The trivial case $D=1$ is outside the theorem.

- The [Lean file](../Review7F/Calibration.lean) recursively defines finite expectation and proves 18 named statements. They include the squared expectation bound, the conditional lower bound on sample size, the first two count moments and the arithmetic witness identities. Its decisions take rational values. The manuscript uses the same algebra for arbitrary real probabilities of reporting each label. The argument passing from nearest-point selection to the separation premise is written.
- The [finite checks](../checks/calibration.py) sort the fractions directly through cap 129. They test all nearest-grid acceptance intervals through cap nine against binomial probabilities, including endpoints and a fixed rule for ties. A separate equal-prior likelihood calculation tests the largest integer below the lower bound. The two-point comparison is sufficient for a lower bound, and need not be least favorable.

The observation is one binary output. If the laboratory sees a whole joint triple, an event-based lower bound need not apply. The proof for VII instead constructs a comparison experiment on complete transcripts. A hard pair of Bernoulli parameters outside the admissible graph family could not serve that purpose.

## Paper V, section on rational stochastic roots

The direct signed cycles provide a useful negative control. Their negative entries do not imply that all rational roots of that order are signed. In the revised proof the cycle is chosen in a basis adapted to a permutation of the nine labels. A small closing correction makes the sixth power exact. The lower bound on the uncorrected entries survives the correction. All entries are rational with odd denominator and the minimum is $2/189$.

- [Sixth.lean](../Review7F/Sixth.lean) checks the explicit nine-by-nine numerator lists. The common scale is 30,438,639. The module checks shape, positivity, row and column sums and the cleared sixth power by two intermediate products. No native evaluation shortcut is used.
- [sixth.py](../checks/sixth.py) recomputes the formula from the permutation and the two contrast spaces, checks that it is precisely the input to the Lean calculation, then computes the raw 27-by-27 endpoint independently by the three one-step probabilities and a uniform translation. It checks all four permitted exponents.
- The proof that $m$ divides six uses the determinant on the $7^{-3}$ eigenspace. The proof that any nontrivial rational root breaks quotient translation symmetry uses the norm of a ratio of Fourier multipliers. Both arguments are written. The simultaneous raw shift is still averaged out. This distinction prevents an inference that gauge invariance itself has failed.

The endpoint in this calculation is the bare transfer. The separate obstruction to a continuous Markov interpolation in V concerns the first normalized interacting transfer. The example does not construct a family of stochastic roots at unbounded subdivisions or establish a continuum theory.
