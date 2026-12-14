"""Embed the reviewed implementations and selected Lean passages verbatim."""
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
# Use line intervals only for formal extracts. Computational studies print the runnable file.
DATA={
"I":[
("Affine observations at two kinds of precision","07E/affine.py",r"""
The independent inputs are a prime, a copy number and a precision. The code constructs the matrix by evaluating each incidence predicate. Neither the orbit decomposition nor a precomputed normal form enters the elimination. The column Gram test compares two distinct points with a repeated point. If a direction has been omitted or counted twice, this check fails before the precision scan.

The loop chooses a pivot of least valuation in the current block. Its unit part has an inverse at the full modulus. After normalizing the pivot, its column can be cleared without any division by a nonunit in the coefficient ring. The quotient used on an integer representative solves a divisibility equation. The pivot row can then be cleared by column operations without further changes in the remaining block. Dropping the cleared row and column records that elementary factor exactly once. The real test separately consumes spectral energy, using a strict threshold even at an integer tie."""),
("A gauge boundary with missing rows","03/tensor/check_rows.py",r"""
This experiment starts from raw assignments and computes the visible word, then repeats the calculation on two copies. Rank is measured after binary reduction. The elimination uses an integer as a packed row, so addition is exclusive or. The code enumerates the nonempty sets of visible rows. It tests the joint price restriction separately from single-cut projections. A successful check on all tested subsets is a certificate for this boundary size only.

In the two-copy case there are nine row labels, hence 511 nonempty masks. A completion of a partial table must agree on every cell in each of its selected rows. The control with free choices on individual cells tests a different observation. The two experiments should be distinguished before interpreting a cut failure."""),
("Compatible free states","07B/7b_realization.py",r"""
The first comparison is on basis tuples for a unary transition and a binary operation. The subsequent search varies the linear comparison imposed on a fixed device. It is important to include the preparation in the comparison. A map with image in the maximal ideal cannot send an arbitrary lift to a primitive low preparation.

In the small matrix searches, the quantifier is over all admitted lifts or over the stated companion form. The latter is a reduction that requires a proof if used outside the enumerated class. The last control allows a new free cover and exhibits the danger of identifying a minimum with deletion of a fixed coordinate."""),
("Joint interval and circle test","07B/7b_closure.py",r"""
An interval recurrence and a logarithmic derivative constraint are imposed on the same unknown coefficients. The solver chooses a pivot by its divisibility, so the computation covers prime powers. The constant equations that remain after elimination must all vanish. Testing rank over the residue field alone would miss an inconsistency at higher precision.

The smallest comparison enumerates binary sources and checks proposed dimensions from zero to two. The larger comparisons use the explicit positive family. Loop-only and joint minima are computed in separate runs. In particular, the output for $p=2,N=3,K=3$ has joint profile $(1,13,25,25)$ and loop profile $(1,9,17,25)$ across the first four precisions."""),
("The price of an affine readout","07D/readout_test.py",r"""
The executable imports the preceding congruence solver by its relative path. It constructs the transitions and reads the powers first. This removes the risk of merely substituting the claimed minima back into their own formulas. The first row of experiments scans every candidate dimension up to the source size, while the larger cases check the asserted threshold and its predecessor. The closed observations stay fixed when the last readout changes."""),
("Projection onto a reachable state space","07C/Review7C/Contexts.lean",r"""
Read this extract with the distinction between the declared carrier and its reachable submodule in mind. A pair of runs is indexed by a single tree. The projections of the span of those pairs are exactly the spans of the individual runs. Consequently the second projection covers its entire carrier precisely when that device is reachable. The ambient scalar ring is common in this lemma. Applying it to mixed precision needs the separate scalar restriction and lifting argument.""",70,123),
("Comparison on all generated trees","07C/Review7C/Precision.lean",r"""
The relation is a statement about every input to the table, including inputs produced by different subtrees. The tree induction proves that the comparison is still valid after arbitrarily many constructors. The high device has a redundant coordinate used differently by two maps. Keeping the two maps separate prevents a dimension claim about an abstract quotient from being read as a coordinate projection of a fixed implementation.""",8,102),
("Finite windows with an explicit derivative test","07C/Review7C/Windows.lean",r"""
The first result propagates congruences for the two coefficient sequences. Inspect the start of the index range for the trace equation. A zero-length cycle would impose a width constraint that this experiment does not request. The second result gives uniqueness of the trace residues compatible with the fixed coefficients. The determinant identity relating an arbitrary transition to these coefficients is an extra mathematical input.""",115,162),
("The degree obstruction from sampled traces","07C/Review7C/ClosureSteps.lean",r"""
The sampled equation is converted to a cleared recurrence using consecutive differences. The cancellation loses the specified powers associated with the spacing. The final theorem assumes the sampled identity and the vanishing conditions. It does not infer them from a verbal description of a stochastic source. Compare the hypotheses with the determinant calculation in the main argument before using the numerical degree bound.""",243,315)
],
"V":[
("A random duration and a persistent clock","07E/durations.py",r"""
The generator first builds a three-row moment matrix and takes alternating cofactors. Removing the common integer divisor before separating signs yields two probability laws with the same single-use observables. Repeated observations distinguish them when the duration is held fixed. The second calculation constructs inverse polynomials directly. It reports a coefficient norm, which measures worst-case amplification of errors in the moment readings. It does not estimate the frequency of those errors in a laboratory."""),
("Reconstructing the vertex over the smaller field","07B/7b_rank.py",r"""
The calculation presents two independent tests. First it evaluates integral multilinear formulas in the quadratic extension. Second it enumerates normalized frames for the projected obstruction at one copy. Each factor has 75 frames. Inspect the possible ranks after twisting for the five-generator case. This finite enumeration complements the argument using lines in the four-element projective plane.

The printed analytic lower column here is the preliminary product-space estimate. At one copy the subsequent one-block argument raises 37 to 39. The two-copy generalization requires an additional written step. The original output is retained so that the successive arguments remain distinguishable."""),
("Pricing conjugate pairs separately","07B/7b_rank_audit.py",r"""
The search packs binary arrays in integers. A sum in the label field is represented by exclusive or. Splitting a search path into two shorter paths tests lengths beyond a single enumerated ball. At three active slots the radius-three ball fills the 256 arrays. At four slots the target first admits length six. These local values also occur in the classification cited in the vertex derivation. Their use in a sum over orbits assumes that each orbit is implemented separately."""),
("The cost of changing a line in a sum","07D/mixture_test.py",r"""
A graph with one selected line contributes to a common numerator and denominator. Combining already divided answers would implement a different measurement. Here zero-boundary row classes are obtained from explicit flows. A reference calculation alters the length exponent before summing. The comparison then uses the small collection of reduced polynomials at the same boundary momenta.

Check the number of legal placements independently. Each of the seven order-two types admits four choices, giving $4^7$ placements per factor. The signed tests add configurations involving the sixth-order graph. Even total mass is excluded from the normalization check. The experiment makes no statement about a sum over arbitrary continuum geometries."""),
("A channel measured in several bases","07D/probe_test.py",r"""
The two laws are constructed on 81 Weyl labels. Coset masses implement the allowed bases. Powers are tested both by composition of error laws and by character coordinates. Modular powering is essential at the largest requested depth. It computes a residue at a specified precision, with a separate check that the first failing digit lies within that precision.

The final binomial comparison is a statistical test on fresh independent channel uses. It neither recovers an arbitrary channel from finitely many observations nor estimates all of its rational coefficients. Its two candidate laws and the decision threshold must be fixed before the test."""),
("The dimension of a projected block","07D/Review7D/Arc.lean",r"""
The theorem called \code{six} uses nine independent products after a twist of one factor. The projection argument forces a triple into the kernel and shows that the remaining image has dimension three. The second theorem imports both projection witnesses and the cut-rank comparisons as hypotheses. These assumptions locate precisely the part of the tensor reduction that requires the written Fourier argument.""",251,300),
("One price for each flow orbit","07C/Review7C/Rank.lean",r"""
A ternary triple indexes the free flow coordinates. The relation between a flow and its opposite is handled before charging for active slots. In this excerpt \code{feasible} is the constraint defining the separate-price model. Any proof for the unrestricted tensor rank must allow sharing between different members of that enumeration.""",195,277),
("Three readings and the ceiling","07D/Review7D/Profiles.lean",r"""
The profile uses an optional finite ceiling. A masked offset may be unrecoverable, even though every prediction of the profile is determined. The three-depth theorem is a functional identification statement. It takes an upper bound on finite ceilings as an argument. The arithmetic denominator promise supplies a way to meet that argument once a nonzero coordinate witness has been obtained.""",10,152)
],
"IX":[
("Optimal storage for a late query","07E/late_queries.py",r"""
The calculation accepts an integer measure on masks and query positions. Every row can have its own mass, and zero rows are allowed. The first solver enumerates sets of possible decoded answer vectors. The second enumerates partitions of the input masks, calculating the best representative independently for each query. They agree on all three-position checks. The four-position table uses the first solver with exact integer losses and rational normalization.

Integers denote masks in increasing order with position zero at the low bit. The first optimal codebook in lexicographic order is returned. A different ordering can change the printed representative without changing the minimum. The enumeration does not optimize a training objective or use a fitted lexicon."""),
("Generating productions and checking cuts","03/language/check_language.py",r"""
This calculation starts from the derivations of the finite grammar. It tabulates coincidences by the visible output and tests the chain and triangle descriptions separately. The arithmetic tests track powers of two in the diagonal coefficients. The projection calculation bounds the energy left by removing a specified number of slices. A separate calculation counts the coefficients outside an integer window and verifies a tail estimate without rounding its endpoints."""),
("A finite implementation of the periodic filter","07B/7b_language.py",r"""
The image of a residue table is enumerated over its actual ring. Counting its elements before and after multiplication by $p$ gives the number of primitive generators. The code checks the scalar correction to a periodic candidate, its congruence at all tested steps, and an analytic geometric bound for the tail. It also contains cases with different arithmetic observations of the same real interpreter. The general all-length result depends on the recurrence proof."""),
("Denominators in an exact implementation","07D/height_test.py",r"""
For the pulse family the program searches odd denominators for an admissible reduced ratio. At each input index it compares two implementations. One uses a persistent scalar transition. The other stores the finite exceptional prefix in a shift and has a periodic tail. The measured bit count belongs to the reduced output denominator. It excludes the descriptions of the matrices, temporary numerators and the parse forest."""),
("Tree pairs with a common count","07D/tree_experiment.py",r"""
The tree generator chooses a context and inserts one of two bracketings into its first leaf. The resulting pair shares a surface string and a count. On the structural query its two target bits are opposite. The evaluator is checked against direct measurements of the parenthesis string. The split variables are fixed before scoring. In particular, the reference examples are never used to fit the displayed devices.

The program tests both the real answer and the residue of the same scalar. Passing one condition cannot compensate for failing the other. An optional table groups the counts by the size, depth and height of the examples, retaining the information needed to audit each paired comparison."""),
("A forest with indexed marks","07D/attachment.py",r"""
This implementation computes the histogram and the per-port verb counts by independent recursions. At three and seven ports it compares each mask with explicit rule histories. At fifteen ports it uses the product formula for each derivative. A distinct calculation reconstructs messages from a Hamming code. Raw cue bits can serve every query at full budget, so the coding comparison is meaningful at the reduced budget.

The three-position weighted control scans every ordered pair of response vectors. It compares their best risk with the formula in the text for 231 query laws. The final amplitude calculation keeps the observable fixed while changing the preparation."""),
("Transfer from one letter to ordered trees","07C/Review7C/Language.lean",r"""
The index starts at zero on a leaf. Forming a binary node adds one to the sum of its child indices. A linear section of the evaluation map supplies an admissible bilinear rule on the same rational state space. The converse uses a comb. The last control identifies a shape-dependent target to which this equivalence cannot be applied.""",13,102),
("Bounding drift and propagating congruence","07C/Review7C/Language.lean",r"""
The geometric estimate propagates the initial real error at every later index. Its inputs are bounds on the innovation and a polynomial identity. The residue calculation is separate. It uses the additive subgroup in which the differences must lie and the integer coefficients of the recurrence. The formal statements do not by themselves select an optimal divisor or a rational realization under a storage budget.""",225,305),
("Rigidity and the two incompatible pairs","07D/Review7D/PairRigidity.lean",r"""
The formalization indexes transitions by the full right subtree. An ordinary bilinear device induces such a family by insertion of the actual state of the sibling. The proof can therefore use that larger class for the impossibility statement. Pay particular attention to the domain of the accuracy assumption. It covers all finite trees, which permits inserting arbitrarily many consecutive pairs. A bounded experiment alone would not prove the same lower bound.""",93,255)
]}


def experiments(part):
    items=DATA[part].copy()
    extra=HERE/f"{part}_math.py"
    if extra.exists():
        pos=next(i for i,r in enumerate(items) if r[1].endswith(".lean"))
        title,description={
            "I":("Additional tests on the integral constructions",
                 "These calculations check the mathematical appendices on concrete small inputs. Compare the printed elementary factors and the dimensions of the reduced images with the claimed thresholds. A choice of basis or an enumeration order can change the witness, while the corresponding image size is independent of those choices."),
            "V":("Independent counts and a marked diagram",
                 "Compare the rooted enumeration with the expansion in occupation numbers at the same order. Equality is checked at the polynomial level before a value of the attenuation is substituted. A numerical agreement at a single value would give less information. The remaining checks restrict the boundary and the modified line explicitly."),
            "IX":("The marked grammar and its finite controls",
                  "This calculation concerns the specified productions and observation functionals of the mathematical appendices. It can be run independently of the paired-tree and attachment experiments. For comparisons between model sizes, keep the operations at the boundary fixed as the word length varies.")
        }[part]
        items.insert(pos,(title,"07E/"+extra.name,description))
    if part=="V":
        mod="07E/Review7E/Observations.lean"
        items.append(("The hidden clock and the measured moments",mod,r"""
These fourteen Lean statements cover the four-atom identity, the controlled positive perturbations and the variance comparison for finite rational weights. The argument of the moment polynomial is the inverse attenuation. Multiplication by its fourth power clears the negative exponents. The identities compare numerators with common denominators, and the lemma on oddness identifies the cases where cancellation preserves binary precision. The map from the physical experiment to the two characters remains a written derivation. The interpolation theorem for the full clock law has its own direct proof.""",1,len((ROOT/"rounds"/mod).read_text().splitlines())))
    out=[r"""\section{Execution and interpretation}
The listings reproduce the calculations with exact source line numbers. Each Python listing is a file in the \href{\repo}{project repository}. Follow the file link below its heading to the original source. Run it with Python 3.10 or later from a checkout, leaving assertions enabled. Preserve the relative paths for the few tests that import another calculation. The supplied programs use the standard library. All examples are deterministic. A comparison printed as a decimal may be rounded for display.

The Lean extracts at the end of this appendix preserve local hypotheses and are read in the namespace of the linked file. They are parts of complete modules. Use \code{sh verify.sh --external} with the pinned Lean 4.36.0 packages, exporter and independent checkers to repeat the proof audit. A successful replay certifies the stated implications. Passing the input assumptions from a model to a formal theorem still requires a mathematical argument. The examples introduced in the methods appendix are written and computational results unless a specific statement is identified.
"""]
    for i,(title,path,note,*region) in enumerate(items,1):
        src="rounds/"+path
        lines=(ROOT/src).read_text().splitlines()
        a,b=region or (1,len(lines))
        assert 0<a<=b<=len(lines)
        block="\n".join(lines[a-1:b]).rstrip()
        assert "𝔽" not in block
        link=src+(f"#L{a}-L{b}" if region else "")
        out.append(r"\Needspace{13\baselineskip}"+"\n"+rf"\section{{{title}}}"+"\n"+
                   rf"{{\small\sffamily\href{{\repo/blob/main/{link}}}{{\code{{{src}}}}}}}\par"+"\n"+
                   note.strip()+"\n"+rf"\begin{{program}}[firstnumber={a}]"+"\n"+
                   block+"\n"+r"\end{program}")
    return "\n".join(out)
