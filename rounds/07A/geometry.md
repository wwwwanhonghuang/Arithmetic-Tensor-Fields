# Euclidean tensor geometry and the tetrahedral interaction

**Scope, 14 December 2026.** The statement circulating about a unification of general relativity and quantum mechanics could not be authenticated. The mathematical sources below concern costs and ranks of tensor representations. They supply no derivation of gravitational dynamics. The calculation in this note is an application to the precise vertex of [Paper V, §2](../06/tex/V.tex). Its two finite combinatorial steps have Lean controls. The rank argument is a written proof. Priority remains open.

## Reading the mathematical claim

For an order-$s$ complex tensor $T$, write $R(T)$ for the fewest products of $s$ vectors summing to $T$. Write $\widetilde R(T)=\lim_{n\to\infty} R(T^{\otimes n})^{1/n}$, grouping the replicas by site. Submultiplicativity gives the limit. A flattening across a partition of the sites has matrix rank at most $R(T)$, and its matrix rank multiplies under powers. This quantity therefore lower bounds both ranks. A general asymptotic spectral functional, a cost per unit wire length and a count of physically distinguishable preparations are different quantities.

[OpenAI's Euclidean preprint](https://github.com/openai/math/tree/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026) assigns prices using supplied positions. In [*Arithmetic tensor geometry*](https://github.com/openai/math/tree/main/preprints/Arithmetic-tensor-geometry-December-11-2026), written 9 December, the points of the sharing problem are again supplied. In particular, the planar approximation theorem bounds a wire cost in a representation of a product of shared indices. With the stated local maps, subexponential summand count, dyadic height condition and simultaneous Euclidean and divisibility errors, sharing $n$ bits at the corners of a unit equilateral triangle costs at least $3n/2-o(n)$ in some summand. This result does not identify a spacetime metric. Our Paper I uses the **separate exact code formula** in Appendix A conditionally after a construction for partial rows. Neither that input nor the geometric placement is an ATF discovery.

There is already quantum information work applying these ideas. [Lu and Ding](https://hexagonmath.org/pdf/2612.01599v1) and [Labib](https://hexagonmath.org/pdf/2612.01650v1) report conditional bounds for approximate stabilizer decompositions of magic-state powers. Stabilizer rank charges a restricted family of quantum states. It differs from unrestricted tensor rank under a specified grouping of legs. A headline about one cannot establish a theorem about the other.

## A comparison on a common tensor

Let $G$ be a finite connected simple graph with one site per vertex. Put a ternary label on each edge and give both endpoints its value. The coefficient tensor of this multilinear interaction is

$$
T_G=\sum_{g\in\mathbb F_3^{E}}\bigotimes_{v\in V}|(g_e)_{e\ni v}\rangle.
$$

The six ordered slots of the edge sum of Paper V give $G=K_4$. At color $v$, let $P_v$ average the simultaneous shift of all incident labels. It is a real symmetric idempotent. Restricting each argument to its invariant space is equivalent for rank to taking $S_G=(\bigotimes_v P_v)T_G$ in the ambient space. The inclusion has a local left inverse, so rank cannot change under this embedding. The same argument applies to powers. This comparison concerns the multilinear interaction prior to Wick contraction.

**Unconstrained benchmark.** For $K_4$, flatten $01\mid23$. Each assignment to the four crossing edges gives one disjoint all-ones block of size three by three, owing to the two internal edges. The flattening has rank $3^4=81$. This is an unconditional lower bound for $\widetilde R(T_{K_4})$. The matching upper bound uses the complete-graph theorem of [Zhou, Theorem 1.8 and Corollary 5.19](https://arxiv.org/pdf/2611.38525#page=11), an external preprint reporting $\widetilde R(T_{K_s})=q^{s^2/4}$ for edge dimension $q$. We have not verified that general theorem. No equality for the ordinary unprojected rank follows here.

**Gauge projection.** Use an invertible discrete Fourier transform on each half-edge over $\mathbb C$. The two equal labels on an edge become opposite momenta since $\sum_g\omega^{g(u+v)}=3\mathbf1_{u+v=0}$ for $\omega=e^{2\pi i/3}$. The shift average retains precisely those assignments with sum of outgoing momenta zero at every vertex. Up to a common nonzero scalar, $S_G$ is the sum of one product vector per conserved flow. Orient edges in any order and call the flow space $L$. A spanning tree shows that $b=\dim L=|E|-|V|+1$. Assign all non-tree edges freely, solve for one parent edge at a time from the leaves, and use the vanishing total divergence at the last vertex. Hence $R(S_G)\le3^b$.

**A cut of the projected tensor.** For a nonempty partition $A\mid B$ let $b_A,b_B$ denote the dimensions of the cycle spaces of the induced subgraphs, counting isolated vertices as components. The cut rank is

$$
3^{b-b_A-b_B}=3^{|\delta(A)|-c(G[A])-c(G[B])+1}.
$$

Indeed restrict a flow to the crossing edges. Its kernel is the direct sum of the two internal flow spaces. For every attainable crossing assignment, any compatible interior on the left pairs with every compatible interior on the right. Different crossing assignments have disjoint row and column supports. Hence the matrix splits into one rank-one block for each image element. In particular if both induced subgraphs are forests, the cut saturates the product-vector upper bound. Ordinary and asymptotic ranks then equal $3^b$.

This rank calculation has close precedent in [Hübener, Van den Nest, Dür and Briegel, Appendix C, Corollary 26](https://arxiv.org/pdf/0812.2127#page=23). Subdivide each edge once. On the resulting graph the incidence differences on the half-edges are the shared edge variables plus site shifts, after local signs. Each assignment has the same multiplicity from a global translation. The projected tensor is proportional to the corresponding incidence state grouped by the original sites. The cut argument above makes the specialization explicit.

**Tetrahedral calculation.** Both sides of $01\mid23$ are trees and $b=3$. In the edge order $01,02,03,12,13,23$ all flows are precisely

$$
(a,b',-a-b',c,a-c,b'+c),\qquad a,b',c\in\mathbb F_3 .
$$

Colors 0 and 1 see the free coordinates directly. Colors 2 and 3 recover $b'$ and $c$ by changing signs and recover $a$ from $a+b'$. The flattening contains a permutation matrix of size 27 on its nonzero rows and columns. For every $n\ge1$ the cut forces $27^n$ terms, exactly the number supplied by the product expansion. Thus $R(S_{K_4})=\widetilde R(S_{K_4})=27$ independently of the unprojected upper bound.

## Exact binary cost and its asymptotic rate

The following additional argument is a candidate for independent review. The phrase rank over a ring here means the minimum number of products of four vectors in the fixed free ambient modules. In the orbit basis, use the actual shift projection with its powers of three in the denominator, or a unit rescaling. For $A=\mathbb F_2$, $\mathbb Z/2^k\mathbb Z$ at any $k\ge1$, or $\mathbb Z_{(2)}$, we obtain for every $n\ge 1$

$$
27^n < R_A(S_{K_4}^{\otimes n})\le 16\cdot27^n,\qquad
\lim_{n\to\infty} R_A(S_{K_4}^{\otimes n})^{1/n}=27 .
$$

**First, the lower bound.** Reduce to $\mathbb F_2$ by the residue map. Work in the nine-dimensional orbit basis at each site, identified with simultaneous-shift invariant functions on three labels. The orbit embedding and its left inverse preserve rank since 3 is a unit. Extending scalars to $\mathbb F_4$ makes the previous Fourier calculation valid, as this field contains a primitive cube root and 3 is invertible. Matrix rank over a field is unchanged by extension, so the cut rank over $\mathbb F_2$ is $27^n$.

Write $L_n$ for the column space on the left of $01\mid23$. Every vector in $L_n$ is fixed by shifting **both** ends of edge $01$ by one in any replica. This relabels an internal summation variable, commutes with the four projectors and leaves colors 2 and 3 unchanged. For a nonzero product $u_0\otimes u_1\in L_n$, equality with its shifted version forces each factor to be fixed. Indeed two proportional nonzero vectors over $\mathbb F_2$ are equal. This holds for every replica. At a single site, quotienting out the common shift on three labels and then the shift on the internal label leaves three orbits. Thus the invariant space has dimension $3^n$ at either grouped site. All such products lie in a space of dimension at most $9^n$.

In a decomposition of size exactly the cut rank the left products must span $L_n$ and belong to it, since their span contains the column space and has at most $27^n$ dimensions. The strict inequality $9^n<27^n$ rules this out. Reduction of any decomposition over $A$ gives one of at most the same length over the binary field, proving the strict bound.

**Second, the upper bound.** Pass to the free quadratic algebra $B=A[\omega]/(\omega^2+\omega+1)$, writing $\omega$ also for the residue of the indeterminate. The Fourier transform is invertible with inverse using $1/3$ and negative powers. Orthogonality and the flow expansion therefore still hold over $B$. Apply the inverse local Fourier transforms over $B$ to the $27^n$ product terms, grouping all replicas at each of the four sites first. Expand each of the four vectors in the basis $1,\omega$. Extracting the coefficient of 1 from the products of entries, as an $A$-linear operation, recovers the original $A$-tensor. Each term contributes at most $2^4$ products over $A$ since the scalar coefficient of each basis product can be absorbed into one vector. The overhead is constant in $n$. This proves the rate without using the external complete-graph theorem.

The upper bound permits coordinated processing of all replicas at each color. It does not give a reusable size-27 binary vertex. The exact binary rank at $n=1$, sharper overhead bounds and a positive stochastic implementation are separate questions. A code realizing the answer at one precision need not give a compatible family under changing precision.

## Interpretation and limits

The number 81 concerns the four field arguments without a gauge constraint. The number 27 describes the projected interaction. Nine is the dimension of the invariant **single** color space. The rank nine in the parity calculation of Paper V is for a **two-point coefficient** with its own normalization and graph sum. These are three different computations. None is a count of physical spacetime dimensions.

To advance a claim about spacetime, one would need rules for the admissible sums over complexes, a physically selected quantum dynamics, relational observables, controlled coarse graining, and a test for an effective metric and gravitational equations in a specified regime. Even a successful rank formula does not provide these steps. A nearer test is to construct two gauge-invariant devices with identical position records and compare the coherence after subdivision, as in the [quantum note](expansion_QFT.md). The test asks which experimental information fixes the dynamics.

[Controls.lean](Controls.lean) checks the parametrization and right-side recovery in ternary arithmetic. [check_models.py](check_models.py) independently checks all 729 assignments in the flow and orbit bases. Neither check imports the external tensor exponent or establishes a theory of quantum gravity.

## Tighter bounds for review

Put $D=27^n$ and $m=9^n$ for $n\ge1$. Two refinements of the preceding argument give

$$
 D+m/3\ \le R_A(S_{K_4}^{\otimes n})\ \le 3D-2.
$$

**Defect of a product span.** Reduce to $\mathbb F_2$ for the lower bound. Discard zero terms. In any length-$r$ decomposition write the left pairs as $u_i\otimes v_i$ and let their span be $W$. The single-site flattening $0\mid123$ has rank $m$, by extension to the splitting field and the cut formula. Thus the $u_i$ span the entire grouped site. Write $g=g_0\otimes g_1$ for the simultaneous internal shift in the first replica. As $(g-I)L_n=0$ and $L_n\subseteq W$, the image $(g-I)W$ has dimension at most $r-D$. Choose a basis from its spanning family $(g-I)(u_i\otimes v_i)$. As matrices these basis elements have rank at most two, so the sum of their column spaces has dimension at most $2(r-D)$.

That sum contains every $(g_0-I)u_i$. If $g_1v_i=v_i$, this follows by contracting with a functional sending $v_i$ to one. Otherwise $v_i,g_1v_i$ are independent over $\mathbb F_2$, so both $u_i$ and $g_0u_i$ occur in the joint column span. Hence it contains the image of $g_0-I$, of dimension $2m/3$ since this permutation consists of three-cycles. This proves the lower estimate.

**Descent of a conjugate pair.** Use the unnormalized Fourier transform and its inverse with powers of $1/3$. The common factor in the flow expansion belongs to $A$. The zero flow gives one product over $A$. The other terms occur in pairs $f,-f$ exchanged by $\omega\mapsto\omega^2$ after inverse transformation. There are $(D-1)/2$ pairs. Their sums are entrywise quadratic traces of products of four factors. For $x=a+b\omega$, $y=c+d\omega$, use
$$
xy=-bd-(a-b)(c-d)\omega-ac\omega^2,\qquad
\operatorname{Tr}(x)=2a-b=\operatorname{const}((2+\omega)x)
$$
where $\operatorname{const}$ extracts the constant basis coefficient. Absorb $2+\omega$ in one factor. Expand the first two factors and the last two separately by the identity. Of the nine products, the three with total exponent one modulo three have zero constant coefficient. The others give at most six products of four $A$-linear forms, hence six simple tensors. In total this gives $1+6(D-1)/2=3D-2$. No division by two occurs.

The interval is $[30,79]$ for one projected vertex. These finite bounds are proposed inequalities. They are not in the formal theorem inventory.
