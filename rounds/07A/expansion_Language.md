# IX · Arithmetic Tensor Fields for Formal and Computational Language

## The central problem

A parser may represent a fragment once and use it in many derivations. Which features of the fragment must the parser preserve so that every admissible continuation and interpreter produces the required answer? If a user also accepts a small real error, how much smaller can the representation become? The central distinction in the proposed paper is between compressing a fixed array of observations and compiling a single device that works throughout a recursive grammar.

The reviewed nine-page study gives one solvable instance. Its three ordered registers emit the same word. Derivation counts, the arithmetic obstruction for slices and the passage from wires to slices have formal components. The sharp projection inequality, finite optimum, large-depth rate and translation of histories into strings have written proofs. These should remain a complete worked case. The two extensions below are candidate arguments for independent review and formalization. The small tests are exact finite calculations. Priority is open.

## Three connections to Huang’s earlier proposal

[Huang, *Towards Group Field-Theoretical Linguistics*](https://philarchive.org/rec/HUATGF), [§3.3, Eq. (22)](https://philarchive.org/archive/HUATGF#page=19), generates syntactic structures by creation operators in a symmetric space. The untagged commuting modes for two tokens identify the histories producing 01 and 10. A useful translation attaches ordered ports to a rule vertex and keeps a frontier of unfilled slots. For the binary constructor $b(x,y)$ preserve the two port names at every gluing. A permutation of vertex identifiers must preserve the output, whereas exchanging the two child ports can alter it. A serialization theorem should state the additional data that let a reader recover an ordered tree, including arity, rule identity and boundary order. For shared subderivations the accounting must specify whether two uses share a latent choice or draw it twice. A subproblem with two alternatives then contributes two or four histories, respectively.

[Section 3.4, Eq. (23)](https://philarchive.org/archive/HUATGF#page=20) allows the interpreter to differ from the generating system. Define separate observables on the same histories. The familiar marks on the word 101 give two even and two odd histories. Erasing the marks but retaining distinct rule identities gives four even histories. Both systems have identical total tables at every length. This is an identification problem across marking conventions. A fixed convention permits reconstruction in this example. To model the quadratic readout in Eq. (23), record an amplitude vector $x$, a bilinear observable $B$, and any normalizing divisor. The value $x^* Bx$ can be evaluated on the doubled state $\bar x\otimes x$. Rational examples allow exact tests of when division loses digits. A count of derivations alone gives no choice of inner product, coefficients or linguistic meanings.

[Section 5.1](https://philarchive.org/archive/HUATGF#page=47) motivates mutual recursion through a Dyson–Schwinger hierarchy. Start instead with a precise correspondence to be proved for a restricted family. Give each vertex a degree of one and write the tree series for a leaf of weight one and an ordered binary constructor as $F=z+z F^2$. Decomposition at the root establishes this identity, and the positive degree determines each coefficient from smaller degrees. At degree five the two ordered three-leaf trees contribute two. Forgetting order identifies them, and a parity test distinguishes the conventions. A correspondence with field diagrams would require matching graph classes, contractions, external marks, symmetries and weights degree by degree. The real zero-radius example in Paper V warns against inferring analytic convergence from a formal recurrence. A claim of contraction needs an explicit norm, invariant domain and strict bound for that operator.

## Candidate IX-C · A reusable tree representation

Use the same all-context tests as Paper I on a finite ranked alphabet of ordered constructors. Here we can start directly from finite generation at the requested precision without assuming a common integral realization at all precisions. Work with a series $f(t)$ of integer multiplicities on finite trees, allowing a zero value for an impossible tree. A context $c$ is a tree with one distinguished hole, including the empty context. Inserting $t$ gives $c[t]$. For $k\ge1$ set $R=\mathbb Z/2^k\mathbb Z$ and define

$$
 h_t(c)=f(c[t])\bmod 2^k,\qquad
 M=\operatorname{span}_R\{h_t:t\text{ a tree}\}\subseteq R^{\text{contexts}}.
$$

For finitely generated $M$, the proposed minimum dimension of a reusable bottom-up multilinear realization over $R$ is

$$
 b=\dim_{\mathbb F_2}(M/2M).
$$

A state lies in $R^b$. Each constructor acts by a fixed map linear in each child state, and a fixed linear functional reads the root. Allow dimension zero for the zero series. The same minimum should hold for rational devices that return odd-denominator outputs congruent to $f$ for every complete tree, even with unrestricted internal denominators. This statement concerns arithmetic agreement alone.

**Reasoning.** A linear relation among columns survives insertion into any one child slot with all other children fixed. Indeed every resulting test is already a one-hole context. Successive descent in each argument therefore defines multilinear operations on $M$. Lift a basis of $M/2M$ to generators of $M$ by iterating $M=L+2M$ to $M=L+2^k M=L$, where $L$ spans the lifts. For each constructor, select preimages in $R^b$ of its values on tuples of generators and extend multilinearly. Induction on trees verifies correctness after mapping the states to $M$. Evaluation at the empty context supplies the readout. Integer representatives of the transition coefficients give a rational implementation.

Conversely the reachable states of a dimension-$d$ residue realization span a submodule of $R^d$ generated by at most $d$ elements. Projection onto one coordinate gives a principal ideal. Lift one generator and induct on the kernel inside the remaining coordinates. Context evaluation maps this reachable submodule onto $M$. For a rational device, all its unreduced observation columns belong to $\mathbb Z_{(2)}^{\text{contexts}}$ and their rational span has dimension at most $d$ by cutting at the hole. Select at most $d$ context coordinates making projection injective on that span. The odd-denominator module generated by the original columns now embeds in a free module of rank at most $d$. The same principal-ideal argument and reduction onto $M$ give $b\le d$.

Two controls delimit the result. The sole column $[2]$ modulo four generates a module requiring one generator although its entrywise parity is zero. Also consider unary chains with counts $4,2,1,0,0,\ldots$ by depth. The two-by-two block with entries $f(i+j)$ for $0\le i,j<2$ is an outer product. Extending both ranges to $0,1,2$ produces determinant $-1$. All subsequent rows and columns vanish. Every modulus therefore requires exactly three coordinates for full reuse, although one suffices on the smaller observation window.

## Candidate IX-D · Real error at a fixed interface

Take any finite integer observation block $H$. Allow a single rational factorization $Z=AB$ of inner dimension at most $r$, with arbitrary coefficient heights and $Z-H\in 2^k\mathbb Z_{(2)}$ entrywise. Let $b_k$ count the nonzero Smith factors of $H$ with valuation below $k$, and let $\sigma_i$ be the singular values in decreasing order. A proposed exact infimum is

$$
 \inf_Z\|H-Z\|_F^2=
 \begin{cases}
 +\infty & r<b_k,\\
 \sum_{i>r}\sigma_i^2 & r\ge b_k.
 \end{cases}
$$

Apply integral unimodular changes to expose Smith form in the arithmetic test. Divide each row of the visible principal minor by its diagonal factor. The result reduces to the identity modulo two, forcing rank at least $b_k$. Conversely keep the visible Smith terms and undo the changes, obtaining an integer product with the required residues. Pad to $r$ coordinates. Perform the real singular-value truncation in the **original** coordinates, since the Smith changes need not preserve Euclidean distances. Pair each real factor entry $a$ with its integer counterpart $u$. For odd positive $q$, take an integer numerator nearest to $qa$ in the class $qu$ modulo $2^k$. The resulting fraction differs from $a$ by at most $2^{k-1}/q$ and has the prescribed residue. The products converge to the real truncation. The [Eckart–Young theorem](https://doi.org/10.1007/BF02288367) supplies the converse bound.

At a strict singular-value gap the real best approximation is unique. Attainment then requires that matrix to be rational and congruent. At ties check the entire minimizing family. For $k=r=1$, the matrix with rows $(3,1),(1,3)$ has best product $2J$, where $J$ is the all-ones matrix. Parity excludes this product. The admissible products $(2+1/q)J$ for odd $q$ give squared error $4+4/q^2$. For a contrasting case the rows $(11,2),(2,14)$ give the decomposition $3uu^\top+2vv^\top$ with $u=(1,2)^\top$, $v=(-2,1)^\top$. Orthogonality gives singular values 15 and 10. Keeping the first term meets parity and attains squared error 100. Both blocks can be generated by two nullary symbols and two unary contexts, with entry multiplicities assigned to their four combinations. A finite factorization need not respect repeated occurrences of the same tree or admit consistent extensions to larger contexts.

## Reuse and real loss on a finite set

**Corollary for review.** Fix a finite set $F$ of complete trees and a continuous real-valued loss on their score vector. Above or at the threshold $r=b$ of IX-C, the infimum of this loss over rational $r$-coordinate reusable devices satisfying the congruences on **all** trees equals the infimum over unconstrained real $r$-coordinate devices of the same signature. Below the threshold the admissible family is empty. This assumes unconstrained multilinear tables and unbounded heights.

Indeed pad a residue realization with zero coordinates. For any real candidate, approximate each leaf, constructor and readout coefficient by an odd-denominator fraction in the prescribed residue class as in IX-D. Every tree then has the prescribed residue by induction. Each fixed tree score is polynomial in finitely many entries. Thus all scores on $F$ converge jointly, and continuity gives the upper bound. Every rational device is a real device, yielding the lower bound. This argument allows arbitrary depths for congruence. It supplies no uniform real approximation at unbounded depth, and no singular-value formula for the optimum of the recursive problem.

For a concrete failure of uniformity, let the target residues be the constant one modulo two on a unary chain. Set the leaf and readout to one. The multiplier $1+2/q$ for odd $q$ preserves every residue and converges to the real multiplier one on each fixed depth. At depth $q$ the gap is at least two by the binomial expansion. Separately, fixing the real target multiplier to zero permits a sequence of odd reciprocal multipliers converging uniformly on positive depths. The depth behavior depends on the real dynamics.

## Computational programme and limits

Compare the field case with [Kiefer, Marusic and Worrell, Theorem 1](https://archive.model.in.tum.de/um/bibdb/kiefer/15KMW-FOSSACS.pdf#page=4). Check the ring extension against existing realization theory before assessing originality. Use [Goodman’s semiring parsing](https://aclanthology.org/J99-4004/) and [Chiang and Riley’s factor graph grammars](https://arxiv.org/abs/2010.12048) as computational baselines. The synchronous three-output case also needs comparison with [multiple context-free grammars](https://doi.org/10.1016/0304-3975(91)90374-B).

Build an exact tree enumerator and a shared parse forest evaluator. Compare every count, marked polynomial and residue on short fixtures. Vary branching, rule ambiguity, sharing and hole depth independently. Track memory in bits, largest denominator, runtime, reconstruction error and failures on deeper contexts. Supply complete transition tables, negative controls, executable tests and proof-to-code mappings in appendices. The combination of real accuracy, bounded storage and reusable constructors remains an open optimization.

For a second application, consider “I saw the student with a telescope.” In a controlled grammar allow exactly two analyses, attaching the final phrase to the noun or to the verb. Mark the verb attachment with $z$. The unconstrained polynomial $1+z$ has total zero modulo two despite each attachment occurring once. A downstream query that requires a verb attachment must recover one. Test a parse forest cache with three interfaces storing total residues, per-attachment residues, or exact integers. At fixed memory, record failures to preserve each interpreter’s answer when multiple ambiguous clauses are nested. Keep a separate Boolean channel for membership. A corpus study would additionally require independently specified annotation, interpreter tasks and held-out structures. No claim about how people learn language follows from matrix approximation alone.

**Attribution.** The context-image module and induced operations use [Aristote and Petrişan, Remark 25 and Theorem 26](https://doi.org/10.1007/978-3-032-22730-0_2). Compare the rational argument with [localization for word automata, Proposition 15](https://arxiv.org/pdf/2504.16596#page=8). The residue inner-rank count in IX-D is established in [Huang, Lv and Wang, Lemmas 2.1–2.2](https://arxiv.org/pdf/1705.04610#page=3). The remaining questions concern the rational output constraint, simultaneous tests, height budgets and reuse. No priority claim attaches to the separate algebraic ingredients.
