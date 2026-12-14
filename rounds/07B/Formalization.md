# Formalization priorities after Round 7B

The claim numbers below refer to [Results.csv](Results.csv). This is the queue for Round 7C. A proof of an auxiliary identity should be recorded at its actual scope. In particular, an enumeration does not certify that its inputs exhaust all mathematical cases until the reduction has also been established.

## 1. Replacement, precision and closure

**B01–B03.** Model a preparation, a unary endomorphism, a bilinear map and a readout over the residue ring. The comparison must commute on all inputs. Separate the construction of the two extremal pairs from the impossibility of a third pair. Useful intermediate statements are the primitive-preparation lemma, the recurrence constraints on the constant and lower characteristic coefficients and the stable row-space argument modulo the square of the prime. Test the weakened specification without the binary operation. Its nonsurjective scalar comparison is a required positive control.

**B04–B06.** The [existing proof](Closure.lean) establishes the following degree step. For a list of positive exponents i with Ni below d, assume each i times the chosen coefficient is divisible by the prime power. If one plus the sum of these coefficients vanishes modulo the prime, some exponent must reach the prime power. The prime-test premise says that every nonmultiple of p is coprime to p. The proof uses the representatives of W, not the original determinant coefficients.

To obtain the full joint bound, formalize the adjugate recurrence and trace identity with no division by arbitrary integers. Derive the polynomial equation for h by projecting onto multiples of N. Derive the derivative premise for W and the evaluation-at-one premise for h, and show that their coefficients agree modulo p. Supply the index list of positive i with Ni below d. The alternate loop-only lower bound requires a separate root multiplicity argument. For the upper bounds construct the positive transition and companion realization separately. The 25-state test must distinguish a trace-only linear fit from a stochastic or joint fit.

## 2. Discrete field and arithmetic rank

**B07–B11.** First state the grouped four-site tensor and the action of simultaneous shifts. The [ternary flow check](../07A/Controls.lean) does not define tensor rank. Prove the counting and trace descent at three and four active sites. Isolate any imported splitting inequality in the analytic lower bound. The computer-assisted step needs more than a histogram. It requires proofs that independent choices of projective frames suffice, that projective coefficient vectors enumerate each line once, that the twist is well-defined on products up to scale, and that elimination certifies each rank. Keep 37 and 39 separate until all such steps are covered.

**B12–B16.** Use an abstract linear boundary map first. Classify projective face coordinates and prove the parity test by counting a nontrivial linear form on a fiber. For Wick graphs separate existence of a lift of each momentum, the coset counts, and the valuation of the two normalization polynomials. The sixth-order constant-line diagram must fail the full-plane conclusion at doubling. Do not extend an individual graph statement to a signed or normalized sum without analyzing cancellation.

## 3. Quantum and language statements

**B17–B20.** Prioritize the arithmetic part of the profile theorem. Treat the mode values as input in the quadratic algebra with residual field of order four. State order, nonunit ceiling and offset separately. Verify the ten-plane partition and the two missing conjugate pairs used by the obstruction. The density statement requires real approximation under a congruence restriction and a separate operational norm argument. An injective exact readout does not guarantee uniform recovery from a bounded sample.

**B21–B23.** Begin with the pulse under a strict tolerance. Prove the cyclic block is invertible using the row-sum bound. Establish the filtered recurrence for the lower bound and the bounded-drift construction for the upper bound. Keep the rational state space, the integral module of completed observations and its quotient distinct. For the tree extension verify the polynomial quotient construction by induction on leaf count. Test one extra query sensitive to tree shape to document the hypothesis on the interpreter.

## 4. Review and handover

For each selected obligation record the theorem statement, actual hypotheses, module, proof status, negative control and any external theorem. Run the clean Lean build, inspect dependencies and replay supported exports with both checkers. Preserve the Round 7A and 7B modules as separate controls unless their names are deliberately added to a new manifest. Report any remaining unproved bridge in the manuscript-facing register.
