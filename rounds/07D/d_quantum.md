# Quantum Reconstruction Under a Fixed Position Law

**Papers V and VI · B17–B20.** The position law of the ternary propagator fixes how a position label moves. A phase-sensitive probe asks an additional question about what happens to a superposition. The proposed contribution is a conditional classification of arithmetic returns compatible with a particular law, together with an explicit family that remains indistinguishable in a restricted experiment. The apparatus, the independence of successive uses and the availability of exact rational data each enter the conclusion.

## From the field kernel to a channel

The simultaneous translation quotient of three ternary labels is $H=\mathbb F_3^2$. In the physical proposal the coherent state space is $\mathbb C^H$. A Weyl displacement with label $(a,b)\in H\oplus H$ acts by $W_{a,b}|x\rangle=\omega^{b\cdot x}|x+a\rangle$, where $\omega^2+\omega+1=0$. Draw the displacement independently at each step with probabilities $\mu(a,b)$. Its position increment has law $p(a)=\sum_b\mu(a,b)$. For the chosen kernel the nine numerators of $p$ over 343 are one 43, six 38s and two 36s.

The operator basis and channel diagonalization are established tools. [Basile et al., Eqs. (12)–(15), Fig. 1 and Eq. (18)](https://arxiv.org/pdf/2310.10947) give the Fourier relation to positivity and the random-unitary description for multipartite systems. The two-qutrit label group has exponent three. A cyclic nine-level system has a different Weyl group. The manuscript should specify the group before the transform and state the additional assumption of covariance under all its conjugations. A Euclidean field covariance supplies the chosen position probabilities here. Deriving repeated coherent operations from the field would require an independent dynamical argument.

Two controls isolate these assumptions. A Weyl error drawn once and retained through three uses gives the identity up to phase. Independent errors instead yield the convolution cube. Also, an input-dependent quadratic phase and first-coordinate dephasing followed by the same random shifts can produce identical one-use Bell probabilities. The off-diagonal entries in the Bell basis can still differ, as in the [explicit counterexample](../07B/7b_quantum.md). A protocol that uses Bell outcomes alone needs independent grounds for the symmetry assumption.

## Arithmetic returns and identifiable parameters

For odd-denominator weights define $h(m)$ by the greatest power-of-two precision at which the channel after $m$ uses agrees with one use, with $m>1$. The character transforms and their inverses have coefficients in $\mathbb Z_{(2)}[\omega]$. As 81 is odd, the precision equals the minimum valuation of $\lambda_z^m-\lambda_z$ over the Fourier eigenvalues. Reduction modulo two gives $\mathbb F_4$. A unit has residual order one or three. A nonzero nonunit supplies a constant bound on the precision. Once a unit is one modulo four, each squaring increases the finite level of its difference from one by one. [Monge, Proposition 3.1.4](https://poisson.phc.dm.unipi.it/~monge/files/A-constructive-theory-for-extensions-of-p-adic-fields.pdf) records the general local-field calculation. The exceptional first squaring explains the sixth power in the offset used by B17.

The prescribed position modes $7^{-2}$ and $7^{-3}$ constrain the minimum. Let $T$ be the least common multiple of the unit residue orders, $C$ the minimum finite valuation of nonzero nonunits, and $B$ the minimum of $\nu_2(\lambda_z^6-1)-1$ over units. An empty minimum is infinite. The [7B profile formula](../07B/7b_quantum.md) gives $h(m)=0$ when $T$ fails to divide $n=m-1$, and $h(m)=1$ for odd $n$ divisible by $T$. For even $n$ divisible by $T$ it gives $\min(C,B+\nu_2(n))$. The fixed marginal is essential to the odd branch and to $B\le3$.

**A conditional deduction for the manuscript.** The complete function has canonical parameters $T,g,C$, with $g=h(7)$. Indeed $h(2)>0$ exactly when $T=1$, while $C=\sup_{m>1}h(m)$ by taking $m-1$ divisible by three and progressively higher powers of two. Since $g=\min(C,B+1)$, the even branch becomes

$$
 h(m)=\min\{C,g+\nu_2(m-1)-1\}.
$$

This identifies exactly the information lost when the ceiling masks an offset. Suppose the weights have a common odd denominator at most $D$. Let $L=\lfloor\log_2 D\rfloor$, $J=\max(1,L)$. Each numerator coordinate of a mode in the basis $1,\omega$ is a difference of two integer masses, hence has magnitude at most $D$. Every finite ceiling is at most $L$. At depth $1+3\cdot2^J$ the uncapped branch is at least $J+1$. The answer therefore identifies every finite ceiling and exceeds $L$ precisely for the infinite one. Three exact precision queries suffice under this promise. Their depths and their sampling costs should be recorded separately. Without a denominator bound the 7B constructions allow two finite ceilings above all the uncapped values of any preassigned finite depth list.

## Prior work on the number and type of probes

A permitted setting prepares a joint eigenvector for a maximal commuting plane and measures in that same joint basis. The outcomes give coset masses and hence the Fourier modes on the plane. One may repeat the setting at other depths. This yields powers of those same modes. The protocol excludes interleaved coherent controls.

The geometry of a complete set of ten bases in dimension nine is classical. [Gibbons, Hoffman and Wootters, §4, p. 19](https://arxiv.org/pdf/quant-ph/0401155) relate commuting classes and finite-field striations to mutually unbiased bases. [Ur Rehman and Shin, Lemma 1 and Eqs. (6)–(7)](https://arxiv.org/pdf/2102.00740) already use preparation and measurement in Weyl eigenbases and give the $d+1$ dimension count for their cyclic formulation. [Chen et al., Algorithm 1, Theorem 1 and Corollary 2](https://arxiv.org/pdf/2108.08488) develop the stabilizer-cover approach for estimating qubit Pauli eigenvalues. Their sample bounds concern additive errors with their specified access model.

In B18, position and eight further planes miss at least four opposite pairs. Parameter counting for full tomography alone cannot establish ambiguity of a coarser invariant. The additional argument places the desired residue order and offset on one unseen pair and a possible ceiling on a second. Small ordinary magnitudes preserve positivity while the odd denominators preserve arithmetic restrictions. Thus the same exact restricted records can support every feasible profile. If the position law is supplied, count nine further settings for reconstruction and eight for the obstruction. Even within a single system a joint eigenbasis may require operations involving both qutrits.

The alternative measurement in B19 also has close precedents. [Gross, Theorem 6, items 1, 4 and 5](https://arxiv.org/pdf/quant-ph/0602001) gives the phase-point basis and parity identities. [Appleby, §7, Eqs. (83), (85), (88)–(90)](https://arxiv.org/pdf/quant-ph/0611260) constructs a Wigner positive operator-valued measurement and an affine readout. Here the two-qutrit displaced parities and the chosen contrast $t=1/11$ give 81 probabilities $r_w=(1-t^2)/81+t^2\mu(w)$. The multiplier $1/121$ is invertible modulo powers of two. Ordinary frequency errors grow by a factor of 121 under inversion. Charge outcomes, probe states and reference systems explicitly when comparing this setting with the ten projective bases or the entangled Bell measurement.

## An omitted setting with an exact decision rule

Omit the horizontal plane $v=0$ in the spread of labels $z=(u,v)$. Compare two prescribed devices with fresh independent errors. Set $q=33$ and

$$
 \mu_0(a,b)=p(a)/9,\qquad
 \mu_1(a,b)=\mu_0(a,b)+\frac{3\mathbf1_{b_1=1}-1}{81q}.
$$

Both laws are positive and each row retains its sum. Character orthogonality changes just the mode $z=((1,0),0)$ to $\omega/q$ and its negative to the conjugate. Every retained plane has identical probabilities at every depth. Tripling gives $h(3)=4$ and $0$ respectively. For a third law replace the perturbation by $4(3\mathbf1_{b_1=0}-1)/(81q)$. The [exact check](probe_test.py) gives a common denominator of 916839 and the following precision queries by modular exponentiation.

| Law | Depth 2 | Depth 7 | Depth 1572865 | Ceiling |
| --- | ---: | ---: | ---: | ---: |
| Baseline | 1 | 4 | 22 | Infinite |
| Phase perturbation | 0 | 4 | 22 | Infinite |
| Real perturbation | 1 | 2 | 2 | 2 |

Return to the first two devices. Prepare the uniform superposition and read the phase increment in the Fourier basis at one use. Count outcomes with first coordinate one. This event has probabilities $1/3$ and $35/99$. With 8192 independent trials choose the second device for counts at least 2814. Exact binomial sums give false-positive probability 0.02631881 and false-negative probability 0.02784567, rounded. These are calculated operating characteristics for two known laws and ideal preparations and readout. They supply a target for a blinded experiment. Deviations on the nine retained settings would challenge the assumed model or calibration.

## Statistical limits and attribution

For this pair the diamond distance equals the label distance $\|\mu_1-\mu_0\|_1=4/99$. [Sacchi, Eqs. (17)–(19)](https://arxiv.org/pdf/quant-ph/0505183) gives the orthogonal-unitary discrimination result. With equal priors the best single-use success is $101/198$. For $N$ independent calls, [Zhuang and Pirandola, Corollary 1, Eq. (8)](https://journals.aps.org/prl/pdf/10.1103/PhysRevLett.125.080505) reduce jointly telecovariant adaptive discrimination to a Choi-state test. Here the entire strategy can be simulated given the error labels. Bell probes recover them. Consequently the optimal success is $1/2+\|\mu_1^{\otimes N}-\mu_0^{\otimes N}\|_1/4$.

Write $x=\sum_w(\mu_1(w)-\mu_0(w))^2/\mu_0(w)=1193983/648600777$. Cauchy–Schwarz bounds the product distance by $\sqrt{(1+x)^N-1}$ because the second moment of the likelihood ratio multiplies across calls. Optimal success is below 0.613 at 100 calls. The bound rules out 75 percent success through 376 calls, and leaves the exact threshold unsettled.

Larger $q\equiv1\pmod{32}$ preserve the incompatible tripling answers while the distance tends to zero. The stronger B20 density argument uses simultaneous real and dyadic approximation, a classical principle stated in [Sutherland, Theorem 3.26](https://math.mit.edu/classes/18.785/2015fa/LectureNotes3.pdf). Its specific obligations are to choose a reference lift with no vanishing modes, preserve its profile by congruence, move the real target into the interior and repair each marginal through the last entry. A known denominator changes this decision problem.

This targeted review covers multipartite Weyl maps, commuting measurements, parity readouts, channel discrimination and the arithmetic tools. It establishes no priority for the combined result. The [7C register](../07C/Scope.csv) gives partial formal coverage of B17 and B18. The [profile proof](Review7D/Profiles.lean) verifies reconstruction from three depths given the profile formula and its bound on finite offsets. Deriving these hypotheses from a channel and providing a numerator witness are separate steps. B19 and B20 rely on written arguments. The numerical checks concern specified finite laws. A claim about spacetime dynamics would additionally require a physical derivation of the repeated channel and its probes.
