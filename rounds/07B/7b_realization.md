# Free State Dimensions under Compatible Changes of Precision

## Question and model

A designer stores the internal state of an experiment at high precision. A second implementation must accept that state after a linear conversion to a lower precision, continue the experiment and produce the correct readings. Reproducing the answers of each separate device is a weaker requirement. The difference persists even when the conversion need never produce every low state.

Fix a prime $p$, write $R=\mathbb Z_{(p)}$ and $A_k=R/p^kR$ for $k\ge1$. Use a finite set of sorts with a finite signature of preparations, ordered multilinear constructors and linear scalar readouts. At each sort take every finite well-typed tree, with independently chosen children. A complete test terminates in one readout. Assume a reference realization on finite free $R$-modules. Its coefficients have denominators coprime to $p$ and specify all required answers modulo $p^k$.

A free device at precision $k$ assigns $A_k^{d_s}$ to sort $s$ and uses the same operation table at every occurrence of each symbol. Count free coordinates by sort, allowing zero. No faithfulness, positivity or tensor-product equations are imposed. A **strict comparison** from precision $K$ to $k<K$ is a family of linear maps from the high modules reduced modulo $p^k$ to the low modules. They carry the preparations to the low preparations, commute with each constructor on all inputs and reproduce the reduced high readouts on every high state. Surjectivity is optional unless explicitly required. A tower uses these comparisons with composition along successive levels.

The next results are written derivations for review. They do not claim priority. Their statements concern the specified linear cost, separate from arithmetic circuit size, information entropy or a physical count of states.

## Intrinsic states and a single precision

For sort $s$ let $U_s$ be the $R$-span of attainable states, and $E_s$ the span of all effects obtained by inserting a single hole of sort $s$ in a complete test. Both are finite free, being submodules of finite free modules over a principal ideal domain. Write $p^{a_i}$ for the nonzero Smith factors of the evaluation pairing $E_s \times U_s\to R$, suppressing $s$ on the indices. Define

$$
N_s(k)=\{u\in U_s:e(u)\in p^kR\ \text{for all }e\in E_s\},\qquad M_s(k)=U_s/N_s(k).
$$

**Proposition 1.** The modules $M_s(k)$ carry induced operations, and reduction $M_s(K)\to M_s(k)$ gives a canonical surjective tower. At each precision the least free dimensions for all sorts can be realized simultaneously. They are

$$
M_s(k)\cong\bigoplus_{a_i<k}R/p^{k-a_i}R,\qquad
d_s(k)=\dim_{\mathbb F_p}(M_s(k)/pM_s(k))=\#\{i:a_i<k\}.
$$

**Proof.** Replacing one child by an element of $N_s(k)$ gives an output invisible to every context if the siblings are reachable trees. Substitution into a context proves this directly. Multilinearity extends the assertion to their spans. This gives the induced operations. The inclusions $N_s(K)\subseteq N_s(k)$ give the comparison maps. Intrinsically $M_s(k)$ is the span of all columns of observations against all contexts, so it depends only on the answers. Smith reduction gives the displayed decomposition.

In any competing device the reachable span maps onto the observation module by evaluating all contexts. A submodule of $A_k^d$ needs at most $d$ generators, by lifting its inverse image to $R^d$ and reducing a basis. Thus the number of generators of $M_s(k)$ bounds the cost from below. Conversely, lifts of a basis modulo $p$ generate $M_s(k)$, since $M=L+pM$ implies $M=L+p^kM=L$. Choose a free module on these generators. For each constructor, lift its output on every tuple of generators through the chosen cover, and extend multilinearly. Lift preparations and compose readouts with the covers. The covers intertwine the operations, proving correctness by induction. This also produces a free device whose attainable states span the whole free module. Indeed their images span the quotient, the cover induces an isomorphism modulo $p$, and the same finite iteration proves generation. $\square$

The tower has a simple limit. A coordinate of valuation $a_i$ first appears at $k=a_i+1$ and thereafter gains one digit per level. Thus the inverse limit is the completion of $U_s/\bigcap_k N_s(k)$, free of rank equal to the number of finite Smith exponents over the $p$-adic integers. This follows coordinate by coordinate from the defining inverse limit of $\mathbb Z_p$. Reduction of the intrinsic states generally differs from change of scalars. A single exponent 1 gives $M(2)=A_1$, $M(1)=0$ although $M(2)\otimes_{A_2} A_1=A_1$.

## A universal bound for comparing two devices

**Proposition 2.** If the high and low free costs are $h_s$ and $\ell_s$, a new high device of cost at most $h_s+\ell_s$ at each sort admits a strict comparison to the given low device. If the low device is spanned by reachable states, the comparison can be surjective.

**Proof.** Evaluate every tree in the two devices simultaneously. Let $W_s$ be the $A_K$-submodule spanned by these pairs in $A_K^{h_s}\oplus A_k^{\ell_s}$. The second component uses the reduction homomorphism. Independent siblings and multilinearity give closure under the paired operations. At each readout the high value reduces to the low one on all of $W_s$, by linearity from trees. This step uses agreement of every complete test, even though no comparison between the two individual state spaces was given.

Lift $W_s$ by inverse image into $R^{h_s+\ell_s}$. The basis argument above bounds its generator count by $h_s+\ell_s$. Use a minimum free cover over $A_K$ and lift the paired operations as in Proposition 1. Read through the first projection. The second projection gives the comparison because every map to a module killed by $p^k$ factors through reduction. Its image is exactly the low reachable span. $\square$

This construction iterates. Above the largest finite Smith exponent, the exact quotient by all integrally invisible states supplies a fixed-rank integral device. Pair this integral device over $R$ with an already constructed top device on the lower levels, using the same proof with the first component over $R$. The paired span can have torsion from the low component. Lift it by inverse image into the direct sum of the integral free module and an integral free lift of the low state space. This gives a free module of at most their combined rank mapping onto the paired span. Choose a minimum free cover using Nakayama's lemma over the local ring $R$ and lift the operations as above. Reducing this free device at every higher precision yields a compatible tower of bounded dimension. In detail, let $b$ be the largest finite exponent across all sorts, defaulting to zero, and $r_s$ the number of finite exponents. Start with levels $1,\ldots,b$ by successive pairs with single-level optima. Above $b$ the resulting cost is at most $r_s+\sum_{j=1}^{b}d_s(j)$. With $b=0$ use the integral device directly. All comparisons can be onto.

## Exact tradeoff for a cyclic device

**Theorem 3.** For every $a\ge1$, $r\ge2$ and prime $p$ there is a one-sort signature for which the low and high costs at $k=a+1$ and any $K\ge a+2$ have exactly two Pareto-minimal pairs under strict comparison,

$$
(\ell,h)=(r,r)\quad\text{or}\quad(1,r+1).
$$

The same pairs apply if the comparison must be surjective. Both choices extend to towers with zero cost through level $a$ and constant high cost above $a+1$.

**Construction.** Prepare $e_1\in R^r$, use unary $T$, binary $m$ and readout $\lambda$ given by

$$
Te_i=e_{i+1}\ (i<r),\qquad Te_r=p e_1,\qquad
m(x,y)=x_1 y_1 e_1,\qquad \lambda(x)=p^a x_1.
$$

The unary chain reaches each basis state. The effect lattice has rows generated by $p^a e_1^*$ and $p^{a+1}e_i^*$ for $2\le i\le r$. Each occurs by successive unary tests. The span is closed under composing with $T$ and either slot of $m$ with a reachable sibling. Proposition 1 yields dimensions $0,1,r$ in the three successive regimes. The low optimum alone is a scalar device with preparation 1, ordinary multiplication, zero unary map and readout $p^a$.

**Lower bound for any optimal high device.** Suppose $h=r$ and denote its unary matrix by $B$. Let its characteristic polynomial be $X^r+\sum_{i=0}^{r-1}c_iX^i$. The output sequence $y_j$ for $j$ applications of the unary map has, through $2r-1$, just two nonzero entries $y_0=p^a$ and $y_r=p^{a+1}$ modulo $p^{a+2}$. Cayley–Hamilton over the commutative coefficient ring gives

$$
y_{j+r}+\sum_{i=0}^{r-1}c_i y_{j+i}=0.
$$

Taking $j=0$ gives $c_0\equiv-p\bmod p^2$. For $1\le j<r$ it gives $c_{r-j}\equiv0\bmod p$. Consequently, working from now on **modulo $p^2$**, we have $B^r=pU$, with $U$ a polynomial in $B$ and invertible. Indeed choose coefficients lifting $-c_i/p$ modulo $p$. The constant term is 1 modulo $p$, and $B$ is nilpotent modulo $p$. Invertibility modulo $p$ gives invertibility over $A_2$.

In every low device, at its actual precision $a+1$, the preparation is primitive, meaning nonzero modulo $p$. Otherwise every tree with $a+1$ leaves and only binary operations has state divisible by $p^{a+1}$, by multilinearity. Its required value $p^a$ is nonzero modulo $p^{a+1}$. Hence a comparison taking the high preparation to the low one contains a primitive row $v$. Write $N\subset A_2^{1\times r}$ for the span of all rows of the comparison matrix after reduction, including $v$. Intertwining the unary maps makes $N$ stable under right multiplication by $B$.

Let $j$ be largest with $v B^j$ nonzero modulo $p$. Then $0\le j<r$ and $v B^{j+1}=p w$ for a row $w$. Multiply by $B^{r-1-j}$ and cancel $p$ to obtain $w B^{r-1-j}=vU$ modulo $p$. Thus $w B^{r-1}=v B^j U$ is nonzero modulo $p$. The rows $w,wB,\ldots,wB^{r-1}$ are independent modulo $p$. In a nontrivial relation, multiplication by $B^{r-1-i}$ for the least index $i$ of a nonzero coefficient would leave just a nonzero multiple of $w B^{r-1}$. Since $pw\in N$, the submodule $N$ therefore contains $pA_2^{1\times r}$. This latter module needs $r$ generators. Pull it back along the surjection $A_2^\ell\to N$. A submodule of $A_2^\ell$ needs at most $\ell$ generators. Hence $\ell\ge r$. The comparison was never assumed onto.

**Sharp constructions.** The original tables give $(r,r)$ by reduction. For $(1,r+1)$ use the coordinates $(z,w,x_2,\ldots,x_r)$ and interpret $x_1=z+p w$. Prepare $z=1$ with all other coordinates zero. The unary rule sends the first two coordinates to $(0,x_r)$, sets the new $x_2$ to $z+p w$ and shifts the remaining coordinates. For the binary rule on two arguments set

$$
z_{\rm out}=zz',\qquad w_{\rm out}=zw'+wz'+pww',\qquad
(x_i)_{\rm out}=0\quad (i\ge2).
$$

Read $p^a z+p^{a+1}w$. Interpretation recovers the reference operations exactly, and projection onto $z$ after reduction gives the low scalar device on all inputs. This projection is onto. Earlier levels use the zero device. The construction and lower bound prove the stated tradeoff. $\square$

The gap with an optimal high device grows without bound. One extra high coordinate attains Proposition 2 with $\ell=1$. For $p=2,a=1,r=3$, the separate minima are one and three. The two compatible choices cost $(3,3)$ and $(1,4)$. Only the latter permits a switch to a single active coordinate while the computation continues.

## Controls against stronger readings

**Removing the binary rule.** For the same unary chain alone, the original high device maps to a scalar low device by $x\mapsto p^a x_1\bmod p^{a+1}$. Prepare $p^a$, read by the identity and take the unary operation zero. This comparison is not onto. The primitive-row proof still rules out a surjective comparison to a single coordinate. In the full signature the binary rule supplies the primitivity that the unary sequence alone lacks.

**Changing a free implementation.** A different test uses two basis preparations, readouts $p e_1^*,p^2 e_2^*$ and only $Te_2=p e_1$, $Te_1=0$. At precision two projection to the first coordinate fails on $Te_2$. Replace the high preparations by $p e_1,e_2$, the readouts by $e_1^*,p^2 e_2^*$ and the nonzero transition by $T'e_2=p^2 e_1$. Every complete word has its original value. Now ordinary projection at precision two works with low preparations $p,0$, readouts $1,0$ and unary map zero. Failure of one deletion prescription therefore does not establish the obstruction proved in Theorem 3.

## Attribution and further checks

- [Aristote and Petrişan, *Learning Bottom-Up Tree Automata Valued in Monoidal Categories*, Proposition 5, Remark 25 and Theorem 26](https://doi.org/10.1007/978-3-032-22730-0_2) give the categorical context construction including modules. Their principal ideal domain specialization does not cover the zero divisors of $A_k$ for $k>1$. Proposition 1 combines the context construction with elementary module theory and a free cover.
- [Ésik and Maletti, *Simulations of Weighted Tree Automata*, Theorems 9 and 11 and Corollary 12](https://www.informatik.uni-leipzig.de/~maletti/pub/esimal10b.pdf) treat transfer matrices and common simulations via paired states over a common semiring. Proposition 2 adapts this construction to mixed precision, comparing readouts after reduction and counting free coordinates. The paired construction has clear precedent.
- [Rouchaleau and Sontag, *On the Existence of Minimal Realizations of Linear Dynamical Systems over Noetherian Integral Domains*](https://sontaglab.org/FTPDIR/rouchaleau_sontag_minimal_realizations_noetherian_domains_jcss_1979.pdf) distinguish state modules and realization costs in the linear setting. [*Learning Weighted Automata over Number Rings, Concretely and Categorically*, Lemma 13 and Proposition 15](https://arxiv.org/pdf/2504.16596#page=8) address change of coefficients including localization. Reduction modulo a prime power can erase a nonzero submodule and requires a separate argument here.
- Theorem 3 needs a separate priority check. The companion calculations cover the two operations and small matrix obstructions. The general proofs await formal verification.
