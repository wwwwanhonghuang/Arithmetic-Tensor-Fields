# Quantum operations compatible with one group field propagator

**Papers V and VI · Mathematical development for review.** The ternary model fixes a position transition on the gauge quotient. How much of a coherent subdivision law does that determine? Under an explicit covariance assumption, a three-parameter formula classifies the entire precision profile. In a specified class of experiments with no reference system, ten choices of basis suffice to determine it. Even nine choices including position can be compatible with every profile at once.

These are written arguments with finite controls. The exact modular readings require an arithmetic specification of the model. Quantum experiments ordinarily yield samples. The distinction becomes decisive in the last section.

## 1. The experiment

Set $H=\mathbb F_3^2$ and $V=H\oplus H$. Use the position basis of $\mathbb C^H$. Put $\omega=\exp(2\pi i/3)$ and
$$
W_{(a,b)}|x\rangle=\omega^{b\cdot x}|x+a\rangle,\qquad
[w,z]=b\cdot u-a\cdot v,\quad w=(a,b),\quad z=(u,v).
$$
The relation $W_wW_zW_w^\dagger=\omega^{[w,z]}W_z$ fixes the sign of the transform. Fix one memoryless completely positive trace-preserving map $\Phi$. Each subdivision uses this same map, with fresh noise each time. Assume it commutes with conjugation by every $W_w$. This symmetry is an extra physical hypothesis beyond taking a gauge quotient.

Such a map is a unique random Weyl channel,
$$
\Phi(\rho)=\sum_{w\in V}\mu(w)W_w\rho W_w^\dagger,\qquad
\Phi(W_z)=\lambda_z W_z,\qquad
\lambda_z=\sum_w\mu(w)\omega^{[w,z]}.
\tag{1}
$$
Indeed the conjugations have distinct joint characters on the 81 Weyl matrices by nondegeneracy of the pairing. Hence a commuting map is diagonal there. Inverse character transformation expands it in the 81 conjugations. Applying that expansion to half the entangled vector $|\Omega\rangle=\frac13\sum_x|x,x\rangle$ produces a matrix diagonal in the orthonormal basis $(W_w\otimes I)|\Omega\rangle$. Its diagonal coefficients are $\mu(w)$. Complete positivity and trace preservation make them nonnegative and of sum one. The converse follows directly from (1). Composition convolves the weights, since the scalar phases of products cancel in conjugation.

We impose $\mu(w)\in R=\mathbb Z_{(2)}$, the rationals with odd denominator. Entrywise congruence of superoperators in position matrix units is taken over $S=R[\omega]$. In particular, a Bell measurement on the two systems in the preceding construction gives the probabilities $\mu(w)$. The probabilities and the superoperator determine one another by integral linear maps over $S$, since the factor $1/3$ and all basis entries are in $S$. So do $\mu$ and $\lambda$, by the inverse transform with divisor 81. These changes preserve the minimum valuation of a difference. Write $\nu(a+b\omega)=\min(\nu_2(a),\nu_2(b))$, with $\nu(0)=+\infty$. This is multiplicative in the additive-valuation sense because $S/2S=\mathbb F_4$ is a field.

The position transition is $p(a)=\sum_b\mu(a,b)$. Fix the law of [the bare covariance](https://github.com/wwwwanhonghuang/Arithmetic-Tensor-Fields/blob/d6a7dc20f7dc966f4f52565844fdfb21c85a734b/rounds/07A/expansion_QFT.md) on the quotient of three labels under simultaneous translation. For $a=(a_1,a_2)$ its numerator over 343 is 43, 38 or 36 according as $(a_1,a_2,0)$ has one, two or three distinct entries. This law results by taking three independent shifts with probabilities $(3,2,2)/7$ and subtracting the third shift from the first two. Its nonconstant Fourier values are $7^{-2}$ and $7^{-3}$. Indeed the character indexed by $v$ sees the three coordinates $(v_1,v_2,-v_1-v_2)$, each nonzero coordinate supplying $1/7$. Thus $\lambda_{(0,v)}$ is fixed. Every other Fourier coefficient concerns a coherence. All lifts have identical position histories when the system is prepared and read in the position basis, including experiments that measure position at intervening steps.

## 2. Classification of all subdivision depths

For $m>1$, define $h_\Phi(m)$ to be the greatest $k\ge0$ for which $\Phi^m\equiv\Phi\bmod 2^k S$. Value zero means failure at parity. The identity subdivision $m=1$ has infinite precision. Put
$$
\begin{aligned}
T&=\operatorname{lcm}_{\nu(\lambda_z)=0}\operatorname{ord}_{\mathbb F_4^\times}(\lambda_z\bmod2),\\
C&=\min_{0<\nu(\lambda_z)<\infty}\nu(\lambda_z),\\
B&=\min_{\nu(\lambda_z)=0}\big(\nu(\lambda_z^6-1)-1\big).
\end{aligned}\tag{2}
$$
An empty minimum is infinity. Here $C$ denotes a ceiling, distinct from the covariance of Paper VI. We have $T\in\{1,3\}$, $C\in\{1,2,\ldots,\infty\}$ and $B\in\{1,2,3\}$.

**Profile theorem.** Put $n=m-1>0$. Then
$$
 h_\Phi(m)=
 \begin{cases}
 0 & T\nmid n,\\
 1 & T\mid n,\ n\text{ odd},\\
 \min(C,B+\nu_2(n)) & T\mid n,\ n\text{ even}.
 \end{cases}
 \tag{3}
$$
Every triple of parameters in the stated ranges occurs. Distinct triples can give the same profile when the ceiling hides the offset.

**Derivation.** The invertible transforms give $h_\Phi(m)=\min_z\nu(\lambda_z^m-\lambda_z)$. An eigenvalue equal to zero gives no constraint. A nonzero nonunit has contribution exactly $\nu(\lambda_z)$ for every $m>1$, since $1-\lambda_z^n$ is a unit. For a unit let $t\in\{1,3\}$ be its residue order. When $t\nmid n$ the contribution is zero. For $t\mid n$ put $y=\lambda_z^t\equiv1\bmod2$. Odd powers of $y$ preserve $\nu(y-1)$ by geometric factorization. For odd $n$ the fixed unit $7^{-3}$ has contribution one, attaining the minimum.

For even $n$, the square $y^2$ is one modulo four. Each further squaring adds one to the valuation of the difference from one because the sum with one has valuation one. Also $\nu(y^2-1)=\nu(\lambda_z^6-1)$ since $3/t$ is odd. Thus the contribution is $\nu(\lambda_z^6-1)-1+\nu_2(n)$. The formula includes the case $y^2=1$ by the infinite valuation convention. Each offset is at least one. The visible mode $7^{-3}$ has offset $\nu_2(7^{18}-1)-1=3$. This proves (2) and (3). The initial minimum over Fourier modes works on any elementary ternary group. The numerical ceiling on $B$ and the odd branch in (3) use the specified position law.

**Consequences.** For $k\ge2$ the family of passing nonidentity factors is empty if $k>C$. Otherwise it consists exactly of
$$
 m\equiv1\pmod {T\,2^{\max(1,k-B)}}.
 \tag{4}
$$
At parity the condition is $m\equiv1\bmod T$. There are nested increasing depths with unbounded direct precision exactly when $C=\infty$. For example, multiply the successive factors $1+T\,2^j$ for $j\ge1$. Each new factor has increasing precision, but their accumulated product need not return to the original channel at increasing precision. For direct returns from the original scale instead take $m_j=7^{2^j}$, so $m_j\mid m_{j+1}$ and $m_{j+1}/m_j=m_j$. Here $3\mid m_j-1$ and $\nu_2(m_j-1)=3+j$ for $j\ge1$. The real position law tends to uniform along these depths. The direct arithmetic return coexists with erasure of the nonconstant position modes in the ordinary limit.

For the three devices of Round 7A, the shift channel $Q$ and position-dephased channel $M$ have $(T,B,C)=(1,3,\infty)$. A fixed nontrivial phase after each shift gives $(3,3,\infty)$. The Bell experiment also gives
$$
 \|\Phi_\mu-\Phi_{\mu'}\|_\diamond=\sum_w|\mu(w)-\mu'(w)|.
 \tag{5}
$$
It attains the lower bound on orthogonal labels. The upper bound is the triangle inequality applied to the conjugations. Thus the earlier $16/9$ distance compares a point mass and a uniform distribution on nine phases. The distance two occurs when two phase labels differ with certainty, and zero when they coincide. These calculations confirm the earlier formulas for the powers.

## 3. Selection by commuting measurements

In one setting choose a maximal isotropic plane $L\le V$ for the bracket, prepare a particular simultaneous eigenvector of $W_z$ for $z\in L$, and measure in the same joint basis after a chosen positive power. The nine commuting Weyl matrices are independent, so simultaneous diagonalization spans the whole algebra of diagonal matrices in that basis. The eigenlines have dimension one. An error $W_w$ permutes those lines with relative character $\omega^{-[w,z]}$, $z\in L$. The measured probabilities are exactly the masses of the cosets $w+L$, since $L^\perp=L$. Character transformation in nine outcomes recovers $\lambda_z$ for $z\in L$ with the sign fixed by (1). The divisor nine is a unit. At depth $m$ these same settings read the powers $\lambda_z^m$.

**Selection theorem.** Counting the position basis as one setting, ten such settings determine the whole channel at one step. They also suffice modulo every $2^k$. For every collection of at most nine such settings containing position there is a single collection of exact observed probabilities at all depths compatible with every triple $(T,B,C)$. The lower bound concerns independent runs with a common preparation and measurement basis in each setting, without interleaved coherent controls. Position counts as one of ten, leaving nine additional settings when its law is supplied. It does not include the entangled Bell experiment.

**Upper bound.** Use $L_\infty=\{(0,v)\}$ and the nine graphs $(u,M_{s,t}u)$ of
$$
 M_{s,t}=\begin{pmatrix}s&t\\t&-s\end{pmatrix},\qquad s,t\in\mathbb F_3 .
$$
Symmetry implies isotropy. Nonzero differences have determinant $-(\Delta s)^2-(\Delta t)^2\ne0$. The planes meet only at zero, and their $10\cdot8$ nonzero vectors cover the 80 available.

**Lower bound and realization of every profile.** At most nine planes cover at most 72 nonzero vectors, even allowing arbitrary intersections. At least eight nonzero vectors remain, in at least four pairs $\{z,-z\}$. Choose two different uncovered pairs represented by $z,y$. Start with the strictly positive law $\mu_0(a,b)=p(a)/9$. Its Fourier coefficients vanish outside $L_\infty$. Keep all its covered coefficients, and set
$$
 \lambda_z=\omega^{\mathbf1_{T=3}}c_B/q,\qquad
 (c_1,c_2,c_3)=(1+2\omega,5,1),\qquad
 \lambda_y=\begin{cases}2^C/q&C<\infty,\\0&C=\infty.\end{cases}
 \tag{6}
$$
Take conjugates at the negatives. Leave the other uncovered coefficients zero. Choose the integer $q\equiv1\bmod32$ sufficiently large. Inverse transformation gives rational perturbations with odd denominators because paired terms produce traces in $R$ and 81 is odd. For each weight the change has absolute value at most $2(|c_B|+2^C)/(81q)$, omitting $2^C$ when the ceiling is infinite. This can be made less than the least baseline mass. The coefficient at zero retains normalization, and the position plane retains the marginal.

All three $c_B$ reduce to one modulo two. Their sixth powers minus one have valuations $2,3,\infty$, respectively, since $(1+2\omega)^2=-3$ and $5^6-1=15624$. The denominator congruence leaves the first two valuations unchanged and the third at least five. The existing modes already furnish offset three. Thus (6) realizes the required triple in the same lift, simultaneously for all depths. All selected probabilities agree with those of $\mu_0$ even as exact real numbers at every depth. Choosing settings deterministically and adaptively from the previous replies cannot overcome this obstruction along the baseline transcript with that same budget.

At a fixed $m>1$, let $h(m)=\nu_2(7^{m-1}-1)$ be the maximum position precision. The attainable coherent precisions are every integer from 1 through $h(m)$, together with zero exactly when $3\nmid(m-1)$. Tripling allows precisions 0 through 4. Thirteen allows 1 through 5. Position alone certifies a common return across all lifts exactly at parity with $3\mid m-1$.

**Randomized choices.** There are 36 conjugate pairs outside the position plane. Eight further planes can reach at most 32. On the baseline transcript, at least one fixed pair is omitted with probability at least $1/9$ over random choices and sampled replies. Modify just that pair to have equal real Fourier coefficients $2^C/q$ as in (6), with $q$ sufficiently large and odd. All covered modes except this pair are unchanged. This gives different profiles with arbitrarily many distinct finite ceilings $C$. Couple each protocol to its baseline run until the first use of the selected pair. On the omission event all replies agree throughout. Under a uniform prior on $J$ different ceilings the success probability for identifying the full profile is at most $8/9+1/(9J)$. Letting $J$ grow bounds the worst-case success by $8/9$ for this class of randomized protocols.

### A single measurement without an entangled input

The cost of ten settings depends on the projective readout restriction. Permit an 81-outcome positive operator-valued measurement (POVM) on the nine-dimensional system. Put $A|x\rangle=|-x\rangle$, $A_w=W_w A W_w^\dagger$, $t=1/11$ and
$$
 \rho=(1-t)I/9+tA,\qquad E_w=W_w\rho W_w^\dagger/9 .
$$
The reflection has trace one and squares to the identity. Thus $\rho$ has trace one and least eigenvalue $(1-10t)/9=1/99$. The sum of the effects is the identity because it commutes with all Weyl operators and has trace nine. A product $A_w A_z$ is a scalar multiple of $W_{2(w-z)}$ since parity reverses the Weyl labels. Every nonidentity Weyl matrix has zero trace. Therefore $\operatorname{tr}(A_w A_z)=9\mathbf1_{w=z}$. For this single input and measurement the probabilities are
$$
 r_w=\operatorname{tr}(E_w\Phi(\rho))=(1-t^2)/81+t^2\mu(w).
$$
The multiplier $1/121$ is a unit at two, so the affine readout recovers every digit without loss. For ordinary frequencies it attenuates differences by a factor of 121. It costs more outcomes per setting than a joint eigenbasis. This uses the familiar displaced-parity construction from [Gross on finite Wigner functions](https://arxiv.org/abs/quant-ph/0602001). The choice of an odd-denominator contrast makes explicit the differing sensitivities of ordinary and modular tests.

## 4. Precision in ordinary experiments

**Density theorem.** Fix the bare position law and any triple in (2). Rational lifts with that triple are dense for diamond distance among all Weyl lifts of the same marginal, including lifts with arbitrary real probabilities. Consequently no finite number of uses of an otherwise unspecified device can give a uniformly reliable decision between two distinct profiles with a success guarantee strictly above chance.

**Proof.** First construct a rational lift with the target triple and no zero Fourier coefficients. Use (6) with position alone prescribed, replacing every still-zero hidden coefficient by $1/q$, in conjugate pairs. Take $q$ larger if needed for positivity. These additional modes have trivial residue order and offset at least four. If $C=\infty$, this replacement includes the pair $y,-y$. There are now no vanishing eigenvalues to which a small modular perturbation could assign a new finite ceiling.

Choose $L\ge5$, also larger than $C$ when $C$ is finite. Congruence of all weights modulo $2^L$ retains the prescribed nonunit valuations, the unit residue orders and the minimum offset, since the visible modes fix its maximum at three. It remains to approximate an arbitrary real lift in that residue class. First mix it by an arbitrarily small amount with $\mu_0$ to put it in the interior. In each row of fixed $a$, approximate the first eight desired weights $x$ by $j/D$ for a common large odd $D$. If the reference weight from the constructed lift is $r$, choose $j$ nearest to $Dx$ in the residue class $Dr\bmod 2^L$. The error is at most $2^{L-1}/D$. Set the ninth weight equal to the marginal minus the first eight. It has the right residue, an error at most eight times as large and positive value for sufficiently large $D$. This proves density by (5). There is no uniform bound on coefficient heights here.

For a fixed budget of $N$ uses, two candidates can be chosen at distance less than any $\varepsilon>0$. Replace the channels one use at a time in a strategy with ancillary systems, adaptive controls and a final measurement. Trace-norm contractivity between uses and the definition of diamond distance give a final trace-norm difference at most $N\varepsilon$. With equal prior probabilities the success probability is at most $1/2+N\varepsilon/4$. This is a worst-case obstruction under the stated information model. Known finite coefficient lists, exact construction data or a lower bound on separations can change the inference problem.

For example, if every weight has a known common odd denominator $D$, a Bell experiment can reconstruct that finite list with high probability. Round each empirical frequency to the nearest multiple of $1/D$. For $N$ independent trials, each frequency has variance at most $1/(4N)$. Chebyshev's inequality followed by a union bound gives error probability at most $81D^2/N$. This elementary sufficient bound illustrates why a height budget affects an operational interpretation.

## 5. Failure outside the symmetry hypothesis

The phase $U|x\rangle=\omega^{x_1^2}|x\rangle$ gives an especially simple negative control. Compare $\Gamma=Q\circ\operatorname{Ad}_U$ with $\Gamma'=Q\circ D_1$, where $D_1$ dephases the first position coordinate and leaves the second untouched. The diagonal entries evolve by $p$ in either device. Their single-use probabilities in the Bell basis also coincide. Indeed the expansion of $U$ in diagonal Weyl operators has three nonzero coefficients at phase labels $(j,0)$, each of squared modulus $1/3$. This follows by squaring the three-term sums
$$
 \frac13\sum_{s\in\mathbb F_3}\omega^{s^2-js},\qquad j\in\mathbb F_3 .
$$
After a shift $a$, the same squared magnitudes occur at the three Weyl labels with that shift. The dephasing channel is the uniform mixture of those three phases. The Bell measurement has discarded off-diagonal entries between Bell vectors that the first device retains. The nonlinear phase fails Weyl covariance since its commutator with a shift in the first coordinate is a nonconstant diagonal phase. Composing with the invertible Weyl-covariant map $Q$ preserves that failure. The following parity discrepancy also proves the two channels cannot both be Weyl mixtures.

The bare shift law reduces to the point mass at zero modulo two, so $Q\equiv I$. Hence $\Gamma^3\equiv I$, whereas $\Gamma\not\equiv I$ on $|1,0\rangle\langle0,0|$. The second device is a Weyl mixture with Fourier coefficients equal to visible position values or zero. It passes the tripling test through exactly four digits. Thus the same position record and one-use Bell data can give opposite conclusions even at parity outside the selected family.

A second limitation is independence between steps. Drawing a Weyl label once and keeping it for three calls gives the identity in the absence of interventions since $3w=0$. Redrawing an independent label each time gives the convolution cube. A one-use channel specification alone does not impose fresh environments.

## 6. Attribution and the remaining physical problem

The diagonalization and operational ingredients have precedents.

- [Siudzińska and Chruściński, Theorems 2 and 4](https://arxiv.org/pdf/1711.10823#page=6) connect Weyl maps, covariance and complete positivity. [Basile et al.](https://arxiv.org/abs/2310.10947) treat multipartite Weyl channels and Fourier conditions. The two ternary factors used here have a different label group from one cyclic system of order nine.
- [Sacchi, equations (17)–(20)](https://arxiv.org/pdf/quant-ph/0505183#page=3) treats discrimination of random orthogonal unitaries with maximally entangled inputs. Equation (5) is the corresponding specialization.
- [Gibbons, Hoffman and Wootters](https://arxiv.org/abs/quant-ph/0401155) develop finite-field phase space and complete mutually unbiased bases. The commuting spread used above is a concrete instance. The additional issue here is which simultaneous arithmetic profiles remain possible on the unmeasured modes.
- [Korzekwa et al., Proposition 22](https://chaos.if.uj.edu.pl/~karol/pdf/KCPZ19.pdf#page=18) give distinguishable channels sharing a classical action. The ambiguity of channel realizations is an established phenomenon.

The fixed-marginal classification, the omitted-setting constructions and the simultaneous density statement are proposed applications for review. No priority or formal verification is claimed. The accompanying Python controls verify explicit witnesses, classical marginals, spectra, a finite range of convolution powers and the nonlinear-phase calculation. The general quantifiers are supported by the written proofs.

For a physical application, derive a dilation or other operational law from the model, test its covariance, specify which probes and repetitions are available, and explain the source of exact arithmetic information. The results above constrain what a model with those additional structures can predict. The Euclidean covariance of a group field supplies none of the extra experimental choices by itself.
