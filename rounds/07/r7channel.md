# Referee note on Paper II

The two core estimates survive the stated experimental assumptions in the body of the paper. The abstract needs the return condition, and the interpretation needs a sharper distinction between alphabet size and Shannon entropy. The additions below are written arguments or exact finite calculations. They have no new Lean certificate.

## Scope corrections

- Lines 2 and 81–89. State that $n,k,L$ are positive integers, $M=2^k$, $7^L\equiv1\pmod M$, $0\le h\le N=3^n$, and the endpoint is $\varepsilon\ge\mathrm{TV}(T_n,U_n)$. With the residue constraint removed, the one-label upper bound refers to this tolerance regime. At exact agreement even the first two detector words have joint matrix $K(t^2)^{\otimes n}/N$ of ordinary rank $N$, since $t>0$. Thus the unrestricted exact target still needs $N$ labels.
- Lines 6 and 31. A detector can estimate transition probabilities conditional on known input labels. With an unobserved uniform input its one-site marginal is uniform at every length. The three arms are independent conditional on that shared input.
- Lines 72 and 99. Use integer $a\ge1$ in the close-pair example to ensure valid channels. In the attainment construction specify a common scalar $s$ at all $3n$ coordinates and independent draws conditional on each surviving center word.
- Move lines 133–140 to §4 with the normalization example. The stopping rule concerns the classical endpoint construction.

## Why the return hypothesis matters

At $n=L=1$, $M=4$, the scaled table $3T$ has entries $1,2,0$ modulo four on equal, exactly-two-equal and distinct triples. For $h\le3$ the minimum alphabet is three for every tolerance, including the uniform-distance threshold. The unqualified formula at $h=3$ would give one.

Pad an alleged realization to two summands. One scaled weight is odd, the other even. The odd summand's support modulo two is a box with each side of size one or three by normalization. To disagree with the three diagonal cells on at most three cells forces a singleton diagonal box $ccc$. A larger box containing two diagonal points would be full, and a larger box containing at most one diagonal point already gives four or more errors. Two errors have been spent. At the six exactly-two-equal triples avoiding $c$, the odd summand vanishes modulo four. The even summand must give two on at least five of these six. Each other symbol occurs three times in every coordinate, so its conditional support modulo two contains both other symbols on all sides. Its sides must all have size three. It therefore contributes two everywhere modulo four. On all six distinct triples the odd term vanishes since at least two symbols differ from $c$. Every distinct triple is wrong, a contradiction. The target itself supplies three shared labels. Enumeration of the normalized residue factors in the companion checker gives at least eight errors for two labels.

## Cost and proof coverage

The factorization for Lean's `ATF.Alphabet.shared_lower` uses columns $\rho_k(N\pi_jp_j(x))$ and row vectors $(\rho_k(q_j(y)r_j(z)))_j$. Their contraction has total $N$ modulo $M$. The injections are $x\mapsto(x,x)$. The body of the paper correctly counts every damaged cell. P00's baseline exact reduction is being relaxed explicitly here. The error count survives multiplication by the unit $N$. When $d=N-h>0$ the untouched identity minor exhausts the dimension. Bordering it by a changed row and the corresponding marked column forces zero on that diagonal by the determinant. Exactly one change in every changed row leaves total $N-h$, requiring $M\mid h$. At $h=N$ the nonempty alphabet gives one. The proof works over the composite ring without a field-rank shortcut.

A written extension is available. In the returning case allow arbitrary real local factors, with the final table still in $\mathbb Z_{(2)}$. Every larger minor vanishes over the reals, hence over the embedded subring. Reducing the minor then gives the same determinant obstruction. The attainment construction already has rational local factors. The residue-box argument for the off-period counterexample above uses factorwise integrality and should remain in the original class.

The endpoint proof survives highly unequal weights. At $h=0$ keep the small positive $s$ from the stopping rule. Put $\pi_j=1/(Nq)$ for $j\ne0$ and $\pi_0=1-(N-1)/(Nq)$ for integers $q\equiv1\pmod M$ increasing to infinity. All weights still reduce to $1/N$. The coupling bound $2ns$ is uniform over the center law. The equality-pattern distribution conditional on a center is independent of its value. Thus the strict endpoint improvement still holds. Shannon entropy tends to zero although the minimum alphabet stays $N$. A deterministic shared variable would contradict the cardinality bound, so entropy has no minimizer in this regime. This distinction is crucial to the operational claim.

The likelihood ratios are strictly ordered and their numerators after clearing $7^{3L}$ reduce to $2,-1,2$ modulo seven. Every product avoids one. Both strict tails for the ordered coincidence pattern hold for $0<s<1$. Their product law therefore gives a strict improvement on the nontrivial increasing decision set. The denominator $27^n7^{3nL}$ is sufficient, and the bit-length assertion concerns each conditional trit probability. The cost ignores the number of rejected draws, stored coefficients and random bits.

## Statistical checks

For either specified simple hypothesis the observations are independent triples. The second moment $1+6t^4+2t^6$ gives the claimed lower bound via Cauchy–Schwarz. The agreement margin $t^2/3$ and variance at most $1/(4m)$ give the sufficient Chebyshev condition. The midpoint success at 2,401 trials concerns this pair statistic. An exact experiment using all three symbols is more informative.

At $L=1$ the probabilities in table order are $(72,228,43)/343$ and $(2,6,1)/9$. Within each pattern the conditional distributions coincide. For equal priors the full-data optimum is

$$
\frac12\sum_{i+j+l=m}\binom{m}{i,j,l}\max\left(\frac{72^i228^j43^l}{343^m},\frac{2^i6^j}{9^m}\right).
$$

Integer sums give $0.66648730\ldots$ at 305 samples and $0.66674403\ldots$ at 306. Discarding a sample cannot improve the optimum over all procedures. Thus 306 is the least sample count for success $2/3$ at length one. This binary test differs from recovering exact residues from frequencies without a height guarantee.

## Relations to other papers and sources

The equal-arm channel gives the three-leaf experiment of VII restricted to equal lengths. The factor $7^{-2L}$ in pair agreement and the period from VII agree. With all three initial labels zero, the translated product covariance column of VI at $m=L$ is the same ternary triple law. The requirement in II concerns return to the identity on each arm, while VI compares with the one-step covariance and uses the exponent $m-1$. III and IV charge hidden dimension and a common denominator respectively. The different objectives do not transfer automatically. IX counts a shared summation index and permits signed rational factors. Its charge needs no stochastic normalization. The Walsh example is correct after specifying primitive integral representatives, and it supplies no lower bound on arbitrary quantum resources.

The existing [quantum comparison](https://arxiv.org/abs/1405.6015) and [integral lattice example](https://arxiv.org/pdf/math/0411029) give context. Nearer classical comparisons include [Allman et al. on latent class models and nonnegative tensor rank](https://arxiv.org/abs/1305.0539) and [Kumar, Li and El Gamal on common entropy in exact two-party generation](https://arxiv.org/abs/1402.0062). Neither implies the stated damaged-cell formula.
