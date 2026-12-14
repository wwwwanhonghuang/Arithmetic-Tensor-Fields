# Mathematical review of Paper V and Paper VI

I reviewed the main text and clock methods of V and all three text files of VI. The all-order congruence, the uniform four-digit ceiling and the stated low-order selection effects survived these challenges. Two questions left open in the prose have exact answers within the specified finite models.

## V · Field generation and selection, §§2–6

- **Projected vertex.** The two labels in a matched Fourier block must use the same oriented momentum. The local outward momenta have opposite signs. I clarified that convention and the nonzero-factor step in the three-term dependence argument. The twist acts on a list of products. It need not be linear on their span. The single-copy result remains an interval.
- **Connected expansion.** The external orientation makes the open paths odd in propagators and even in sign changes. The affine fiber count and the labeled orbit count serve separate purposes. I supplied the missing sharpness argument for the unnormalized local-spectrum comparison. Its first-order scalar difference is proportional to the tenth power minus one. Dividing by the square minus one leaves a five-term odd sum. The normalized comparison uses a different polynomial.
- **Selection.** I made explicit the four ordered branches and recovery of the first pair for the recursive melonic count. Merely containing an elementary melon is a different all-order restriction. The six excluded order-three types test a singular color-zero link. Surviving that test does not certify regularity at the other corners.

## V · Stability, reconstruction and quantum channels, §§7–8

- **Sharp radial threshold.** The earlier monomial estimate gave a sufficient coefficient 27 times too large for determining the minimum. Two pair contractions and Cauchy–Schwarz give the product of the four field norms. At fixed total radius the aligned constant modes saturate the resulting bound. Thus the tilt with an added negative radial quartic has finite Gaussian mass exactly for $\alpha\ge |u|/8$. Equality follows by domination. Below it a positive angular patch forces divergence. This written deduction agrees with the norm inequality in the mathematical appendix and changes the interaction.
- **Transfer tests.** The geometric identity on three scalar readings tests a single invariant line. A self-adjoint transfer on a larger space need not obey it. The homogeneous Markov obstruction instead follows from the trace on the two-dimensional sector and column rate signs, without a reversibility assumption on a hypothetical generator. Neither argument excludes a hidden-state process.
- **Weyl profiles.** I identified the divisibility branch required before using the reconstructed offset and made the character sign in the measured inversion explicit. Multiplying the example's successive good factors leaves the accumulated factor equal to 3 modulo 4. Even at infinite ceiling its direct precision stays fixed. The ten-setting bound is restricted to the prescribed joint eigenbases. Fresh noise, symmetry and arithmetic input assumptions remain essential.

## V · Subdivision, geometry and clocks, §§9–11 and methods

- **Exact rational splitting.** The two-dimensional determinant argument forces $m\mid6$. I added the converse for unrestricted linear maps by shifting blocks of within-set contrasts and cycling or scaling between-set contrasts. The basis changes require only division by three. These maps preserve mass. The explicit examples at 2, 3 and 6 have negative entries, so they do not supply stochastic roots. The final revision supersedes those witnesses with a strictly positive sixth root using a different cycle basis. See the theorem on rational stochastic roots in V, the integer certificate in [Sixth.lean](../Review7F/Sixth.lean) and [the raw-label verification](../checks/sixth.py). The one-slot obstruction stays in force.
- **Incidence and conditioning.** I checked the vanishing of a leading indicator on fibers where its coordinate varies, the odd zero-mode divisor and the separate cross product needed after summing graphs. A zero-probability conditioning event is now excluded explicitly. The continuum estimate requires linearity to extend the unit-ball bound by scaling, and positivity of the supplied functionals to conclude positivity of the limit. I specified those assumptions and kept the cycle estimate as a sufficient regime.
- **Duration inversion.** The preparation must be independent of duration. The path law conditional on lengths uses fresh transitions, and the two-arm variance bound uses independent trials across both arms. An exact category probability and a single counter observation contain different information. I specified these points and distinguished the inverse row norm from a condition number.

## VI · §§2–5 and both appendices

The initial measure differs from V by an odd unit. I expanded the graph input with the vertex extension, odd fiber, orientation and transform steps. The fifth-digit obstruction uses two lists, one bare and one with a single insertion. It gives no ceiling for a specified list. The appendix now separates the raw scalar detector from the matrix of a normalized order. The conditioning loss concerns finite reductions of masses. Identical rational masses and a common nonzero divisor give identical conditional probabilities. I separated the written graph-to-mode deduction from the Lean statements under their common-matrix hypothesis.

## Independent challenges

Run `python3 -B rounds/07F/checks/V_VI.py` from the repository root. It uses the standard library, reads no project data and passed locally.

- Independent positive and negative four-row tables and compatible color permutations reproduce the order-one through order-three spectra and the tested selections. A second search extends partial negative tables, checks 49,152 placement comparisons at factors 4, 7 and 17 and tests the order-six exceptional line at 12 depths.
- Integer path counts check 129 bare powers, endpoint and first-interval tests, and hidden-duration contrasts. Four independent ternary increments check three reference phases at 17 lengths. Rational elimination checks the inverse rows through 13 durations.
- Direct convolution checks 300 Weyl returns across 30 laws with nine common basis records. Exact binomial sums check both error probabilities. Direct face averages check 1,024 changes with 544 visible, 477 masked and three exactly unchanged cases. All nine input columns pass for each of the four signed root constructions.

These are finite tests. The analytic thresholds and all-order proofs remain written arguments. No Lean coverage, experimental evidence or continuum interpretation was added.
