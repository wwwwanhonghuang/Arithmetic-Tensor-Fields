# Two exact resource comparisons for the ternary model

Round 3 · Candidate results for Papers II and IV · Ordinary proofs and finite checks

Use the three labels $0,1,2$ as fixed detector outcomes. Let $P$ have all entries $1/3$ and let $K(t)=P+t(I-P)$. One elementary step has $t=1/7$. Since $P^2=P$, a block of $L$ steps has $t=7^{-L}$. All probabilities are nonnegative rationals with odd denominators. Write $M=2^k$ with $k\ge1$ and reduce each probability modulo $M$ by inverting its denominator. Use total variation $\operatorname{TV}(p,q)=\frac12\sum_i|p_i-q_i|$.

## II · Size of the Shared Alphabet

A uniform ternary center sends its label through three independent channels $K(t)$. Write $T$ for the joint output law and $U$ for uniform probability on all 27 triples. Take $n\ge1$ independent copies and group the outputs by detector, forming three words of length $n$. Put $N=3^n$. Assume $7^L\equiv1\pmod M$, so $T^{\otimes n}$ reduces to $N^{-1}$ on equal triples of words and zero elsewhere.

A realization draws one shared variable with $d$ possible values. Given that variable, each detector independently produces a word with any allowed conditional law. Private randomness is free. Each extra shared choice must be counted in $d$. There is no communication. Impose a TV tolerance $\varepsilon$ on the full joint law and allow at most $h$ entries of its residue table to disagree. Each entry counts once, including entries outside the diagonal.

**Candidate II.** For integers $0\le h\le N$ and $\varepsilon>\operatorname{TV}(T^{\otimes n},U^{\otimes n})$, the minimum alphabet size is

$$
d_{\min}=N-h+\mathbf 1_{M\nmid h}.
$$

Dropping the residue condition gives minimum one. At $h=0$ the joint minimum is $N$ even at zero tolerance.

**Proof.** Flatten the first detector against the other two. Each value of the cause contributes a rank-one matrix, so every minor of order greater than $d$ vanishes over the rationals and hence after reduction. At least $N-h$ rows have no error. Their corresponding diagonal columns exhibit a unit minor of that size.

Suppose $d=N-h>0$. Equality forces exactly $h$ changed rows and one changed cell in each. Adjoin any changed row and its own diagonal column to the untouched minor. The added column vanishes on the untouched rows, so the enlarged determinant forces the changed row's diagonal cell to vanish modulo $M$. That cell must be its only error. The reduced mass is now $(N-h)/N$, which must equal one. Hence $M\mid h$. At $h=N$, positivity of the alphabet size suffices. This uses determinants over the residue ring and never assumes field rank for composite $M$.

For the upper bound remove $h$ center words if $M\mid h$, otherwise remove $h-1$. Give their entire mass to one remaining word. The deleted cells disagree, and the receiving cell adds at most one more disagreement, adding none if $M\mid h$. On each coordinate at each detector use the channel $K((1+Ma)^{-1})$ for a positive integer $a$. Its residue is the identity. As $a$ grows the resulting law tends to $U^{\otimes n}$, so the strict TV tolerance is met for some finite $a$. At zero error and zero tolerance use the original centers and channels. ∎

For example, $N=9$ and $h=2$ require seven values at $M=2$ and eight at $M=4$. The extra value follows from probability normalization. The proof allows arbitrary local denominators. It does not establish the same optimum under a denominator cap.

### Distinguishability from Real Samples

For two independently uniform centers $s,r$, the overlap of their single-arm conditional laws relative to uniform is $1+t^2(3\mathbf 1_{s=r}-1)$. Cubing and averaging gives $1+\chi^2(T\Vert U)=1+6t^4+2t^6$. Products multiply this quantity, so Cauchy–Schwarz gives

$$
\operatorname{TV}(T^{\otimes n},U^{\otimes n})\le
\tfrac12\sqrt{(1+6t^4+2t^6)^n-1}.
$$

Distinguishing these two known laws with success at least $2/3$ under equal prior probabilities takes order $t^{-4}=7^{4L}$ independent triples. The bound gives necessity. For sufficiency, test the sample frequency of agreement of the first two detectors. Its means differ by $2t^2/3$, and its variance is at most $1/(4n)$. A midpoint test and Chebyshev's inequality suffice. This concerns two fixed hypotheses. Without a denominator bound, $K(1/(2a+1))$ and $K(2/(2a+1))$ have residues $I$ and $P$ modulo two even as their column distance $2/(3(2a+1))$ tends to zero. With a known reduced denominator bound $H$, two distinct rational entries differ by at least $1/H^2$ by cross multiplication. Entrywise errors strictly below $1/(2H^2)$ therefore permit unique recovery if a compatible table exists.

## IV · Minimum Denominator of a Blocked Channel

Let $Q=7^L$ for any integer $L\ge1$. A competitor is **any** nonnegative column-stochastic three-state channel with odd common denominator $q$. Its cost is the least such $q$. Require the same full residue as $K(1/Q)$ modulo $M$, and TV error at most $\eta$ in every column. There is no requirement that $Q\equiv1\pmod M$ here.

**Candidate IV.** For $0\le\eta\le 2/(3Q)$ the exact minimum is

$$
q_* = \min\{q\in\mathbb N: q\equiv Q\pmod{3M},\quad q\ge(1/Q+3\eta/2)^{-1}\}.
$$

The unique minimizer is $K(1/q_*)$. At the upper endpoint the ordinary minimum is three, achieved by $P$, while $q_*\ge Q/2$.

**Proof.** The target is feasible at $q=Q$, so consider $q\le Q$. Any two off-diagonal entries differ by a multiple of $M/q$ since they have equal residues. Each is within $\eta$ of its target by the singleton event bound. Since $2\eta\le4/(3Q)<M/q$, all six equal some $b/q$. Stochasticity then gives $K(e/q)$ with $e=q-3b$. Its residue implies $e/q\equiv 1/Q\pmod M$, so $e$ is odd. The column TV distance is $2|e/q-1/Q|/3$. Thus $0\le e\le 2q/Q\le2$, forcing $e=1$.

Now $q\equiv Q\pmod M$ and $q\equiv1\equiv Q\pmod3$. Conversely every such $q\le Q$ meeting the lower bound gives a feasible $K(1/q)$. Its common denominator is exactly $q$ since $q-3b=1$. At the upper endpoint $P$ is feasible for the ordinary constraint and denominator one would force deterministic columns, whose distance is at least $4/7$. ∎

At $L=2$ and $\eta=2/147$ the joint minima are 25 at $M=2$ and 49 at $M=16$. This measures the precision of a **single returned table**. Retaining a program that repeats the original step $L$ times uses denominator seven locally. The theorem gives no memory lower bound for such a program. It also supplies no compatible family of embeddings between scales.

## Operational limits and precedents

Relabeling detector outcomes consistently preserves the comparisons. A simultaneous permutation of inputs and outputs transports the channel test. An invertible integral change of coordinates can preserve cut rank while changing the number of erroneous entries. The error budget here depends on the actual detector alphabet.

For a quantum comparison, take the coefficient matrix $I_4/2$ of a maximally entangled pair. Applying a real Walsh unitary $H_4/2$ on one side gives $H_4/4$. The primitive integer matrices have ranks four and one modulo two. Thus no such rank is invariant under all local unitaries. Exact multiqutrit Clifford-cyclotomic gates supply a more restricted example. Their matrices and inverses have entries in $\mathbb Z[1/3,\zeta_{3^j}]$, so they reduce invertibly at primes over two. This fact alone says nothing about a discarded subsystem, a conditional normalization or a particular measurement basis.

A classical implementation illustrates the distinction. Two independent uniform trits $x,y$ have product modulo three with counts $(5,2,2)$. Rejecting $(0,1)$ and $(0,2)$ gives counts $(3,2,2)$ and success probability $7/9$, a unit at two. Adding the accepted product to an input trit realizes the original channel. Unconditional addition instead gives $K(1/3)$. Discarding unsuccessful trials changes the channel.

- [Montúfar, 2013](https://www.kybernetika.cz/content/2013/1/23) studies mixture size for families of distributions. [Jain, Wei, Yao and Zhang, 2014](https://arxiv.org/abs/1405.6015) distinguish multipartite correlation and communication resources. Candidate II charges the cardinality of a classical shared cause.
- [Böcherer and Geiger, 2013](https://arxiv.org/abs/1307.6843) optimize distribution approximation at fixed denominator. Candidate IV minimizes the denominator under a prescribed residue and TV tolerance.
- [Glaudell, Ross, van de Wetering and Yeh, 2024, Theorem 6.3](https://arxiv.org/pdf/2405.08136#page=10) characterize exact multiqutrit synthesis with ancillas. Neither candidate claims a quantum circuit lower bound.

The two proofs use elementary finite arguments. No priority claim or Lean verification is attached. Run `python3 check_physics.py` for independent finite tests of the lower bounds and constructions.
