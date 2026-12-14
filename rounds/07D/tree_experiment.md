# Attachment, Embedding Depth and Arithmetic Width in Ordered Trees

**Paper IX, synthetic study and written proposition.** The [earlier interpretation problem](../07B/7b_language.md) separates a derivation count from a reading of the generated object. The [verified transfer](../07C/Review7C/Language.lean) concerns targets determined by leaf count. Here a change of the query shifts the precision at which a third state coordinate becomes necessary. The [Lean proof](Review7D/PairRigidity.lean) covers two lower bounds for width two, even with non-strict tolerance and transitions indexed by the entire right subtree. The explicit constructions and the passage to arbitrary precision are written arguments. The executable checks finite instances independently of the lower bound.

## A controlled grammar

An input is a particular full ordered binary tree with a single leaf symbol $a$. A fork combines its children in order. Each leaf admits three independent histories with identical visible yield. Forks have a single rule. A tree with $n$ leaves therefore has $f=3^n$ histories. A count sums the hidden choices on the given tree. Distinct bracketings stay distinct inputs.

The count-based interpreter $C$ returns one for even $n$. The structural interpreter $S$ returns one when the path from the root to the first leaf has even length in edges. Each returns zero otherwise. For example, $((aa)a)$ and $(a(aa))$ have three leaves and 27 histories each. Their leftmost depths are two and one. A common outer context can reverse the two structural answers.

A width-$r$ device uses a rational leaf vector $v$, a fixed ordered bilinear operation $B$ on $\mathbb Q^r$ and a linear readout $\ell$. For a chosen target $h$, one scalar $u(t)$ must satisfy

$$
\sup_t |u(t)-h(t)|<1/16,\qquad u(t)-3^{n(t)}\in 2^k\mathbb Z_{(2)}\quad\text{for all }t.
$$

Here $k\ge1$ and the localization consists of rationals with odd reduced denominator. The residue observer has access to the exact output. Choosing three histories avoids the eventual zero residue of $2^n$ at fixed binary precision.

## Exact widths for the two interpreters

**Proposition.** On all finite trees, the least widths for these particular simultaneous tests are

| Interpreter | $k=1$ | $k=2$ | $k=3$ | $k\ge4$ |
| --- | ---: | ---: | ---: | ---: |
| $C$ | 2 | 2 | 2 | 3 |
| $S$ | 2 | 3 | 3 | 3 |

**Constructions.** Encode even and odd by $e_0,e_1$. For $C$ use leaf $e_1$ and the bilinear extension of $B(e_i,e_j)=e_{(i+j)\bmod 2}$. For $S$ use leaf $e_0$ and $B(e_i,e_j)=e_{1-i}$. On any reachable state $x$, $x_0=h$ and $x_0+x_1=1$. For $C$ through three bits, read $x_0+3x_1/65$. Indeed $3^n$ is one or three modulo eight according to parity. For $S$ at one bit, read $x_0+x_1/65$. These errors are at most $3/65<1/16$.

For either query and any $k$, put $Q=1+2^{\max(k,4)}$. Add one coordinate with leaf value $3/Q$ and ordinary multiplication at each fork, yielding $w=(3/Q)^n$. Read

$$
u=\frac{(Q-1)x_0+w}{Q}.
$$

Since $Q\equiv1\pmod{2^k}$, the required residue follows. Since $0<w<1$, the absolute error is at most $1/Q<1/16$.

**Lower bounds.** Write $A_y x=B(x,y)$ for a reachable right sibling $y$ and $A=A_v$. Let $E$ have columns $v,Av$ and let $F$ have rows $\ell,\ell A$. The matrix $FE$ is entrywise within $1/16$ of the identity for $S$, or the exchange matrix for $C$. Both neighborhoods consist of invertible matrices by strict row dominance after permuting columns. Hence width at least two is necessary.

Suppose the width is two, so both $E$ and $F$ are invertible. For $S$ choose any two reachable right siblings $y,z$ and put $P=A_yA_z$. Every application of $P$ adds two left edges. For $C$ take $P=A^2$, adding two leaves. In each case every $FP^jE$ stays within the same entrywise neighborhood for $j\ge0$. It follows that $P^j$ is bounded. The averages $W_N=N^{-1}\sum_{j=0}^{N-1}P^j$ have a convergent subsequence over the reals. Its limit $W$ is invertible because $FWE$ lies in the corresponding closed neighborhood, still strictly dominant after the same permutation. But $(P-I)W_N=(P^N-I)/N\to0$. Thus $P=I$.

For $C$, the leaf and its extension by two right leaves must give the same output. Their multiplicities 3 and 27 differ modulo 16. For $S$, taking $z=v$ gives $A_y A=I$ for every reachable $y$, hence $A_y=A$ because $A^2=I$. The right sibling can then be replaced by any other without changing the state. The trees $(aa)$ and $(a(aa))$ have multiplicities 9 and 27, different modulo four. These contradictions prove the table.

**Why varying the right sibling matters.** On a comb formed by repeatedly appending a single leaf, the first leaf is at depth $n-1$. In that restricted family the two interpreters are complements. A device could therefore use the leaf-count parity automaton with a different readout. Using $x_0/65+67x_1/65$ gives values near zero on even lengths and near one on odd lengths. The residues modulo eight are one and three, respectively, since $65$ is one modulo eight. The relevant issue is whether one can change the sibling without changing the structural target. In the unrestricted grammar that operation forces $A_y$ to be independent of $y$ at width two, so it prevents the residue from tracking a change in sibling size.

## A matched test of the interpreters

Enumerate every ordered context with $q=2,\ldots,10$ leaves before insertion. Replace its leftmost leaf by each three-leaf bracketing. The resulting pair has the same yield, number of histories, total height, unordered shape and unchanged rightmost path. Its leftmost depths are $d+2,d+1$ where $d$ is the insertion depth. Collapsing the fixed three-leaf subtree recovers the context uniquely. No tree appears twice. The number of contexts at each $q$ is the Catalan number $\binom{2q-2}{q-1}/q$. An independent depth check counts the ordered forest of the $d$ right siblings with $m=q-1$ leaves. Its size is $d\binom{2m-d}{m}/(2m-d)$, obtained by extracting $[x^m]T(x)^d$ from $T=x+T^2$.

The devices have fixed tables and use no fitting or labels from the reference or challenge sets. For $k=4$ the program compares a postorder evaluator with a direct scan of the parentheses and a separate enumeration of three choices per leaf. The reference region has $n\le8$ and $d\le2$. The challenges increase size, embedding depth, or both. Depth refers to the insertion site. Total heights overlap across splits.

| Split | Pairs | Trees | Full $S$ | Count | Local | Opposite | Rounded | Damped |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Reference | 45 | 90 | 90 | 45 | 44 | 45 | 29 | 45 |
| Depth | 19 | 38 | 38 | 19 | 10 | 19 | 14 | 19 |
| Size | 4,066 | 8,132 | 8,132 | 4,066 | 4,066 | 4,066 | 2,860 | 4,066 |
| Both | 2,787 | 5,574 | 5,574 | 2,787 | 1,904 | 2,787 | 2,002 | 2,787 |
| Total | 6,917 | 13,834 | 13,834 | 6,917 | 6,024 | 6,917 | 4,905 | 6,917 |

Entries in the six right columns count trees passing both tests against $S$. The count device passes all 13,834 on its own target. Against $S$ any score constant on a pair passes at most one, since the two tolerance intervals are disjoint. Count and opposite-path devices attain this ceiling. A local rule sees the bracketing but ignores the enclosing path, passing both members exactly when $d$ is even. These three controls use the same residue correction. Rounding $u$ to the nearest integer recovers every real label but passes the residue test only for a positive label at $4\mid n$. The damped coordinate $w$ alone preserves all residues and passes only the zero targets in this sample.

At four bits each full output has reduced denominator $17^{n+1}$, reaching 54 bits at twelve leaves. The numerator modulo 17 is $3^n$, so cancellation cannot remove that growth. This is an implementation cost for the displayed construction. The [open storage question B25](../07C/Scope.csv) remains.

Run `python3 rounds/07D/tree_experiment.py` from the repository root. The [output](tree_experiment.txt) records the controls and denominator lengths. Add `--csv cells.csv` to reproduce all 95 size, depth and height cells. These are exact counts on a selected family of paired contexts. There are no independent human subjects or sampled utterances, and no inference about natural-language attachment preferences.
