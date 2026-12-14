# Shared Randomness, Sampling and Channel Denominators

**Verdict.** II-A, II-B and IV-A survive the audit for the stated classical experiments. P00 (9) needs an explicit amendment for II-A allowing up to $h$ differing residue cells in the fixed detector basis. The lower bound counts shared labels. Any quantum extension would require its own operation class and measurement rule.

## II-A · From a shared cause to the Lean hypothesis

Let $N=3^n$, $M=2^k$ with $n,k\ge1$, and $t=7^{-L}$ with $7^L\equiv1\pmod M$. The target law $T_n$ uses independent centers for the $n$ trials. Each arm reduces to the identity, so multiplying by the unit $N$ gives one marked cell per row at column $(x,x)$. Multiplication by this unit preserves every disagreement.

For a competing law with mixing probabilities $\pi_s$ and conditionally independent word distributions $p_s,q_s,r_s$, take

$$
A_{xs}=\rho_k(N\pi_s p_s(x)),\qquad
B_{(y,z),s}=\rho_k(q_s(y)r_s(z)).
$$

Their contraction equals the scaled reduced law, with total $N$ modulo $M$. Here the factors themselves have odd denominators. This supplies all probabilistic inputs to `Alphabet.shared_lower`. It proves the lower bound $d\ge N-h+\mathbf 1_{M\nmid h}$ for $0\le h\le N$. If the final law alone were integral at two, this particular factorwise reduction would require justification.

For attainment delete $h$ center words when $M\mid h$ and $h-1$ otherwise. At least one remains since $N$ is odd. Give one survivor all deleted mass. A surviving weight may vanish after reduction, so count its changed cell too when necessary. The change is zero modulo $M$ if $M\mid h$. Use private arm parameter $s=(1+Ma)^{-1}$, $a$ a positive integer. Conditional on any center word, each of the $3n$ outputs has TV distance $2s/3$ from a uniform trit. Product coupling followed by averaging bounds the distance to the uniform law $U_n$ by $2ns$. This suffices for any tolerance strictly above $\operatorname{TV}(T_n,U_n)$. At $h=0$ the target itself attains the bound even with zero tolerance.

### Additional written result at equality

For $L\ge1$ the construction also works at $\varepsilon=\operatorname{TV}(T_n,U_n)$. In increasing order of coincidence, the single-triple likelihood ratios against uniform are

$$
1-3t^2+2t^3,\qquad 1-t^3,\qquad 1+6t^2+2t^3.
$$

Clearing $7^{3L}$ gives numerators nonzero modulo seven in all three cases. No product can equal one. Thus $A=\{T_n>U_n\}$ is a nonempty proper increasing set of class vectors. For sufficiently small $s$, the constructed law $P_s$ has the same signs of $T_n-P_s$ as at $s=0$ in every cell.

Conditional on any center word, class vectors have the same product law by translation invariance. Relative to $s=0$, the all-equal probability $(1+6s^2+2s^3)/9$ increases strictly and the all-distinct probability $2(1-3s^2+2s^3)/9$ decreases strictly. Replacing the class distribution one coordinate at a time therefore increases the probability of $A$ weakly at each step and strictly at a coordinate with a nonconstant section. Such a section exists and has positive probability because all classes have positive mass. Hence $P_s(A)>U_n(A)$, giving $\operatorname{TV}(T_n,P_s)<\operatorname{TV}(T_n,U_n)$. This extension awaits formal verification.

## II-B · Two known hypotheses

With equal priors, optimal success is $(1+\operatorname{TV})/2$. The three likelihood ratios have uniform masses $2/9,2/3,1/9$. Their second moment is $1+6t^4+2t^6$. For $m$ independent triples, Cauchy–Schwarz and multiplication of second moments give $4\operatorname{TV}^2\le e^{8mt^4}-1$. Success $2/3$ therefore requires $m\ge \log(13/9)/(8t^4)$ using the natural logarithm. The agreement-frequency midpoint has margin $t^2/3$ and variance at most $1/(4m)$ under either hypothesis. Chebyshev gives sufficiency for $m\ge27/(4t^4)$. This is a binary testing result. Inferring exact residues of an arbitrary law from samples would require additional assumptions.

## IV-A · Real tolerances and integral counts

Let $Q=7^L=3a+1$, $L\ge1$. For a ternary zero-sum vector the total positive mass equals the largest absolute coordinate, since at least one sign occurs at most once. Thus the three singleton inequalities express column TV exactly. Clearing the common denominator $qQ$ gives integer deviations. For real $\eta$, supply the rational parameter $\tau=\lfloor\eta qQ\rfloor$ to `ChannelCost.Fits`. For $0\le\eta\le 2/(3Q)$ the cap $3\tau\le2q$ follows. Under $3M\mid q-Q$, the threshold $2(Q-q)/3$ is integral, so flooring leaves feasibility unchanged.

The [new Lean proofs](Audit5/RealTolerance.lean) cover the ternary norm identity, flooring and the real feasibility test with cleared budget $t=\eta q Q$. The target permits restriction to $q\le Q$. The Lean classification then forces $q=3b+1$ for the common off-diagonal count $b$. Since $\gcd(q,b)=1$, this denominator is minimal for that table. The least feasible integer congruent to $Q$ modulo $3M$ above or equal to $(1/Q+3\eta/2)^{-1}$ gives the unique minimizing table.

**Failure outside the cap.** At $Q=7$, $M=2$ and $\eta=8/35$, the channel $K(-1/5)$ has diagonal $1/5$, off-diagonals $2/5$, correct parity and TV exactly $8/35$. Denominators one and three fail. Extrapolating the formula gives seven, whereas the minimum is five.

The independent `check_channels.py` scans balanced cell changes, tests the endpoint construction, evaluates exact likelihood moments and checks 3,448,263 ternary columns. For $L=1$, 100 samples cannot reach the testing threshold, while an exact binomial sum gives midpoint success between 0.7591 and 0.7592 at 2,401 samples.
