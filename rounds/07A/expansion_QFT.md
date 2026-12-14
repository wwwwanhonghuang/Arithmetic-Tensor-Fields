# Paper V · Arithmetic Tensor Fields, Group Field Theory and Quantum Spacetime

## Scientific purpose and existing evidence

A field theory assigns amplitudes to boundary configurations by summing histories. A physical interpretation also specifies how preparations, measurements and subsequent interactions access those amplitudes. The proposed foundation asks which descriptions remain equivalent when a boundary can carry coherent superpositions and the same operation can be repeated at a finer resolution. Two independent choices matter here. The observer can enlarge the set of probes, and the theorist can require agreement in several coefficient systems. These changes need separate tests.

[Paper V, §§2–6](https://github.com/wwwwanhonghuang/Arithmetic-Tensor-Fields/blob/1102d1e54f5be37d7f55c1a3517b8aa28694268d/rounds/06/tex/V.tex) fixes four colors, a ternary group, a translation projection, a tetrahedral vertex, a Gaussian covariance and two ordered external marks. The vertex couples six shared variables. Wick contractions generate stranded diagrams. In the corresponding two-complex, propagators are edges and closed strands trace faces. The length of an open strand counts propagators along a route. Assigning that count a metric interpretation would require a calibration.

The existing manuscript derives the counting weights, rank nine after parity reduction and a congruence modulo sixteen for every fully normalized connected order. It also treats an order sum normalized after evaluation at an even rational coupling. Its compatible arithmetic readings coexist with a zero radius of convergence for the ordinary scalar power series. [Paper VI](https://github.com/wwwwanhonghuang/Arithmetic-Tensor-Fields/blob/1102d1e54f5be37d7f55c1a3517b8aa28694268d/rounds/06/tex/VI.tex) prices a different operation in precision, replacing a selected line by a chain and summing the intermediate labels. The [Round 7 review](https://github.com/wwwwanhonghuang/Arithmetic-Tensor-Fields/blob/1102d1e54f5be37d7f55c1a3517b8aa28694268d/rounds/07/r7graphs.md) separates these quantifiers. A central missing step is to identify which quantum operations, if any, are selected by the boundary data.

## Vertex cost before propagation

The [single-vertex calculation](geometry.md) identifies the unprojected interaction with the complete graph tensor. The projected interaction has ordinary and asymptotic complex rank 27. A separate candidate argument makes the binary ordinary cost strictly larger at every finite power while preserving the limiting rate. The proof depends on the grouping by color. Neither result determines the two-point function or its quantum interpretation.

## A proposed theorem on coherent boundary tests

The following derivation is a new candidate for review. It has no Lean certificate in the earlier inventory. Its quantum realization is a further modeling choice. A Euclidean covariance by itself supplies no unique time evolution.

### Gauge quotient

Write $X=\mathbb F_3^3$, $H=X/\langle(1,1,1)\rangle$ and represent each class by $h=(x_1-x_3,x_2-x_3)$. The isometry from $\mathbb C^H$ to the invariant subspace of $\mathbb C^X$ sends a label to the uniform unit vector on the corresponding three-element orbit. For the bare covariance $C=PK^{\otimes3}$ with $K=(I+2J)/7$ and $J$ the all-ones matrix, the quotient matrix is convolution by the probability law

$$
p(h)=3C[(h_1,h_2,0),000]=\frac1{343}
\begin{cases}
43 & h=(0,0),\\
38 & \text{exactly two of }h_1,h_2,0\text{ coincide},\\
36 & h=(1,2)\text{ or }(2,1).
\end{cases}
$$

Indeed the input and output orbit sums give nine equal matrix entries divided by three from the two unit vectors. Summing the products of the local numerators $3,2,2$ over the three shifts gives $27+8+8$, $18+12+8$ and $12+12+12$ in the three cases. The normalization is $43+6\cdot38+2\cdot36=343$. Since $C$ vanishes on the orthogonal complement and is constant on orbit pairs, $p^{*m}(h)=3C^m[(h_1,h_2,0),000]$ for $m\ge1$. The factor three is a unit for the binary precision test.

### Three compatible quantum devices

Take the nine-dimensional Hilbert space with position basis $|x\rangle$, $x\in H$. Put $U_h|x\rangle=|x+h\rangle$, $\omega=\exp(2\pi i/3)$ and $Z|x\rangle=\omega^{x_1+x_2}|x\rangle$. The phase is well defined because $x_1+x_2$ in quotient coordinates is the sum of the three original coordinates modulo three. Let $D$ erase off-diagonal entries in the position basis. Consider

$$
Q(\rho)=\sum_h p(h)U_h\rho U_h^\dagger,\qquad
M=Q\circ D,\qquad \Psi(\rho)=ZQ(\rho)Z^\dagger .
$$

All three maps are completely positive and trace preserving by their unitary or projective constructions. The second device measures position and prepares a random shifted label. Every position-basis preparation and readout gives the transition $p(y-x)$, including after any number of steps with $p$ replaced by its convolution power. Intermediate position measurements also give identical joint path probabilities. The phase device preserves this equivalence even though off-diagonal matrix units carry a nontrivial factor.

**Candidate proposition.** Use the diamond norm with maximum channel distance two. For every $m\ge1$,

$$
\|Q^m-M^m\|_\diamond=16/9,\qquad
\|\Psi^m-Q^m\|_\diamond=
\begin{cases}0&3\mid m,\\2&3\nmid m.\end{cases}
$$

**Proof.** Dephasing commutes with shifts and is idempotent, so $M^m=Q^mD$. Dephasing is also the uniform average of the nine diagonal conjugations associated with the characters of $H$. Subtract this average from the identity. Eight terms are differences of unitary channels, each of diamond norm at most two. Composition with $Q^m$ contracts the distance. The upper bound is $16/9$. The uniform vector $|+\rangle=\sum_x|x\rangle/3$ has a projector $\sigma$ fixed by $Q$. The other device sends it to $I/9$. The difference has eigenvalues $8/9$ once and $-1/9$ eight times, attaining the bound without an ancilla.

Each shift commutes with $Z$ up to a scalar that cancels in conjugation. Therefore $\Psi^m=\operatorname{Ad}_{Z^m}Q^m$. When $3\mid m$ the channels coincide. Otherwise the character sum vanishes, so $Z^m|+\rangle$ is orthogonal to $|+\rangle$. These outputs attain the maximum distance. This argument makes no assumption about the ability to realize the preparations in a gravitational system.

### A measurable difference in arithmetic consistency

Specify the matrix units $E_{xy}=|x\rangle\langle y|$ and the coefficient ring $S=\mathbb Z_{(2)}[\omega]$, where $\mathbb Z_{(2)}$ denotes odd-denominator rationals. Reduce the entries of these superoperators modulo $2^kS$. For integers $m,k\ge1$,

$$
\Psi^m\equiv\Psi\pmod {2^k S}
\quad\Longleftrightarrow\quad
7^{m-1}\equiv1\pmod {2^k}
\quad\text{and}\quad 3\mid(m-1).
$$

For $Q$ and $M$ the first condition alone suffices and is necessary. Indeed $Q^m(E_{xy})=\sum_h p^{*m}(h)E_{x+h,y+h}$. For $M^m$ only the diagonal inputs survive. For either map the comparison reduces to the quotient matrix, hence to the bare criterion of VI. This also recovers the first condition from the diagonal of $\Psi^m$ since $S$ is free over $\mathbb Z_{(2)}$ on $1,\omega$.

For the second condition use $\sigma$ as input and $Z\sigma Z^\dagger$ as the measured projector. Both have entries in $S$. The single-step probability is one. After $m$ steps it is one if $3\mid(m-1)$ and zero otherwise. Thus the failed condition is detected even modulo two. Conversely if $3\mid(m-1)$ the phase operators agree, and the criterion for $Q$ finishes the proof.

Tripling passes the classical four-bit test and fails the coherent one-bit test for $\Psi$. Thirteen steps satisfy both requirements through five bits, since $\nu_2(7^{12}-1)=5$. This pair supplies a positive control and a negative control on the same field data. The equality of position statistics alone cannot select which subdivision criterion the physical theory should use.

## Programme for the expanded paper and companion

1. **Field and complex.** Derive the marked expansion from the finite Gaussian measure. Draw the first two orders with orientation, all open ends, closed faces and symmetry weights. Compare the exact graph class with [Bahr, Dittrich and Ryan on finite groups](https://arxiv.org/abs/1103.6264) and [Oriti, Ryan and Thürigen, §§2–3](https://arxiv.org/abs/1409.3150) on assembling complexes from boundary data. Require an explicit incidence map and treatment of singular links before assigning a manifold interpretation.
2. **Arithmetic and analytic control.** Develop the Fourier proof and real convergence obstruction in adjacent sections. Distinguish the formal series, individual stochastic normalizations and the inverse limit of residues. A two-adic sum carries no automatic positive real density matrix. Compare the effect of a restricted ensemble after clearing its zero-mode divisor.
3. **Quantum selection.** Derive a channel from specified system and environment data, or specify a Euclidean reconstruction with a time reflection and test reflection positivity. The additional preparations must have an operational origin. [Korzekwa et al., §4.3, Proposition 22](https://chaos.if.uj.edu.pl/~karol/pdf/KCPZ19.pdf#page=18) already establish perfect distinguishability for some realizations of any bistochastic action. The particular question here concerns repetition, gauge projection and precision together. The general ambiguity carries no priority claim.
4. **Spacetime and observables.** Replace the externally specified label selection of VI by a reference system with a stated observable, drawing on [Marchetti and Wilson-Ewing](https://arxiv.org/abs/2412.14622). Derive outcome probabilities before interpreting an outcome as a clock. Check the divisor in conditional normalization. Only then compare a family of cell changes with the simpler line insertion. A physical account of emergent geometry would additionally require a reconstruction map, calibrated observables and a controlled limit.

Paper VI can retain a compact main argument. Its appendices should reproduce all path embeddings, prove that the probe family separates operators, derive both period criteria from matrix units, and give full tables for conditioning and order substitutions. The central physical task for V is to derive or constrain the additional channel data. The finite calculation above locates exactly where that input first affects an experiment.
