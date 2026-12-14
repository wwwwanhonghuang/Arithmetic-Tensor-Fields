# Arithmetic Tensor Fields, Composition and the Cost of Preserving Observations

## Foundational problem and scope

**Status.** This is a research brief for an expanded Paper I. The current finite results have their own [proof record](../06/Evidence.csv) and [review](../07/Review.csv). The candidate theorem and consequences below are new to this plan. Their proofs are supplied for review. No priority claim or Lean certification is attached to them.

A builder wants to replace the interior of a diagram by a smaller state space. A second builder will later attach other pieces. Which degrees of freedom must survive for all permitted future readings to agree, and how does the answer change with the precision of an audited coefficient? This question can organize the definition of an arithmetic tensor field, its first representation theorem, its applications and its limitations.

Start with a fixed arithmetic representative of each local tensor, including the choices of bases and the measure for closing each wire. Distinguish the external port visible to a detector from the full interface used by an attachment. A model then specifies the diagrams, permitted changes of representation, dynamics, observations and charges. The field may be fixed. Quantifying over fields needs an ensemble and integration rule. The proposed theory should explain why its arithmetic data are retained by the actual construction. A fitted floating-point tensor alone supplies no canonical residues.

## Construction of the manuscript

1. **From presentations to tensors.** Expand [P00, A1–A4](../02/P00.md) into the grammar of typed ports, orientation, nullary operations, ordered parallel products, contraction, feedback and alternatives. Derive invariance under changes of bound names, reassociation and reordering of finite sums. Separate a repeated invocation with fresh internal variables from two calls tied to the same latent label. Give diagrams of both joins with full assignments listed. This establishes where the Cartesian-product hypothesis of F02 is used.
2. **Arithmetic structure.** Derive change of coefficients, integral basis changes, reduction through powers of a prime and the loss of precision when dividing by a nonunit. Compare an integral map with an integral sum of nonintegral summands. Treat adaptive normalization as a separate observation. When its divisor can vary with a continuation, characterize which transcripts permit an a priori bound on the lost digits.
3. **Realization.** Develop the continuation criterion below. Follow it with two explicit failures of unrestricted extrapolation, one from parallel composition and one from normalization. Distinguish the least number of linear coordinates, the number of positive hidden states, and a network's geometrically weighted wire cost. Each permits different substitutions.
4. **Applications and research programme.** Derive the ternary boundary code and conditional row-transfer result of the [current Paper I](../06/tex/I.tex) in full. Include the sharper 27-label control. Recompute a complete gauge example using histories, matrix contraction and the continuation criterion. Develop controlled links to the other studies as described below.

## Candidate theorem on minimal linear realizations at every precision

Fix a prime $p$, write $R=\mathbb Z_{(p)}$ and $A_k=R/p^kR$ for integer $k\ge1$. Use finitely many sorts $s$, one for each kind of intermediate interface. A finite signature consists of preparations, multilinear operations of specified input sorts and one output sort, and scalar linear readouts. A given realization assigns a finite free $R$-module $V_s$ to each sort. Experiments are all well-typed finite rooted trees built from these symbols and terminated by a readout. Each occurrence of an operation uses the same map. Branches can be chosen independently. A fixed finite closed contraction can be internal to a symbol.

The competitor must reproduce the scalar of every complete tree modulo $p^k$. Its operations may be arbitrary multilinear maps over $A_k$. Charge the number of free coordinates for **each sort**, allowing zero coordinates for an invisible sort. If physical ports must be nonempty, allocate one dummy coordinate in that case. No equations identify a composite sort with the tensor product of its constituents. The model excludes arbitrary feedback between intermediate pieces, copying of an unknown state, and trajectory-dependent division.

Let $U_s\subseteq V_s$ be the span of values of trees of sort $s$ before the final readout. Let $E_s\subseteq V_s^*$ be the span of effects obtained by removing one subtree of sort $s$ from complete experiments, allowing the hole itself as input to a readout. Use **all** complete one-hole contexts of the signature, regardless of the choice of a particular tree to insert. Form the pairing

$$
H_s:E_s\times U_s\longrightarrow R,\qquad (e,u)\longmapsto e(u).
$$

Both modules are finite free because $R$ is a principal ideal domain and their ambient modules are finite free. In module bases, let the nonzero Smith factors of this pairing be $p^{a_{s,i}}$, with unit factors absorbed in the bases.

**Claim.** The componentwise least free dimensions are attained simultaneously and equal

$$
d_s(k)=\#\{i:a_{s,i}<k\}.
$$

The computation can use one integral set of operation tables with a prescribed deletion of coordinates at each precision.

**Proof of necessity.** Every basis element above is a finite linear combination of actual trees or contexts. Evaluate these same formal combinations in a competitor. Since it agrees on every completed tree, the matrix of $H_s$ reduced modulo $p^k$ factors through the competitor's free coordinates at $s$. Its image is a quotient of a submodule of $A_k^d$ for competitor dimension $d$. Any such submodule is generated by at most $d$ elements. Indeed, lift it by inverse image into $R^d$, take a basis there and reduce. On the other hand the Smith image is a direct sum of the nonzero ideals $p^{a_{s,i}}A_k$. Its quotient by multiplication by $p$ has dimension $d_s(k)$ over $\mathbb F_p$. This proves $d\ge d_s(k)$. Merely reducing the original matrix modulo $p$ would miss the nonunit summands.

**Proof of sufficiency.** In $U_s$ identify two values if all effects in $E_s$ give the same answer modulo $p^k$. This relation respects every constructor. Fix all its other arguments at reachable trees. Composing any output effect with this partially filled constructor gives an input context. The statement extends to spans by multilinearity. Replace the arguments one at a time to obtain simultaneous substitution. Each constructor therefore acts on the quotients, which are the pairing images just computed.

In the Smith basis of $U_s$, coordinates with $a_{s,i}\ge k$ and zero columns represent the zero class. Keep the other coordinates as a free cover of the quotient. Feed a retained basis vector to each input, evaluate the original operation in the reachable bases and keep the retained output coordinates. These integral coefficients, reduced modulo $p^k$, define multilinear maps on the smaller free modules. Apply the same prescription to preparations and readouts. At every node the result projects to the required class by the substitution argument. Induction up the tree proves all readings correct. The free covers can carry redundant scalar representatives of a class. The construction only claims minimal dimension and correctness of observations.

**Compatibility across precisions.** The quotient classes reduce naturally, but deleting coordinates in the free covers need not intertwine the operations. Take two basis preparations with readouts $p e_1^*$ and $p^2 e_2^*$ and one operation $T(e_2)=p e_1$, $T(e_1)=0$. Composing with $T$ adds no new effects outside their span. At precision three both coordinates survive. At precision two only the first survives. Deleting after applying $T$ to $e_2$ gives a nonzero $p e_1$ modulo $p^2$. Deleting first gives zero. All permitted readouts still agree at that precision. Minimum free covers can also fail uniqueness. At precision two the pairs (preparation, readout) equal to $(1,p)$ and $(p,1)$ give the same single scalar but admit no invertible linear change of coordinates between them.

**Finite certification.** Close the preparation spans under constructors. Once those spans stabilize, start from readouts and close the effect spans under partial evaluation using bases of the reachable siblings. Both algorithms terminate by the ascending chain condition. An implementation should certify spanning by recording finite expressions for generators and checking closure. Equality of successive rational ranks is an insufficient stopping rule, since $pR\subsetneq R$ has equal rational ranks.

## Parallel composition and an explicit failure of multiplicativity

For two independent interfaces with all product preparations and effects and their spans, the pairing is a Kronecker product. Smith basis changes tensor together, so the valuations are all pairwise sums. Consequently the polynomial $P_s(z)=\sum_i z^{a_{s,i}}$ multiplies on these products. The dimension is the sum of coefficients of degrees below $k$. This is a statement about an independently compressible **joint interface**. A coherent strong monoidal realization would also require compatible tensor-product isomorphisms on its free modules and would therefore have multiplicative dimensions.

Consider two basis preparations and the two readouts $e_0^*,p e_1^*$. Their pairing is $\operatorname{diag}(1,p)$. At $k=2$ one interface needs two coordinates. Its independent square has valuations $0,1,1,2$ and needs three. Requiring a tensor product of the two minimal free modules would supply four. Now also permit a closing test with value $\mathbf 1_{i=j}$ on a pair of basis preparations. Its row $(1,0,0,1)$ exposes the formerly invisible fourth coordinate by subtraction of the first row. The minimum becomes four. Thus a representation minimizing each grouped interface separately can fail to preserve additional gluings.

Concretely, let the sole binary constructor join two single interfaces into a new joint sort with no outgoing operations except the four product readouts. Before adding the equality test, its compressed table sends $(x,y)$ to $(x_0y_0,x_0y_1,x_1y_0)$. On an output $v$ the four readings are $v_0,pv_1,pv_2,0$ modulo $p^2$. After adding the test, an optimal realization keeps the full tensor product and evaluates equality by the sum of the diagonal coordinates.

A new joint test can change a smaller sort too. Plugging the second basis preparation into the sibling slot in the equality test recovers $e_1^*$ on the first input. The single-interface dimension stays two at $k=2$ but rises from one to two at $k=1$.

Division supplies a second control. Two numerators $0$ and $p^k$ agree at precision $k$. Dividing both by the same $p$ produces values distinct at that precision. The observation rule, including its required guard digits, belongs in the specification of permitted contexts.

For $n$ independent copies suppose the least valuation is zero and $k_n/n\to\alpha\ge0$ with $k_n\ge1$. The resulting exponential rate of dimension is

$$
\lim_{n\to\infty} n^{-1}\log_2 d_{s^{\otimes n}}(k_n)
=\max_{q:\,\sum_i q_i a_{s,i}\le\alpha} H_2(q),
$$

where $q$ is a probability distribution on the individual factors and $H_2$ is Shannon entropy in bits. Count strings of factors whose total valuation is below $k_n$. Group by empirical frequencies. There are polynomially many groups and each has size $2^{nH_2(q)+O(\log n)}$ by multinomial counting. Compactness yields the upper bound. For $\alpha>0$ mix an optimizer slightly toward one zero-cost symbol before rounding frequencies. For $\alpha=0$ all words on the zero-cost symbols already qualify. This handles the strict cutoff.

## Applications and prior work

- **Field and detector models.** Use basis preparations, the unary operation $K(t)=P+t(I-P)$ with $P_{ij}=1/3$ on three states, and readouts $e_i^*K(t)$. Every experiment transmits at least once. The reachable span is full. The rows of $K(t)$ generate the effect span since later powers give linear combinations of those rows. Over $\mathbb Z_{(2)}$ the projector splits off one constant coordinate, leaving two contrast coordinates multiplied by $t$. The minimum is three at every precision for $t=1/7$. For $t=2/7$ it rises from one at parity to three at two bits. Allowing immediate readout restores three at parity. These linear dimensions do not guarantee stochastic realization. Study when positivity and calibrated operations lift a compressed representation to an admissible physical device.
- **Gauge boundaries and language.** For the flat binary indicator, the first dimension across a specified matrix cut is its field rank with unrestricted basis tests. Additional digits use the original weighted sum in that basis. For the ordered grammar in IX the diagonal word table across a single cut has polynomial $(1+z)^n$, recovering the visible binomial sum. Its three-site network charge requires the separate slice argument. Investigate which simultaneous real and modular bounds survive height constraints.
- **Prior results and tests of originality.** [Aristote and Petrişan, §§2–3](https://doi.org/10.1007/978-3-032-22730-0_2) treat tree minimization in monoidal categories and weights over principal ideal domains. [Van Heerdt et al.](https://arxiv.org/abs/1911.04404) treat weighted words over such domains. [Renner et al., *Low-rank parity-check codes over Galois rings*](https://pmc.ncbi.nlm.nih.gov/articles/PMC7870781/) develop finite-ring module tools including Smith form and rank profiles. The proposed contribution to examine is the combination of a common integral presentation, simultaneous minima for typed tree contexts at every residue precision, and the cost of admitting new gluings. The manuscript should compare this precisely with prior minimization and ring theory before making any claim of novelty.

[Aristote and Petrişan, Remark 25 and Theorem 26](https://etaps.org/files/2026/fossacs-2026.pdf#page=49) include the context-image construction in modules. That prior construction supplies the conceptual starting point here. Proposition 5 deals specifically with principal ideal domains. At $k>1$ the residue ring has zero divisors. The number of free coordinates in a cover, the module itself and a particular lifted transition table must be distinguished.
