# The Cost of the Projected Tetrahedral Vertex over Binary Coefficients

## Scope and result

Fix the single interaction of [Paper V](../06/tex/V.tex), before propagation or summation over diagrams. At four sites indexed by $0,1,2,3$, each edge of $K_4$ carries one common ternary label at its two ends. Sum the corresponding products of basis vectors over all edge assignments. At every site project by the average of the three simultaneous shifts of the incident labels. Denote this tensor by $S$. Group the $n$ replicas by site, so $S^{\otimes n}$ still has four factors. For a commutative ring $A$, charge the least number $R_A$ of products of four vectors in the indicated free modules adding to this tensor. The change from the ambient space to the orbit basis preserves this cost by the local inclusion and a left inverse. We allow all linear combinations, with no positivity, sparsity or sequential reuse requirement.

Put $g=3^n$ and $D=g^3$ for $n\ge1$. For $A=\mathbb F_2$, $\mathbb Z/2^k\mathbb Z$ with $k\ge1$, or $\mathbb Z_{(2)}$, the proposed bounds are

$$
 D+(g-1)(2g-1)\ \le\ R_A(S^{\otimes n})\ \le\ 3D-2-6(g-1).
$$

For $n=1$ the analytic interval is $[37,67]$. An exhaustive calculation below gives the stronger interval $[39,67]$. At $n=2$ the analytic interval is $[865,2137]$. Over $\mathbb C$ or $\mathbb F_4$ the exact rank is $D$. Over all the rings considered the limit of the $n$th roots is 27. These results sharpen the [earlier bounds](../07A/geometry.md). They are written arguments with one computer-assisted refinement. No formal proof of the rank estimates or claim of scientific priority is attached.

## Cut coordinates

Identify the label group for the grouped copies with $G=\mathbb F_3^n$. Over a splitting field use the Fourier basis for each half-edge. Orthogonality of the characters forces opposite outgoing momenta at the ends of each edge. Local averaging forces their sum to vanish at each site. Thus the coefficient tensor is a common nonzero scalar times one basis product per flow, with oriented edge values in order $01,02,03,12,13,23$ given by

$$
 (a,b,-a-b,c,a-c,b+c),\qquad a,b,c\in G .
$$

Each pair of sites determines the whole flow, since the one missing edge is fixed by conservation. Hence the $01\mid23$ matrix has rank $D$ and the product expansion is optimal over the splitting field. Extension from $\mathbb F_2$ to $\mathbb F_4$ preserves **matrix** rank. The following argument concerns the extra products forced by requiring four binary factors.

At site 0 group Fourier coordinates by the momentum $a$ on edge $01$, giving $g$ spaces $U_a$ of dimension $g$. At site 1 label its blocks $V_a$ using the same oriented value, so the outgoing sign there is reversed. Once $a$ is fixed the labels $b,c$ vary independently. The column space on the left over $\mathbb F_4$ is exactly

$$
 L=\bigoplus_{a\in G}U_a\otimes V_a .
$$

The right has the analogous description using edge $23$. Squaring the coefficients of a Fourier-transformed binary vector exchanges blocks $a$ and $-a$, permuting the internal coordinates by negation. This follows directly by squaring a character value $\omega^t$ in $\mathbb F_4$, where $\omega^2=\omega^{-1}$. Order paired blocks so that this permutation is implicit.

## Lower bound from the two product spans

Reduce any decomposition over $A$ to $\mathbb F_2$. In a length-$r$ binary decomposition form matrices $X,Y$ whose columns are respectively the products at sites $01$ and $23$. Thus the cut is $XY^\top$. Let $\delta_X=\operatorname{rank}X-D$ and similarly $\delta_Y$. By the dimension of the kernel of $X$ restricted to the image of $Y^\top$,

$$
 r\ \ge\ \operatorname{rank}X+\operatorname{rank}Y-D
   =D+\delta_X+\delta_Y .
$$

Both terms matter. We bound one side, and the other follows by symmetry. Apply the local Fourier changes after passing to $\mathbb F_4$. Choose a set $J$ of one element from each pair $\{a,-a\}$ with $a\ne0$. Put $h=|J|=(g-1)/2$. For sets of indices, subscripts denote direct sums. The projection of the span of $X$ onto $U_J\otimes V_{-J}$ has dimension at most $\delta_X$, since its kernel contains $L$. It is spanned by nonzero products $x_i\otimes y_i$ obtained by projecting the individual columns and dropping zeros.

Replace each second factor $y_i$ by its coordinatewise square in the paired block order, denoted $\bar y_i$. This produces the projection of the same columns onto $U_J\otimes V_J$, since the original individual factors were binary. Dropped zeros remain zero. Hence the span of $x_i\otimes\bar y_i$ contains the direct sum of all $h$ matched $g$-by-$g$ blocks. The transformation is on a specified list of products. It does not define a linear map on their span.

**Dimension comparison.** Split the finite list $x_i\otimes y_i$ into components with independent spans until each component admits no further such split. Write $p_j,q_j$ for the dimensions of the two factor spans in component $j$. By [Lovitz and Petrov, Theorem 4](https://arxiv.org/pdf/2103.15633#page=5) each component spans at least $p_j+q_j-1$ dimensions. A singleton also satisfies this formula. The bound applies over arbitrary fields. Thus $\delta_X\ge\sum_j(p_j+q_j-1)$.

For clarity, a dimension comparison is needed even though the new products can exhibit additional linear dependencies between components. For each component the transformed products lie in the product of a $p_j$-space and a $q_j$-space. Frobenius preserves the dimension of the second space. On $U_J\otimes V_J$ apply

$$
 M\ \longmapsto\ (M\alpha,M^\top\beta),
$$

where the two covectors have nonzero restrictions to every respective block. On each product of factor spaces the image dimension is at most $p_j+q_j-1$. If both restrictions vanish the map is zero. Otherwise the two outputs obey the nontrivial linear relation $\beta^\top(M\alpha)=\alpha^\top(M^\top\beta)$. On each full matched block the rank is exactly $2g-1$ by choosing bases with covectors equal to first-coordinate evaluation, so the map reads a column and a row sharing one entry. The images of the matched blocks are independent. Since all these matched blocks belong to the transformed span,

$$
 h(2g-1)\ \le\ \sum_j(p_j+q_j-1)\ \le\ \delta_X.
$$

Combining both sides proves the stated analytic lower bound. No additivity assumption for tensor rank of direct sums is required.

## Finite refinement at one copy

When $n=1$, the off-diagonal projection is a space of $3$-by-$3$ matrices over $\mathbb F_4$. Its products must span all nine dimensions after applying Frobenius on the second factor. If the projection had dimension at most five, choose a product basis and extend it, if needed, to five independent products using matrix units. Each factor span must have dimension three because the transformed products need full supports. The projective class of $x\otimes\bar y$ depends only on the projective class of a nonzero rank-one matrix $x\otimes y$.

The [exact enumeration](7b_rank.py) tests every five-product basis up to the following normalizations.

1. Order three independent first factors first and transform them to the three coordinate axes. Choose the positions of three independent second factors in ten ways and transform them likewise. Independent invertible transformations on the two factors preserve both span dimensions because the transformed second operator becomes its Frobenius conjugate.
2. There are 21 projective points in $\mathbb F_4^3$. Each ordered pair of remaining points is taken up to simultaneous diagonal rescaling fixing the three axes projectively. Normalize the first diagonal entry to one. The nine remaining diagonal actions yield 75 representatives on each side. This gives $10\cdot75^2=56{,}250$ cases before discarding dependent products. Equivalent spaces may occur repeatedly.
3. Within each surviving span enumerate all $(4^5-1)/3=341$ projective points by setting the last nonzero coefficient to one. Look up the rank-one matrices in the complete dictionary of $21^2\cdot3=1{,}323$ such nonzero matrices. Transform the second factor of every available product. Compute the dimension of their span over $\mathbb F_4$ by elimination.

| Transformed dimension | Cases with five independent products |
| ---: | ---: |
| 5 | 32,859 |
| 6 | 20,051 |
| 7 | 258 |

The maximum seven is below nine. Thus the projected span needs dimension at least six. The two sides together force $r\ge27+6+6=39$. This proof is conditional on the stated finite enumeration. It tests a necessary condition for a decomposition, without searching directly for one of length 39.

## Saving terms on triangular flows

Use $B=A[\omega]/(\omega^2+\omega+1)$ and unnormalized Fourier transforms with inverse powers of 3. Orthogonality holds in this free quadratic algebra since $1+\omega+\omega^2=0$ and 3 is invertible. Inverse transformation pairs flows $f$ and $-f$ by conjugation $\omega\mapsto\omega^2$. Each pair contributes the quadratic trace of one product, entry by entry. The zero flow contributes one product over $A$.

For $x=a+b\omega$, $y=c+d\omega$, use the integral identities

$$
 xy=-bd-(a-b)(c-d)\omega-ac\omega^2,\qquad
 \operatorname{Tr}(x)=2a-b=\operatorname{const}((2+\omega)x).
$$

For a trace on four factors absorb $2+\omega$ in the first. Expand the two pairs separately. Three of nine products have total exponent one modulo three and vanish under constant extraction. This gives at most six products. For a trace on three factors expand just the first pair. The trace against the third factor gives a linear form for each of the three terms. All these operations apply to vectors coordinatewise, producing products across sites.

If a nonzero flow vanishes at a whole site, the other three sites form a triangle with a common oriented nonzero momentum. There are $4(g-1)$ such flows and no double counting, since two isolated sites would force zero. Their isolated factor is defined over $A$ after inverse transformation and can be taken outside the trace. Hence

$$
 R_A(S^{\otimes n})\le 1+3\frac{4(g-1)}2+6\frac{D-1-4(g-1)}2
  =3D-2-6(g-1).
$$

This argument uses integer counts of pairs. It never divides a ring element by two.

## Context and limitations

The cut ranks are closely related to the graph-incidence stabilizer states of [Hübener, Van den Nest, Dür and Briegel, Appendix C, Corollary 26](https://arxiv.org/pdf/0812.2127#page=23), after subdividing each edge and grouping half-edges at the original sites. Their Schmidt rank concerns a bipartition. Here the cost counts arbitrary products across all four sites in a specified arithmetic system. The splitting estimate belongs to the literature on connected families of products, including [Mirandola and Zémor, §3](https://arxiv.org/pdf/1501.06419#page=7) and the theorem of Lovitz and Petrov used above. Descent uses the familiar three-product quadratic multiplication algorithm. The contribution proposed for review is the combination of a forced Frobenius pairing, two product-span defects, the finite obstruction and triangle-sensitive descent in this projected interaction. A comprehensive precedence review remains open.

The same bounds for different residue precisions leave their exact ranks unsettled. Liftability of a particular binary decomposition is an additional question. The argument does not measure stabilizer rank, the rank of a connected two-point function or the dimension of physical spacetime.
