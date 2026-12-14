# Generating Histories and Interpreting Attachments

**Paper IX.** A calculation may be reused by several interpreters. If a parser has already discarded the histories supporting a possible attachment, can an interpreter still answer a question about that attachment? We examine a case where recovering one binary digit per position is sufficient. We then quantify what happens when the cache is smaller. The proofs concern a specified synthetic grammar. A separate protocol addresses how to test a linguistic application.

## A finite translation of the earlier proposal

[Huang, *Towards Group Field-Theoretical Linguistics*](https://philarchive.org/rec/HUATGF), distinguishes the system generating a structure from the system assigning an interpretation. The [author-hosted text, §§3.3–3.4, Eqs. (22)–(23)](https://huang-wanhong.com/presentations/applications/jst-moonshot/assets/papers/field-theoretical-linguistics.pdf) motivates two design decisions. The equations identify the passages more reliably than page numbers across versions.

First, specify which labels carry order. Creation in a symmetric space with two untagged modes cannot by itself distinguish the two orders of those excitations. In the finite grammar, label the open slots of each rule. Ordered gluing identifies slots and preserves the sequence of boundary positions. Renaming an internal vertex has no effect. Permuting two ports can change an answer. The ordered grammar supplies this extra structure.

Second, separate the counting functional from the interpreter. A history may receive a mark, a sign or a vector of amplitudes. Each selection gives a different observable. A graph of shared computations also needs a convention for independent choices. If a clause has one noun rule and two verb rules, two independent occurrences have four verb–verb histories among nine. Reusing one latent rule twice has two such histories among three. Caching the value of a sum is compatible with independent choices. Reusing a single sampled alternative changes the generative model.

Section 5.1.1 of the earlier proposal uses a Dyson–Schwinger hierarchy to motivate recursion. For a grammar with a leaf and one ordered binary constructor, weighting every vertex by $z$ yields the formal identity $F=z+zF^2$ by decomposition at the root. Each coefficient is finite. Identifying this recursion with a field expansion would require equality of the diagram classes, vertex weights, boundary assignments and automorphism factors. The finite translation here uses the marked diagrams of a grammar. It leaves the field correspondence as a separate mathematical question.

## A query revealed after compression

Use the template “I saw the student with a telescope.” A controlled grammar permits the final phrase to modify either the noun or the verb. Each port $i$ has a binary cue $x_i$ that is available during encoding. For cue zero the rule identities are $N_1,N_2,V_1$. For cue one they are $N_1,V_1,V_2$. Every rule at a given port has the same surface yield. The cue is side information about the allowed rule set. It cannot be inferred from an unchanging string alone.

Concatenate $n$ clauses in order, retaining their boundaries. Resolve the choices independently and mark each verb attachment by its own variable. The packed calculation is

$$
P_x(z_1,\ldots,z_n)=\prod_{i=1}^n (2-x_i+(1+x_i)z_i).
$$

The total is $3^n$. Differentiating once at the all-ones vector gives the number $V_i=(1+x_i)3^{n-1}$ of histories with a verb attachment at position $i$. Multiplication of these positive factors and summation over rule alternatives are instances of [Goodman’s semiring parsing](https://aclanthology.org/J99-4004.pdf). [Chiang and Riley](https://arxiv.org/pdf/2010.12048) supply a more general representation in which a grammar generates factor graphs and inference can avoid enumerating each graph.

After encoding, the decoder receives $n$, the message and an index $i$. The original cues and the forest are unavailable. The target is the majority attachment class, equivalently $x_i$. We score disagreement with that deterministic class. Predicting a random hidden history would incur a different loss even with perfect cue recovery.

The parity of $V_i$ recovers $1-x_i$. Thus $n$ bits suffice for all indexed queries. The port parities recode the cues bijectively and use exactly as much space as storing those cues directly. Fewer bits cannot give zero error, since two distinct masks sharing a message differ at some position. The same lower bound holds if the decoder must preserve $V_i$ modulo any $2^k$ with $k\ge1$, or approximate $V_i/3^n$ uniformly with strict error below $1/6$. The frequency values are $1/3$ and $2/3$. At non-strict tolerance $1/6$ the midpoint works with no cue information.

Putting all $z_i=z$ preserves the entire histogram of the number of verb attachments. It depends only on $w=\sum_i x_i$. Its derivative at one recovers $w$ since $P'_x(1)=(n+w)3^{n-1}$ after identification of the variables. The histograms for masks $01$ and $10$ therefore coincide, while the first indexed query distinguishes them. For uniform masks, a decoder given only this histogram should predict the majority cue of the mask at every index.

## A matched bit budget

Let masks and query positions be independent and uniform. For $n=2^r-1$ put $B=n-r$. Any decoder for a fixed-length $B$-bit message specifies at most $2^B$ binary response vectors. At most that many masks can have zero Hamming loss. Each remaining mask incurs at least one error across its $n$ possible queries. The minimum average error is therefore at least

$$
\frac{2^n-2^B}{n2^n}=\frac1{n+1}.
$$

Randomization cannot beat the bound because fixing all random coins reduces the scheme to a deterministic one. Equality follows from the classical binary Hamming code. See [Hamming (1950)](https://doi.org/10.1002/j.1538-7305.1950.tb00463.x) and [Ghorpade, Example 8.10](https://www.math.iitb.ac.in/~srg/Lecnotes/NotesOnCodes-IIITD.pdf#page=16). The parity-check columns enumerate the nonzero $r$-bit labels. If the input syndrome is nonzero, flip its indicated bit. Send the $B$ data bits of this corrected word. The decoder fills in the parity positions. Every mask is now at distance at most one from the decoded response vector, and each codeword is unchanged. Here the code is used for lossy storage of an uncorrupted mask.

| Ports | Budget $B$ | Total alone | Histogram | First $B$ bits | Hamming | All port parities |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 3 | 1 | 1/2 | 1/4 | 1/3 | 1/4 | 0 |
| 7 | 4 | 1/2 | 11/32 | 3/14 | 1/8 | 0 |
| 15 | 11 | 1/2 | 1619/4096 | 2/15 | 1/16 | 0 |

Only the prefix and Hamming columns use the same budget $B$. The other columns use zero, $r$ and $n$ bits respectively for the varying information when $n$ is known. In particular the histogram exceeds the one-bit budget at length three. Storing raw integer coefficients would cost more than storing their index among the $n+1$ possible histograms. The fixed encoder, decoder and grammar are shared. The budget excludes their descriptions and temporary working memory.

The [executable calculation](attachment.py) checks all 492,440 mask–position queries across the three lengths. At lengths three and seven it independently enumerates every rule history for every mask, including repeated attachment labels. At fifteen ports it compares the packed recurrence with the direct marginal formula on all masks. Additional modular evaluations use all masks at three and seven and every 257th mask at fifteen. The complete grid measures this finite loss exactly. It supplies no sampling confidence interval.

**A three-port example.** A one-bit Hamming message at length three chooses between $000$ and $111$ by majority. On $101$ the decoder answers one at every port, so it misses the middle position. The eight possible inputs give two exact reconstructions and six with a single error. The total loss is $6/24$. A decoder storing just the first bit answers the first question perfectly, then guesses the other two. Its loss under the same distribution is $8/24$.

The ranking can reverse if the query distribution changes. Let the first position have probability $s$ and keep the input mask uniform. Majority has loss $1/4$ at every position by symmetry. Storing the first bit has loss $(1-s)/2$ and wins whenever $s>1/2$. The optimality proof for the uniform case uses equal weight on every mismatched coordinate. A study in which the decoder usually requests the main verb should measure that distribution before choosing its code.

**Exact optimum for a weighted query.** Let the three probabilities be $p_1,p_2,p_3$ and put $p_*=\max_i p_i$. Each one-bit decoder specifies two possible answer vectors. Given a mask, the encoder chooses the closer one in weighted Hamming distance. If the vectors differ on positions $D$, their expected minimum loss for a uniform mask is

$$
 \frac12-\frac12\,\mathbb E\left|\sum_{i\in D}p_i\epsilon_i\right|,
$$

where the $\epsilon_i$ are independent fair signs. This follows by subtracting half the absolute difference from the mean of the two losses. Adding a position to $D$ weakly increases the absolute expectation, since averaging $|x+p_i|$ and $|x-p_i|$ gives at least $|x|$. Complementary answer vectors are therefore optimal. Averaging the eight sign patterns gives $(1+\sum_i|1-2p_i|)/4=\max(1/2,p_*)$ for the expectation. The minimum loss is $\min(1/4,(1-p_*)/2)$. Randomization cannot improve this minimum. The script checks every pair of answer vectors on 231 probability triples with denominator dividing twenty.

## A second interpreter on the same alternatives

Let $a,b$ be the two attachment multiplicities at one port, hence $(a,b)=(2,1)$ or $(1,2)$. A uniformly chosen rule gives verb probability $b/3$. If instead an interpreter uses the amplitude vector $(a,\sigma b)$ with $\sigma=\pm1$, normalizes it and measures the verb projector, the value is $b^2/5$. With a fixed off-diagonal exchange observable the reading is

$$
\frac{(a,\sigma b)\begin{pmatrix}0&1\\1&0\end{pmatrix}(a,\sigma b)^{\mathsf T}}{a^2+b^2}
 =\frac{2\sigma ab}{5}.
$$

Changing the preparation sign keeps both the counts and the diagonal reading fixed. The difference of exchange readings is $8/5$, invisible modulo eight and visible modulo sixteen. The rational normalized density matrix suffices for this check. The sign change holds the observable fixed. Rephasing both the state and observable in the same basis change would preserve the expectation. No linguistic data select these amplitudes. The example identifies the extra input needed to operationalize a quadratic semantic observable.

## A corpus test for a later study

The classical task in [Ratnaparkhi, Reynar and Roukos](https://aclanthology.org/H94-1048.pdf) concerns an annotated attachment. [Blackmore and Stone](https://aclanthology.org/2025.ranlp-1.20.pdf) examine disambiguation in grounded descriptions. These tasks motivate a separate test of whether saving alternatives helps downstream decisions. Their annotations cannot directly validate a stipulated count of derivation histories.

1. Fix the data release, permission to use it, parser version, tokenization and head rules before fitting. Keep two labels for each example, the best annotation-supported head and the set of heads the parser can represent. Report missing heads and genuine ambiguity. Remove no difficult example on the basis of a decoder's performance.
2. Split by source document or scene before extracting repeated clauses. Hold out combinations of verb, object noun and preposition, and stratify by embedding depth. Keep every paraphrase and its matched counterfactual in the same split. Learn weights and coding dictionaries on training data alone. Freeze the expected query distribution before the final test.
3. Compare a majority baseline, a lexical attachment classifier, a one-best parse, a full packed forest and bit-matched summaries. Give each decoder the same late query and record whether the input can be reread. Charge shared parameters separately from per-item bits. Report wall time, peak working storage, denominator lengths and decode failures.
4. Score fidelity to the frozen forest on indexed marginal queries separately from accuracy and log loss against annotations. For paired differences, resample whole source documents or scenes. Report the test size and uncertainty by depth. Treat missing reference analyses as failures of coverage and disclose the conditional results among covered examples.
5. Reject the proposed benefit of arithmetic summaries if they fail to improve the prespecified loss over bit-matched alternatives. If the full forest misses the annotated head, changing the cache alone cannot supply that analysis. If exact recovery of forest queries leaves annotation accuracy unchanged, the finding concerns faithful storage. A claim about human interpretation would need independent behavioral evidence.

The experiments here use constructed trees, masks and rational functions. The corpus protocol has not been run.
