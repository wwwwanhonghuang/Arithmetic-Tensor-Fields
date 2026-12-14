# P00 · A Common Foundation for Arithmetic Tensor Fields

**Round 2 · Stage 1 · 14 December 2026**

Working specification for *Arithmetic Tensor Fields and Quantum Spacetime* and the independent language study.

## Research question

How much internal structure must a model retain to preserve an exact arithmetic constraint while reproducing specified observations? The comparison has content once we name the allowed realizations, what counts as equivalent, the error tolerance and the resource being measured.

For example, consider a finite propagation process between two boundaries. A finer process might reproduce the observed transition after a final decoding, or it might have to restore the complete encoded state so a second block can be attached. Those are different experiments. The first can discard information needed in the second. A useful physical result would explain which requirement a particular laboratory protocol or boundary theory enforces.

## One shared operation

A boundary consists of an ordered collection of typed ports. A local rule assigns a coefficient to a compatible choice of inputs and outputs. We multiply rules that occur together and sum over all labels that become internal. The result is a table with its remaining boundary exposed. Internal labels and alternative histories are counted with their multiplicities. A model must say whether a permutation of its ports preserves an experiment.

This finite construction provides the composition law for three applications.

| Construction | An internal choice | An exposed boundary | Extra information needed |
| --- | --- | --- | --- |
| Finite gauge theory | Edge labels satisfying incidences | Marked holonomies or full gluing labels | Measure, gauge quotient, chosen probes |
| Group field theory | Strand labels and a diagram at fixed order | Identified external strands | Interaction, propagator, graph weights and symmetries |
| Formal language | A rule and a bounded derivation | Ordered terminal positions | Semiring, ambiguity, evaluation and interpreter |

The marked holonomies may forget data needed to glue. A list of terminal tokens may forget alternative parses. The appropriate response in each case is to specify the full interface and the later observation map separately.

## Arithmetic input and observations

The first coefficient ring is the rationals with odd denominator. Every weight has an ordinary rational value and a residue modulo each positive power of two. The two evaluations start from the same exact table. The ring for coefficients is independent of the label alphabet, which may for example have three elements.

An arithmetic tensor field in this project assigns local tensors with a declared integral structure to an allowed family of finite diagrams. A model includes the family, the local fields or dynamical variables, weights, admissible changes of description and boundary measurements. The particular field interpretation must be supplied in each application. The term is a working definition for the project.

Boolean acceptance, natural counts, signed amplitudes and probabilities have distinct meanings. An unweighted count can be sent to the Boolean semiring by a nonzero test, or to parity by reduction. A signed amplitude can cancel. A probability may require a normalization or a quadratic measurement rule. These choices are recorded as part of the model.

## Design decisions

1. **Finite sums first.** An infinite expansion needs its own topology, admissible rearrangements and convergence argument. Truncate histories with a stated rule before reusing the finite calculus.
2. **Counting at the interface.** Any extra factor in the contraction becomes an explicit operator, including a measure or a change of basis. This avoids silently counting a measure twice.
3. **One convention for composition.** Rows encode outputs, columns encode inputs. A preparation has a single input label. An effect has a single output label.
4. **Realization data before optimization.** Name the lattice, operations, cost and admissible equivalence. State whether coarse graining remembers a complete state, a normalized representative or only observations.
5. **Three different geometries.** The combinatorics of a history, the auxiliary Euclidean positions in an arithmetic tensor geometry estimate, and a metric inferred from observations are separate data.
6. **Order in language.** Positions are typed or ordered. Symmetrizing identical particles cannot by itself distinguish every permutation of an utterance.
7. **One definition per use.** A shared definition must type-check in a finite example. Requirements such as positivity, unitarity, a gauge symmetry, a refinement law and existence of a continuum limit belong to the specific model that uses them.

## Scope and decisions for Papers I–IX

The [paper map](Papers.csv) gives each study a concrete input, observation, comparison and excluded inference. Paper IX can use the common composition law independently of the proposed spacetime results.

The next stage records the mathematical definitions, notation, assumptions, interfaces and proof dependencies. The later theorem and audit rounds will decide what can be claimed. No paper draft is part of this specification.
