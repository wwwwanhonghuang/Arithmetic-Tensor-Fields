# Single-line subdivision in every connected marked Wick diagram

**Papers V and VI · Corollary for review.** Fix one connected two-point diagram of Paper V, retaining both external color-zero propagators when vertices are present. Replace any one propagator $e$ by $m>1$ consecutive bare propagators, summing the new labels as in VI. Compare the new boundary matrix with the original one, either directly or after dividing each by its own zero-mode eigenvalue. The comparison excludes the sum over graph types. The extra bivalent vertices implement a change of presentation.

Write $z=1/7$, $T=z^2$, $Y=z^{m-1}$ and $h=\nu_2(Y-1)=h(m)$. Let $P=\{(a,b,c)\in\mathbb F_3^3:a+b+c=0\}$. Let $L$ be the linear space of momentum assignments satisfying all strand, vertex and propagator constraints with arbitrary allowed external momentum $k\in P$. Write $H$ for its subspace at $k=0$. Define $H_e\subseteq P$ by restricting assignments in $H$ to the three slots on $e$. This local space decides the exact raw precision and controls the normalized one.

| $H_e$ | Raw precision | Zero-mode normalized precision |
| --- | ---: | ---: |
| Zero, or a line with a zero slot | $h$ | $h$ |
| The line spanned by $(1,1,1)$ | $h+1$ | At least $\min(2h,h+4)$, exactly $2h$ if $h<4$ |
| The plane $P$ | $h+1$ | At least $h+4$ |

These exhaust the linear possibilities because the three coordinate-zero lines and the constant line are the four lines of $P$. The sixth-order example below realizes the exceptional constant line. The order-two graph in the previous study realizes the full plane. An external propagator has $H_e=0$. Any propagator on an open strand has at least one slot fixed at zero when $k=0$.

## Proof

At a positive vertex use the four rows of
$$
 Q(a,b,c)=((a,b,-a-b),(-a,c,a-c),(-b,-c,b+c),(a+b,c-a,-b-c)).
$$
Assigning the same four rows by color everywhere, including at the conjugate vertices in the common propagator convention of V, gives a global assignment. Each individual row ranges over $P$ as $a,b,c$ vary. Thus the maps $L\to P$ onto the boundary and onto the selected propagator are both surjective. In particular the three slot forms on $L$ are nonzero and pairwise nonproportional. Setting $a=b=0$ and $c=1$ gives a zero-boundary assignment with a nonzero coordinate-zero row on every line of colors one, two and three. None of these lines can have the constant line as its projected space. A search for the exceptional case can therefore be restricted to internal lines of color zero. The bare order-zero diagram has the same properties with the boundary row itself as the selected row.

For each $k$ write $L_k$ for the fiber over $k$. It has size $|H|$, an odd power of three including one. The selected row runs uniformly over a coset of $H_e$ with multiplicity $N=|H|/|H_e|$. Every coset occurs for some $k$ by surjectivity onto the selected row. Write $s$ for Hamming weight, $r(x)$ for the weight on $e$, and $\ell(x)$ for the sum of the weights over all original propagators. Each closed strand alternates two colors and has even length. Each open strand begins and ends with color zero, hence has odd length. It follows that $\ell(x)-s(k)$ is even and nonnegative. Equivalently every positive vertex contributes an even weight sum from its six pairs and the remaining external propagator contributes $s(k)$.

By the Fourier calculation of V the amended eigenvalue is
$$
 z^{s(k)}F_k(T,Y),\qquad F_k(T,Y)=\sum_{x\in L_k}T^{(\ell(x)-s(k))/2}Y^{r(x)}.
$$
The original uses $Y=1$. Both zero-mode denominators are odd units. Entrywise precision equals the minimum eigenvalue precision because the finite Fourier change and its inverse have only odd denominators in $\mathbb Z_{(2)}[\omega]$ with $\omega$ a primitive cube root. The inactive complement of the gauge-invariant modes is zero for both kernels.

**A zero slot on $H_e$.** Divide $F_k(T,Y)-F_k(T,1)$ by $2^h$ and reduce modulo two. Each term contributes $r(x)\bmod2$, the sum of the three nonzero-slot indicators. A slot nonzero on $H$ contributes an even count by equidistribution. If $H_e=0$, choose a boundary whose selected row is $(1,1,1)$, using surjectivity. The resulting count is odd. For a coordinate-zero line, exactly one slot vanishes on $H$ and one can make that slot nonzero at the chosen boundary. Again the count is odd. The zero boundary has even count in both cases, so dividing by the zero mode preserves the first discrepancy.

**Other cases.** The difference between $F_k(T,Y)-F_k(T,1)$ and its value at $T=1$ is divisible by $(T-1)(Y-1)$ over the integers, hence has valuation at least $h+4$ since $\nu_2(T-1)=4$. The same holds for the normalization cross product
$$
 D_k(T,Y)=F_k(T,Y)F_0(T,1)-F_k(T,1)F_0(T,Y)
$$
after subtracting $D_k(1,Y)$, since $D_k(T,1)=0$.

For $H_e=P$, the weights $0,2,3$ have multiplicities $1,6,2$ in the plane. Thus for every boundary
$$
 F_k(1,Y)-F_k(1,1)
 =N[6(Y^2-1)+2(Y^3-1)]
 =2N(Y-1)(Y+2)^2.
$$
The last two expressions expand to $N(2Y^3+6Y^2-8)$. Since $Y+2$ is odd, the raw precision is exactly $h+1$. The polynomials $F_k(1,Y)$ coincide for all $k$, so $D_k(1,Y)=0$ and the normalized lower bound follows. The color-two insertion at $B$ in the single-swap diagram in [the cell comparison](7b_complexes.md) attains $h+4$ for all $m>1$.

For $H_e=\langle(1,1,1)\rangle$, the zero coset has polynomial $N(1+2Y^3)$. Each of the other cosets consists of three permutations of $(0,1,2)$ and has polynomial $3NY^2$. The zero-coset change $2N(Y^3-1)$ has valuation $h+1$. The other change $3N(Y^2-1)$ has valuation at least $h+1$. For a nonzero coset the normalized cross product at $T=1$ is
$$
 D_k(1,Y)=3N^2(3Y^2-1-2Y^3)=-3N^2(Y-1)^2(2Y+1)
$$
of valuation $2h$. It vanishes on the zero coset. Comparison with the $h+4$ correction proves the remaining bounds. This also explains why extrapolating the full-plane cancellation to every closed sector would require an additional argument.

## A realization of the constant line

At order six index the positive and conjugate vertices by $0,\dots,5$. Color zero matches identically except at index zero, where the two external marks replace that matching. For colors one, two and three let the conjugate vertex $i$ meet the positive vertices $p(i),q(i),s(i)$ respectively, with lists of images in order
$$
 p=(3,2,1,0,5,4),\quad q=(0,3,4,2,1,5),\quad s=(4,2,1,5,0,3).
$$
The permutations act transitively. Temporarily joining the marks gives a connected graph, and removing that added edge leaves a path between its ends via the alternating color-zero and color-one cycle. Select the color-zero line at index five.

Write the positive rows as $Q(a_i,b_i,c_i)$ and take $k=(u,v,-u-v)$. Negative vertices read the same zero-color rows as their positive counterparts, including at zero by equality of the external modes. Antisymmetry requires
$$
 a_i=a_{p(i)},\quad b_i=b_{q(i)},\quad
 a_i+b_i=a_{s(i)}+b_{s(i)},\quad c_{p(i)}=c_{q(i)},\quad
 a_i-c_{p(i)}=a_{s(i)}-c_{s(i)}.
$$
These conditions suffice since the last pair of slots then agrees by the zero row sums. The first, second and fourth equations give
$$
 a=(u,A,A,u,B,B),\quad b=(v,J,J,J,J,D),\quad c=(X,Y,X,X,Y,Y).
$$
The third equation at indices zero and three gives $B=u+v-J$ and $D=-J-v$. The fifth at zero gives $Y=X+v-J$. Substitution satisfies all remaining equations for arbitrary $A,J,X$ in the ternary field. Thus at $k=0$ the selected row is $(-J,-J,-J)$, and the constant line occurs. At factors $2,3,5$ respectively the exact pairs of raw and normalized precisions are $(2,2),(5,8),(6,11)$ by summing these 27 terms per mode. In particular the full-plane normalized lower bound fails here at doubling.

## Checks and limits

The companion script enumerates compatible rows directly at both ends of each propagator, checks all connected labeled instances through order three, and compares the two precisions for several subdivision factors. The constant-line calculation has a separate polynomial check and an explicit order-six witness. The derivation uses the per-diagram contraction and Fourier conventions of [Paper V](https://github.com/wwwwanhonghuang/Arithmetic-Tensor-Fields/blob/d6a7dc20f7dc966f4f52565844fdfb21c85a734b/rounds/06/tex/V.tex). This corollary is a written application. There is no inference about interference among graph types or a continuum limit.
