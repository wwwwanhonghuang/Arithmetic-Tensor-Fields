# Independent checks on the projected tetrahedron

## Scope and attribution

The tensor under review is one interaction of [Paper V, §2](../06/tex/V.tex). Each of four colors holds all its own replica labels. The question concerns the number of simple products of these four factors after averaging the simultaneous ternary shift separately at each color. For $n$ replicas set $g=3^n$, $D=g^3$ and $h=(g-1)/2$. This grouping permits joint processing across replicas at each color. Expanding over $4n$ independent sites changes the optimization.

* **External unprojected value.** [Zhou, Theorem 1.8 and Corollary 5.19](https://arxiv.org/pdf/2611.38525#page=93) reports asymptotic rank $q^{s^2/4}$ for the complete graph tensor on $s$ vertices with edge size $q$. Thus $q=3$, $s=4$ gives 81. The crossing-edge flattening gives the lower bound without this preprint. No use of its upper bound is needed for the projected tensor.
* **Cut rank.** [Hübener, Van den Nest, Dür and Briegel, Corollary 26](https://arxiv.org/pdf/0812.2127#page=23) computes a Schmidt rank for an incidence state. Subdivide every edge and assign the two resulting half-edges to their original endpoints. The oriented differences between original and subdivision variables yield the projected position labels up to local signs. The same block rank follows by counting conserved flows. This gives an existing interpretation of the cut formula.
* **Scalar extension.** [OpenAI, Euclidean geometry in the asymptotic spectrum of tensors, Lemma 2.3](https://raw.githubusercontent.com/openai/math/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/prices.tex#L220-L245) gives equality of joint spectral values on ground-field tensors after field extension. See also [Zhou, Lemma 2.38](https://arxiv.org/pdf/2611.38525#page=43). For an elementary finite-extension descent in the three-factor case see [Alman, Michałek and Vassilevska Williams, Lemma 2.7](https://hexagonmath.org/pdf/2611.01211v1#page=5). Attributing rate invariance over fields to the present project would be inappropriate. Over the rings $\mathbb Z/2^k\mathbb Z$ and $\mathbb Z_{(2)}$ the explicit free quadratic algebra argument still works because 3 is a unit. The field theorem alone does not imply this ring statement.
* **Connected product families.** [Lovitz and Petrov, Theorem 6 in the preprint](https://arxiv.org/pdf/2103.15633#page=11) gives the dimension inequality used below for two factors over a field. Singletons attain it directly.

The specific finite bounds under discussion require a separate argument. The literature check did not establish their priority. A quantum stabilizer decomposition, a prescribed network bond dimension and an unrestricted simple-tensor decomposition charge different resources.

## Independent lower-bound check

Write the $01\mid23$ matrix of a binary decomposition with $r$ products as $UV^\mathsf{T}$. Its cut rank is $D$, since the matrix becomes a partial permutation of size $D$ in Fourier coordinates over $\mathbb F_4$. The same field extension preserves the rank of each of $U,V$. Left and right product spans must both include the appropriate cut space. Checking just one side misses part of the obstruction.

On the left side group the Fourier labels at the two ends of edge 01 by a common sign convention so conservation requires equality. At either site a fixed internal label leaves $g$ choices. Choose one representative of each nonzero pair of opposite internal labels. In the product span of $U$ project to the rectangle with the chosen representatives on the first factor and their negatives on the second. This projection kills the cut space. Write $t$ for its image dimension. Then $\operatorname{rank}U\ge D+t$.

For each binary product generator, the complementary projection with chosen representatives at both sites is obtained from the first by Frobenius conjugating the second factor, in coordinates indexed by opposite full frequencies. This correspondence acts on individual products. Applying conjugation to a single factor of an arbitrary sum would be unjustified. The complementary product span contains all $h$ diagonal $g$-by-$g$ matrix blocks independently. Indeed every left frequency pair consistent on edge 01 extends uniquely to a conserved flow by determining the remaining edge 23. Products with zero first projection also have zero complementary projection.

Partition the nonzero generators of the first projection into components of their vector matroid. Their spans form a direct sum. A component with factor dimensions $a,b$ costs at least $a+b-1$ dimensions by the connected product theorem. The conjugated products of this component lie in a rectangle of dimensions $a,b$. The linear map $M\mapsto(M\alpha,M^\mathsf T\beta)$ with $\alpha,\beta$ nonzero on each diagonal block has rank at most $a+b-1$ on any such rectangle. If both restricted functionals are nonzero the two outputs have the same scalar pairing, and if one vanishes the other output alone gives the bound. On the diagonal target the map has rank $h(2g-1)$, by choosing coordinates that place the two restricted probes first on each block. Therefore $t\ge h(2g-1)$. The same estimate holds on the right. Sylvester's inequality now gives

$$
D\ge \operatorname{rank}U+\operatorname{rank}V-r,\qquad
r\ge D+2h(2g-1).
$$

For one vertex this gives 37 without enumeration. Any stronger bound from the finite search is a separate step. Reduction of a ring decomposition modulo two cannot increase its length.

## Optimality when conjugate pairs are charged separately

**Claim for review.** The upper cost $3D-2-6(g-1)$ is exact under the following restriction. First take the unnormalized Fourier decomposition and invert it at the four colors. Require each conjugate pair of flow terms to be realized separately and charge its number of simple products. Charge the zero flow separately as well. No sharing or cancellation across different pairs is allowed. This restriction cannot provide the same lower bound for unrestricted rank.

Work over $A=\mathbb F_2$, $\mathbb Z/2^k\mathbb Z$ with $k\ge1$, or $\mathbb Z_{(2)}$, adjoining $\omega$ with $\omega^2+\omega+1=0$. The two terms in a conjugate pair sum, up to a common unit, to the quadratic trace of the product of four characters. If a site has zero frequency, its vector is constant and can be discarded by evaluation at one label, then restored by tensoring with the constant vector. Every active site carries a nonzero ternary character on the quotient, so its values include both $1$ and $\omega$. Restricting to those two labels at every active site yields the trace tensor

$$
T_d(i_1,\ldots,i_d)=\operatorname{Tr}(\omega^{i_1+\cdots+i_d}),\qquad i_j\in\{0,1\},
$$

where $d$ counts active sites. Conversely each full character vector is reconstructed by the two local basis coefficients using $\omega^2=-1-\omega$. These local maps prove equality of the pair rank and the rank of $T_d$.

There is a direct binary lower bound. Regard each slot as an element of $\mathbb F_4$ over $\mathbb F_2$. For any nonzero $u$, the trilinear form $\operatorname{Tr}(uxyz)$ has every nonzero one-slot contraction of matrix rank two, since the trace pairing is perfect. Each nonzero binary functional is active on exactly two of the three nonzero arguments. Counting the surviving products in these three contractions shows that at least three terms are necessary. At length three, each of the three nonzero functionals must occur exactly once in each slot.

If $T_4$ had length at most five, this same count in the first slot would give $2r\ge 3\cdot3$ and force $r=5$. No first-slot functional could occur more than twice. The multiplicities would therefore be $2,2,1$. Contract the first slot at the two distinct nonzero arguments killing the doubled functionals in turn. The resulting trilinear decompositions have length three and share the product inherited from the singleton. Evaluate both on the same triple $x,y,z$ of nonzero kernel vectors of this product's respective factors. In each decomposition the other two terms both evaluate to one, and their sum is zero. Thus $\operatorname{Tr}(uxyz)=0$ for two distinct nonzero $u$. The nonzero functional in $u$ has just one nonzero kernel vector. This contradiction forces at least six terms.

In the binary field this table is zero at weights divisible by three and one elsewhere. A nonzero simple tensor is a product of $d$ nonzero binary two-vectors. Let $B_0=\{0\}$ and obtain $B_{j+1}$ by adjoining to $B_j$ every sum of a member of $B_j$ and a nonzero simple tensor. Then $T_d$ has rank at most $a+b$ exactly when $B_a$ meets $T_d+B_b$. The [independent enumeration](7b_rank_audit.py) gives the following values.

| Active sites | Sizes of $B_0,B_1,B_2,B_3$ | First successful cost |
| --- | --- | ---: |
| 3 | 1, 28, 190, 256 | 3 |
| 4 | 1, 82, 2350, 24094 | 6 |

The binary lower bounds apply to all three coefficient rings. For the matching upper bounds write $x=a+b\omega$ and $y=c+d\omega$. The identity

$$
xy=-bd-(a-b)(c-d)\omega-ac\omega^2
$$

gives three products for the trace of three inputs by pairing the result with the third factor. For four inputs use $\operatorname{Tr}(x)=\operatorname{const}((2+\omega)x)$ where $\operatorname{const}$ extracts the constant coefficient. Absorb $2+\omega$ into one factor and multiply in two pairs. Three of the nine basis products have exponent one modulo three, hence contribute zero constant coefficient. This gives six products.

Exactly $4(g-1)$ nonzero flows are supported on triangles, since a specified missing vertex leaves a single free cycle label. The other $D-1-4(g-1)$ flows have four active sites. Every nonzero flow has a distinct negative. Hence the separately charged minimum is

$$
1+3\cdot 2(g-1)+6\cdot\frac{D-1-4(g-1)}{2}=3D-2-6(g-1).
$$

For one vertex the separate cost is $1+4\cdot3+9\cdot6=67$. A construction below 67 must exploit a different decomposition or process multiple flow pairs jointly. Whether that improvement exists remains open under these arguments.
