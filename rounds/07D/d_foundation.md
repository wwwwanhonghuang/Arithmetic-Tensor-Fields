# State Costs Under a Change of Observation

**Papers I and III, entries B01–B06.** The same device can be asked to return a completed answer, hand over a state for another calculation, or close its transition into a ring. Each request exposes different parts of the device. The most informative test of the proposed framework keeps the mechanism fixed and changes one request. A calculation below does this with a single positive stochastic matrix. An affine change of the recorded score changes the minimum dimension when the candidate must itself produce the new score.

## Contexts, Modules and Free Implementations

A tree test with one hole evaluates a partial state against the rest of an experiment. For each sort, columns indexed by trees and rows indexed by tests form the observation matrix. The column span is intrinsic to the answers. Aristote and Petrişan, [Learning Bottom-Up Tree Automata Valued in Monoidal Categories](https://link.springer.com/chapter/10.1007/978-3-032-22730-0_2), Remark 25 and Theorem 26, already give a categorical construction that equips the minimal context object with tree operations. Modules satisfy their compatibility condition. Their Proposition 5 deals separately with weighted automata over principal ideal domains. These results should appear before the ATF state construction.

Two distinct costs deserve explicit names. A realization can use an abstract module, or it can store a vector in a free module. Counting a minimum generating set has a long history in systems over rings. Rouchaleau and Sontag, [On the Existence of Minimal Realizations of Linear Dynamical Systems over Noetherian Integral Domains](https://sontaglab.org/FTPDIR/rouchaleau_sontag_minimal_realizations_noetherian_domains_jcss_1979.pdf), p. 66, use that count in their definition of dimension for systems over integral domains. At precision $k>1$ the ring $A_k=\mathbb Z/p^k\mathbb Z$ has zero divisors. A submodule of $A_k^d$ still needs at most $d$ generators. Indeed, lift its inverse image to $\mathbb Z_{(p)}^d$ and reduce a basis. The hypotheses matter because a free coordinate can have an image with a nonzero annihilator.

For B01, suppose the integral pairing of reachable states and effects has nonzero Smith factors $p^{a_i}$ up to units. The observation module at precision $k$ has cyclic summands of lengths $k-a_i$ for $a_i<k$. Any reachable span in a competing device surjects onto this module. The generator bound then forces at least one coordinate for each surviving factor. Conversely, use a free cover and lift the value of each operation on each tuple of basis inputs. Independence of the children allows multilinear extension. Extra identities among the lifted operations would require separate checks. This argument uses standard module theory. The manuscript should present the explicit cost formula and its assumptions together.

Two controls prevent overreading this result. The pairing $[p]$ has image zero at precision one and image isomorphic to $A_1$ at precision two. Tensoring the second image down to $A_1$ leaves it nonzero. Recomputing the image and reducing the old image thus give different answers. Compare the conditions on localization of torsion-free modules in Aristote and colleagues, [Learning Weighted Automata over Number Rings, Concretely and Categorically](https://arxiv.org/pdf/2504.16596), Lemma 13 and Proposition 15. Also, a unary identity transition with constant output $p$ over $A_2$ can use the preparation and readout pairs $(1,p)$ or $(p,1)$. Both have minimal width one. No unit takes the first preparation to the second. Canonicality of the observation object leaves room for inequivalent minimum-width devices.

## Comparison at Two Precisions

Ésik and Maletti, [Simulations of Weighted Tree Automata](https://www.informatik.uni-leipzig.de/~maletti/pub/esimal10b.pdf), Theorems 9 and 11 and Corollary 12, give a common simulation construction over a shared coefficient system. Their proof closes a set of paired evaluations under the operations. B02 uses this idea with additional bookkeeping. The low coordinates carry the high scalar action through reduction, while the high readout retains its original precision. A free cover of the paired span needs at most the sum of the two widths. Its low projection reaches exactly the span of low runs. Reducing both machines at the start would lose the obligation to implement the high answers.

B03 is the sharper candidate for independent comparison. With $a\ge1$, $r\ge2$, low precision $a+1$ and high precision at least $a+2$, the cyclic example proposes the two minimal low/high pairs $(r,r)$ and $(1,r+1)$. The costly requirement is a map that intertwines every operation on every input. If the binary join is removed, the map $x\mapsto p^a x_1$ can transfer to a scalar device without being onto. With the join, a preparation divisible by $p$ would make every binary tree of $a+1$ leaves vanish at low precision, contradicting the required output. This forces a primitive comparison row even without surjectivity.

Paper I should retain both controls. One shows that an optimal free implementation need not be unique. The other shows exactly where a binary operation enters a lower bound. The construction and several obstruction steps pass Lean. The deductions from arbitrary competing matrices to the stable row module and the final dimension bound remain written arguments.

## The Same Transition on an Interval and a Circle

Gustafson, Im, Kaldawy, Khovanov and Lihn, [Automata and One-Dimensional TQFTs with Defects](https://arxiv.org/pdf/2301.00700), §2.2, pp. 8–10, Figure 2.2.6 and Proposition 2.5, supply a direct antecedent. A defect acts by an endomorphism on a finite projective module. A vector and covector prepare and evaluate an interval. A decorated circle evaluates a trace. Specialize to one defect and a free module to get the observations in B04,

$$
 f_j=\ell T^j v\quad(j\ge0),\qquad z_j=\operatorname{tr}(T^j)\quad(j\ge1).
$$

The ATF experiment deliberately withholds the undecorated circle, which would give the width modulo $p^k$. Minimizing free width with this reduced record is the question to emphasize.

For $P(X)=\det(I-XT)$ the identity $\sum_{j\ge1}z_jX^j=-XP'/P$ holds over a commutative ring. Campbell and colleagues, [K-Theory of Endomorphisms, the TR-Trace, and Zeta Functions](https://link.springer.com/article/10.1007/s44007-025-00154-0), Lemma 9.7, express the iterated traces through this logarithmic derivative. The open part also has a substantial precedent. Kuijper and Pinto, [An Iterative Algorithm for Parametrization of Shortest Length Shift Registers over Finite Rings](https://arxiv.org/pdf/1201.5921), Algorithm 4.8 and Theorem 4.12, parameterize shortest feedback polynomials for a finite sequence modulo a prime power. Here one polynomial must satisfy both the open recurrence and the trace identity. If the source has width $D$, the candidate width $d$ gives windows $d\le j<d+D$ for the open residual and $1\le j\le d+D$ for the trace residual. The initial derivative terms matter even when the later trace residuals vanish. The Lean result on windows assumes source recurrences. The matrix identities connecting those recurrences to the common companion are separate steps.

Anni, Ghitza and Medvedovsky, [Elementary Symmetric Functions and Deep Power-Sum Congruences](https://pure.mpg.de/rest/items/item_3589963_3/component/file_3589964/content), Theorem A, compare equal-rank $p$-adic modules via congruences at depth $1+\nu_p(j)$ for powers through their common rank. This differs from a fixed precision at every positive length with variable width. Boyle and Handelman, [The Spectra of Nonnegative Matrices via Symbolic Dynamics](https://math.umd.edu/~mboyle/papers/BHAnnals1991.pdf), §0, study nonzero spectra of primitive matrices and relate them to power traces. Prescribing the nonzero spectrum leaves zero eigenvalues unpriced. B05 and B06 charge each free coordinate and allow modular equivalence. These distinctions should accompany the statements of the minima.

## A Readout Change With Fixed Loop Data

**Written deduction conditional on B04–B06.** Let $p$ be odd, $N$ even and prime to $p$, $K\ge2$, and $q=p^K$. Use the B05 source of width $D=1+Nq$. Its unmixed transition has one absorbing state, $q-1$ ordinary cycles of length $N$ and one cycle that advances with probability $1/(1+p)$ and otherwise goes to the absorbing state. Mix it with the uniform matrix $J_D$ to obtain $T=\delta T_0+(1-\delta)J_D$, where $\delta=1/(1+bq)$ for a positive integer $b$.

Prepare the first site of one ordinary cycle. Let $u$ alternate $+1,-1$ around that cycle and vanish elsewhere. It has sum zero and $uT_0=-u$. The constant, signed and event rows $\mathbf1^\top,u,(\mathbf1^\top+u)/2$ give the respective scores $1,f_j=(-\delta)^j,g_j=(1+f_j)/2$. Every entry of the event row is a probability. Require the candidate to produce the specified scalar internally. A free external conversion between scores would change the cost model.

For $2\le k\le K$, write $M=p^k$. The unrestricted minimum for the signed score together with the loops is $1+(N-1)M$. For the event with the same loops it is $1+NM$. At $k=1$ both minima are $1+p$. For $k>K$ both equal $D$.

**First digit.** All positive loop values are one. Thus $(P/(1-X))'=0$ over $\mathbb F_p$. The power series $P/(1-X)$ has support on multiples of $p$. Its coefficients are eventually constant because $P$ is a polynomial, so the series terminates and $P=(1-X)S(X^p)$. A geometric score $\lambda^j$ with unit $\lambda$ requires $P(\lambda^{-1})=0$ by the open recurrence. The signed score forces $P(-1)=0$. For the event, two consecutive residuals force both $P(-1)=0$ and $P(1)=0$ since two is invertible. Therefore $\deg S\ge1$, and $(1-X)(1+X)^p$ attains the bound.

**Intermediate digits.** The signed score still has ratio $-1$ modulo $M$. The B06 loop optimum is attained by

$$
 P=(1-aX^N)(1+X+\cdots+X^{N-1})^{M-1},\qquad a=(1+p)^{-N}.
$$

Even $N$ supplies the factor $1+X$. Hence the same companion can reproduce the signed score. The event again forces $P(1)=0$, so B05 gives the larger lower bound. The source with $M$ cycles attains it, since omitted cycles contribute a multiple of $M$ and $\delta\equiv1\bmod M$.

**Higher digits.** The B06 loop lower bound already forces width $D$. In detail, for source determinant $P_0$, equality of traces implies $(P/P_0)'=0$ modulo $p^k$. Reducing the ratio modulo $p$ leaves support on multiples of $p^k$. Multiplying by $P_0^{p^k}$ shows that the polynomial $P P_0^{p^k-1}$ modulo $p$ has root multiplicities divisible by $p^k$. The source reduces to $(1-X)(1-X^N)^q$. Its multiplicities $q$ and $q+1$ are smaller than $p^k$, so none can decrease. The original source attains the bound for all three rows.

**Stochastic competitors.** Conservation supplies the constant row at no extra cost for a preparation of total mass one. Both scores therefore cost the event minimum in this class. At the first digit a strictly positive witness is $-\delta I+(1+\delta)J_{p+1}$, since $\delta<1/p$. Its constant eigenvalue is one and its other $p$ eigenvalues are $-\delta$. A difference of two coordinate rows with preparation on the positive coordinate gives the signed score. Averaging that row with the constant row gives the event.

**Finite control.** For $(p,N,K)=(3,2,2)$ the minima at $k=1,2,3$ are $(1,10,19)$ for loops alone, $(1,19,19)$ with the constant, $(4,10,19)$ with the signed score and $(4,19,19)$ with the event. The companion script tests every candidate width through 19 here, checks the threshold and its predecessor in two larger examples and verifies positive witnesses. The signed and event scores are interconvertible if an external affine transformation is permitted. Their cost difference concerns which operations the device itself must perform.

**An experimental control.** Keep $K=k=2$ and ask who is responsible for the affine transformation. The first two width columns charge the device for the entire readout. The last two require that its transition conserve mass and be nonnegative. Every column includes the same loop tests for that row.

| $(p,N)$ | Signed | Event | Stochastic signed | Stochastic event |
| --- | ---: | ---: | ---: | ---: |
| $(3,2)$ | 10 | 19 | 19 | 19 |
| $(3,4)$ | 28 | 37 | 37 | 37 |
| $(5,2)$ | 26 | 51 | 51 | 51 |

The first two rows add the same number of coordinates when the event is requested, despite the increase in cycle length. In this range subtracting the two formulas leaves $p^k$, independent of $N$. Hence the extra allocation can be identified experimentally by varying the cycle length at fixed arithmetic precision. Observing the two real-valued scores alone would miss the distinction in implementation.

## Search Limits

This review targeted module minimization, common simulations, finite-ring recurrence synthesis, decorated intervals and circles, determinant identities and nonnegative spectral realization. The cited results establish close antecedents. It remains possible that work on compatible realizations or modular inverse spectral problems contains equivalent optimization theorems under other terminology. Priority of the cyclic tradeoff, the exact stochastic family and the readout comparison remains unestablished.
