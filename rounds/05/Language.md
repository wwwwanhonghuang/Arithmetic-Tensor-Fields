# Paper IX · Counts, slices and simultaneous precision

**Verdict.** IX-A and IX-B survive under the charged triangle model with unrestricted rational local maps. The sharp projection proof and the limit are written arguments. A further finite result below resolves the equality case for arbitrary numbers of alternatives. This consequence needs separate review and carries no priority claim.

## The model checked by Lean

P00 (p. 15) recognizes equal triples using one rule per bit. Paper IX adds a second rule for 1. Number positions from the right starting at zero. A derivation of length $n$ corresponds bijectively to a word $u$ and a subset of its one-positions. At step $i$, prefix bit $i$ to every block and use the second rule precisely on marked positions. Reading a history recovers both objects. This establishes the interpretation of the definition in Grammar.lean. Sharing a predecessor in a packed representation preserves two outgoing choices. No bound on storing that representation or recognizing a single triple follows.

Write $N=2^n$, $s(u)$ for the number of ones, and $T$ for the diagonal table with weights $d_u=2^{s(u)}$. Lean verifies counts, support, squared energy $5^n$ and the arithmetic lower bound. The hypothesis in Slices.robust_diagonal concerns the final entrywise error. For rational entries, two-adic norm at most $2^{-k}$ means membership in $2^k\mathbb Z_{(2)}$. The visible entries satisfy $s(u)<k$ strictly. The induction allows pivot factors with even denominators and mixed orientations.

For alternative $j$ put $r_j=\min(a_j b_j,b_j c_j,c_j a_j)$. Triangle.to_slices and Triangle.alternatives give $B=\sum_{t<k}\binom nt\le\sum_j r_j$. Here and below binomial coefficients vanish beyond $n$. The cost translation follows from Triangle.cost_cube. With $m\ge1$, $C=\max_j\log_2(a_jb_jc_j)+\frac32\log_2 m$, the integer sum is at most $r=\lfloor 2^{2C/3}\rfloor$. This uses the cost of the shared alternative and a unit equilateral placement. The argument does not use the separate errors in P00 (16).

## Sharp real inequality for arbitrary weights

Let $E_r$ be the sum of the smallest $\max(N-r,0)$ squared diagonal weights. For any real sum $Z$ of at most $r$ slices, $\|T-Z\|_F^2\ge E_r$. Here is an independent proof avoiding a matrix square root.

In each mode let $R_i$ project orthogonally off the span of the single-word factors of its $r_i$ slices. The product projection kills $Z$. Set $D=\operatorname{diag}(d_u)$ and $Ae_u=R_x e_u\otimes R_y e_u$. The squared projected residual is $\|AD R_z\|_F^2$. The map $A$ is a contraction by restriction of a projection to an orthonormal family. Moreover

$$
\operatorname{tr}(A^\top A)=\sum_u (R_x)_{uu}(R_y)_{uu}\ge N-r_x-r_y,
$$

by $ab\ge a+b-1$ on $[0,1]^2$. Let $M$ project orthogonally off the range of $AD(I-R_z)$. Then $MAD R_z=MAD$. The positive contraction $A^\top M A$ loses at most $r_z$ in trace since $\operatorname{rank}(I-M)\le r_z$ and $AA^\top\le I$. Consequently

$$
\|T-Z\|_F^2\ge\|MAD\|_F^2=\sum_u d_u^2(A^\top M A)_{uu}\ge E_r .
$$

The last step places at least $N-r$ units of mass on the cheapest coordinates with capacity one per coordinate. Keeping the largest $r$ weights attains the bound for ordinary approximation.

## Additional written consequence · A finite optimum

For $n,k\ge1$ impose both the arithmetic condition and $\|T-Z\|_F\le\varepsilon\|T\|_F$. Allow $m$ to vary. For $\varepsilon>0$ define

$$
R=\max\{B,\min\{j\in\{0,\ldots,N\}: E_j<\varepsilon^2 5^n\}\}.
$$

For $\varepsilon=0$ set $R=N$. Then the minimum charge is $\frac32\log_2 R$.

**Strict threshold.** Suppose $r<N$ and equality holds in the sharp real bound. Perturb only the unique smallest diagonal weight from 1 to $1+\delta$, with $0<|\delta|<1/2$. The sharp bound for this perturbed target increases by $2\delta+\delta^2$. The squared error of the same $Z$ changes by $2\delta(1-Z_{000})+\delta^2$, where 0 denotes the all-zero word. Both signs force $Z_{000}=0$, contradicting $Z_{000}\equiv1\bmod 2^k$. Thus $r\ge R$. Already at $n=k=1$, squared error budget 1 admits a single real product, but the joint problem needs two alternatives at the optimum. Indeed the minimum charge is $3/2$ bits, and one alternative would require its integral wire product to equal $2^{3/2}$.

**Attainment.** Use $R$ products with trivial wires. In one list take the top $R$ diagonal entries. In a second list take the $B$ visible entries and pad with zero products. Both use integer single-word factors. For each pair of corresponding scalar entries $a,b$ use

$$
a+\frac{(b-a)\bmod 2^k}{q},\qquad q\equiv1\bmod 2^k,\quad q\longrightarrow\infty .
$$

Each factor has the prescribed residue and tends to its real target. Continuity of the finite contraction and strict slack give feasibility at some finite $q$. For zero tolerance take the exact diagonal. Denominator size is uncharged.

## IX-B · Rates and a single alternative

For $k/n\to\alpha$, the largest binomial term in $B$ occurs at $\min(k-1,\lfloor n/2\rfloor)$. The sum is at most $n+1$ times that term, giving rate $h(\min(\alpha,1/2))$ by Stirling, with $h$ binary entropy. Squared weights divided by $5^n$ form a Bernoulli product law of parameter $4/5$. The window $|s-4n/5|\le n^{3/4}$ misses mass at most $4/(25\sqrt n)$ by Chebyshev. Each word inside has mass $2^{-nh(4/5)+O(n^{3/4})}$. Vanishing error therefore needs at least $2^{nh(4/5)-o(n)}$ words. Taking the window together with the visible words attains the larger of the two rates. The cost rate multiplies it by $3/2$.

For a single alternative one can verify the progression-free input directly. For integer $d\ge1$ take $q=2^d$, $L=(2q)^d$. Encode $d$ digits from $0$ to $q-1$ in base $2q$, then add one. Keep a largest level of equal squared Euclidean digit norm. It contains at least $q^d/(d(q-1)^2+1)$ integers. A midpoint equation holds digitwise without carries. Strict convexity forces three equal vectors.

For $M$ retained words choose the least $d$ with $2d^2-d-\log_2(d+1)\ge\log_2 M$. There are enough triples $(x,x+t,x+2t)$ with $1\le x\le L$ and $t$ retained from the level. Assign distinct triples to words, recording each word on all three incident pairs and its weight at one site. Any accidental triangle would require $t_1+t_2=2t_3$, forcing the same selected triple. Since $\log_2 L=\frac12\log_2 M+O(\sqrt{\log M}+1)$, dimensions $3L$ suffice. The tolerance may be chosen to vanish with the construction. A prescribed faster tolerance requires its own analysis.
