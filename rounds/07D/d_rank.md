# Arithmetic Tensor Geometry and the Projected Tetrahedral Vertex

**Papers I and V, B07–B11.** Three experiments lead to different costs. A planar network distributes an index among prescribed locations. A four-site tensor admits decompositions into products of local vectors. A gauge projection changes the tensor before those products are counted. A statement about any of these experiments needs the tensor, its coefficient system, the grouping of its sites and the operations allowed to the simulator.

## The scope of the geometric result

The [11 December edition of OpenAI’s *Arithmetic tensor geometry*](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/README.md) carries a manuscript date of 9 December 2026. In the [Introduction, planar theorem and per-copy corollary](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L219-L287), the placement is supplied in an auxiliary Euclidean plane. A label of size $d$ shared on a set of sites costs the half-perimeter of their convex hull times $\log_2 d$. For two sites this uses the intervening distance.

For a fixed product $Y$ of shared indices, the relevant decomposition is $Y^{\otimes n}=Z_n+G_n+L_n$. Entries of $Z_n$ have denominator dividing $2^{b_n}$, entries of $G_n$ are integer multiples of $2^{q_n}$, and the relative Frobenius error $\|L_n\|_F/\|Y\|_F^n$ tends to zero. Require $q_n\ge1$ and $b_n/q_n\to0$. When $Z_n$ is a sum of $2^{o(n)}$ local restrictions of wire products on the sites, the largest cost of a summand is at least $nw(Y)-o(n)$. One bit copied at the corners of a unit equilateral triangle has $w(Y)=3/2$. Using this statement in a field model would require constructing that representation and checking both errors with the same data.

Paper I uses another input. [Appendix A, Gaussian cut formula](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L6494-L6525) evaluates an ordinary spectral functional of a finite abelian subgroup indicator over a field, with factors at coincident points grouped. A cut has matrix rank $|\pi_A C|\,|\pi_{A^c} C|/|C|$. The formula integrates logarithms of these ranks over random hyperplane cuts. A partial selection of rows need not be a subgroup. Apply the external formula to the complete code and prove the transfer from tested rows separately. The statement for fields alone gives no rule for a nonfield residue ring.

The cited mathematical release gives no evidence for the claim that OpenAI unified general relativity and quantum mechanics. A wire length is an input to the price functional. The sources above supply neither a law selecting a metric nor a quantum evolution with a demonstrated gravitational limit. The paper should quote the mathematical claims and omit the headline as scientific evidence.

## The change from edge labels to conserved flows

For the unprojected complete graph $K_4$, four ternary wires cross the balanced cut. The matrix rank is $3^4=81$. [Zhou, Theorem 1.8 and Corollary 5.19](https://arxiv.org/pdf/2611.38525#page=93) reports a matching asymptotic rank for this tensor as a special case of the complete-graph formula. This preprint is an external benchmark. The projected calculation below needs only the explicit vertex.

The projection averages a simultaneous ternary shift at each site. Equivalently, subdivide each edge once and label the new vertex by the old edge label. Differences between a subdivision label and the labels at its two endpoints give the shifted half-edge data. A common translation contributes a uniform multiplicity. The incidence-state result of [Hübener, Van den Nest, Dür and Briegel, Appendix C, Corollary 26](https://arxiv.org/pdf/0812.2127#page=23) supplies close precedent for the cut calculation. The Fourier passage from equality to opposite momenta and the dualization of local constraints also belong to graphical coding theory. See [Forney, §3, duality theorems on pp. 14 and 16](https://arxiv.org/pdf/0911.5508#page=14).

Group all $n\ge1$ copies by the four original sites and write $G=\mathbb F_3^n$, $g=3^n$, $D=g^3$. In a splitting field the flows, ordered by edges $01,02,03,12,13,23$, have the form

$$
(a,b,-a-b,c,a-c,b+c),\qquad a,b,c\in G.
$$

Either side of $01\mid23$ recovers the flow. Thus $D$ products suffice and the cut forces $D$. Over the binary field, extension to $\mathbb F_4$ preserves the cut rank. Ground-field invariance of the asymptotic spectral comparison has explicit precedent in [OpenAI’s Euclidean preprint, scalar-extension lemma](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/prices.tex#L218-L250). To treat $\mathbb Z/2^k\mathbb Z$ and $\mathbb Z_{(2)}$, use the free quadratic algebra with $\omega^2+\omega+1=0$ and the inverse transform with powers of three in the denominator. A lower bound descends by reducing any ring decomposition modulo two. An upper bound needs the explicit construction over that ring.

## A written alternative to the finite obstruction

The following deduction is offered for review. It uses the projected spans of B08 and gives the lower bound 39 of B09 without exhaustively classifying five-dimensional spaces. The [Lean proof](Review7D/Arc.lean) verifies the dimension bound for one block and the conclusion under explicit projection and matrix rank hypotheses. The reduction from the tensor to those hypotheses is a written argument.

**Reduction.** For a binary decomposition of length $r$, place the paired factors at sites 01 and 23 in the columns of $X$ and $Y$, respectively. After changing to Fourier coordinates over $\mathbb F_4$ the flattening is $XY^{\mathsf T}$. Set $\delta_X=\operatorname{rank}X-D$ and define $\delta_Y$ similarly. Sylvester’s inequality gives

$$
r\ge D+\delta_X+\delta_Y.
$$

At each end of edge 01 group frequencies by the same oriented momentum. The left cut space is the direct sum of the matched blocks $U_a\otimes V_a$, each of size $g$ by $g$. This follows because $b,c$ range independently at fixed $a$. Choose representatives $J$ of the nonzero pairs $\{a,-a\}$, with $h=|J|=(g-1)/2$. Projection to $U_J\otimes V_{-J}$ kills the cut space, so the projected product list $x_i\otimes y_i$ spans a space of dimension $t\le\delta_X$. Order opposite frequencies in corresponding positions. Frobenius on Fourier coefficients of a binary vector exchanges opposite frequencies. Thus the span of $x_i\otimes\bar y_i$, with bar denoting coordinatewise squaring, contains all $h$ matched blocks on $J$. This operation acts on listed products. It need not extend linearly to their span.

**One block of size three.** Suppose the twisted products span all nine dimensions. Select nine independent twisted products and retain their original pairs. Assume the original span has dimension at most five. For any nonzero covector $\ell$ on the first factor, contraction by $\ell$ maps the twisted span onto a three-space. The surviving $\bar y_i$ therefore span that space. The same holds for the surviving $y_i$, since Frobenius is invertible and semilinear. Ordinary contraction has rank three, so the original products with $x_i\in\ker\ell$ span at most two dimensions. The analogous statement for the second factor uses the conjugate covector on the twisted side.

No two selected $x_i$ are proportional. Otherwise their two ordinary products are independent by independence after twisting. Adjoin a third product with first factor outside their common point. These three products are independent but all their first factors lie on one projective line, contradicting the kernel bound. The same reasoning excludes proportional $y_i$. Now three collinear first factors would again give three independent products, since a combination of two with both coefficients nonzero has matrix rank two and cannot equal a third product.

The nine first factors would therefore be an arc in $\mathrm{PG}(2,4)$. The elementary bound in [Kronenthal, Proposition 1.2](https://faculty.kutztown.edu/kronenthal/Research/ArcsOvalsSegre.pdf#page=1) is six. Indeed, through one selected point there are five lines and each can contain at most one other selected point. This contradiction gives $t\ge6$. Apply the argument to both sides of the cut to get $r\ge27+6+6=39$.

**A shorter route in the formal proof.** A minimal dependence of at most three ordinary products gives $AB=0$ with columns $c_i x_i$ and rows $y_i^{\mathsf T}$ on its support. The sum of the two ranks is at most three. One family is proportional, so the relation reduces to one among vectors. Applying the automorphism to that relation when the first factors are proportional, or rescaling coefficients when the second factors are proportional, contradicts twisted independence. This handles repeated projective points directly. The five lines through the first point force a triple in one contraction kernel. Its dimension is at least three, giving six in total.

**Sharpness for this auxiliary test.** Take $x_i=y_i$ equal to the three coordinate vectors and the six vectors $e_j+u e_k$ for $j<k$ and $u\in\{1,\omega\}$. The original products span the six-dimensional space of symmetric matrices. After twisting and subtracting diagonal terms, the two off-diagonal coordinate pairs for each $j<k$ are $(1,1)$ and $(\omega^2,\omega)$, with determinant one. The twisted span has dimension nine. This example optimizes the auxiliary test alone.

## A consequence for grouped powers

For one full twisted block of size $g$ by $g$, quotient the first factor by the line of a nonzero product generator. The ordinary span loses at least one dimension while the twisted span still fills the quotient. Repeat on either factor, using the conjugate quotient map on the twisted second factor. Reducing to three by three gives $t\ge2(g-3)+6=2g$.

For several blocks, split the original products into connected components of their vector matroid. A component with factor dimensions $p,q$ costs at least $p+q-1$ dimensions by [Lovitz and Petrov, Theorem 6, p. 11](https://arxiv.org/pdf/2103.15633#page=11), with singletons immediate. See also [Mirandola and Zémor, Theorem 3.3](https://arxiv.org/pdf/1501.06419#page=7) for the coding-theoretic product bound. On the twisted component the map $M\mapsto(M\alpha,M^{\mathsf T}\beta)$ has image dimension at most $p+q-1$ by the shared scalar pairing. If both restricted covectors vanish, the image is zero. The image of the entire twisted span therefore has dimension at most $t$. Choose $\alpha,\beta$ nonzero on each block. Matched blocks alone give $h(2g-1)$ dimensions by reading one column and one row per block.

If $t=h(2g-1)$, every such probe has exactly the image of the matched blocks. Each twisted generator then satisfies $\beta_a^{\mathsf T}(M\alpha)_a=\alpha_a^{\mathsf T}(M^{\mathsf T}\beta)_a$ for each block $a$. Scaling $\alpha_b$ by $\omega$ for $b\ne a$ forces $\beta_a^{\mathsf T}M_{ab}\alpha_b=0$ for every nonzero pair of block probes. All off-diagonal blocks vanish. Each nonzero rank-one generator must then be supported on one matched block, so the one-block estimate gives $t\ge2gh$, a contradiction. Both sides thus contribute at least $h(2g-1)+1$. The resulting candidate bound is

$$
R_A(S^{\otimes n})\ge D+(g-1)(2g-1)+2.
$$

It gives 867 at two copies. This refinement requires review independently of the archived 7B computation.

## Exact local ranks and the upper bound

[Bremner and Stavrou, Definition 1 and Tables 3 and 5](https://arxiv.org/pdf/1112.0298#page=5) already classify the local binary trace tables. Use basis $(1,\omega)$ in all slots except the last, where the basis is $(1,\omega^2)$. The trace of the product is one exactly when the sum of the earlier bits minus the last bit is nonzero modulo three. In lexicographic order this gives the following exact identification.

| Active slots | Binary word | Earlier classification | Rank |
| --- | --- | --- | ---: |
| 3 | 01101011 | Table 3, final row, orbit size 12 | 3 |
| 4 | 0110101110111101 | Table 5, row 30, orbit size 24 | 6 |

Credit these local values to the classification. The 7C Lean proofs supply independent arguments. On each active site a nontrivial ternary character takes both basis values and its remaining values are recovered linearly. Thus the local costs apply to individual conjugate pairs. Exactly $4(g-1)$ flows are supported on triangles. Pricing the zero flow separately and pairing opposite nonzero flows gives $3D-2-6(g-1)$, equal to 67 for one copy. The unrestricted rank might be smaller.

**Accounting for a single copy.** Of the 27 flows, one is zero. Eight run on triangles and the remaining eighteen activate all four sites. Each nonzero pair is counted once. The separate charges are therefore

$$
 1 + (8/2)\cdot 3 + (18/2)\cdot 6 = 67 .
$$

At the lower end, the cut records 27 independent entries. Each of the two projected spans has to carry at least six more dimensions. This gives $27+6+6=39$. The two calculations use different partitions of the information. A decomposition improving on 67 must leave the class of independent orbit decompositions. To certify a smaller cost one could give four binary factor matrices with a common column count $r<67$, reconstruct the full tensor and compare every coefficient. Reducing that certificate to a list of costs on individual orbits would lose precisely the sharing that it must exhibit.

**Editorial disposition.** Keep the earlier enumeration as a cross-check. Attribute the cut, duality, splitting and local trace ingredients directly. State the projected-span argument and the all-copy refinement as written deductions awaiting review. The searches covered the named releases, incidence states, graphical codes, product spaces, finite geometry and binary array classifications. They cannot establish priority or exclude a stronger existing bound under another description of the vertex.
