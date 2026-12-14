"""Per-manuscript editorial classifications and explicit limits on interpretation."""

MSC={
    "book":"15A69, 15B51, 60J10, 81T18, 81P45",
    "I":"15A69, 15A03, 68Q70, 94B05",
    "II":"94A17, 62F03, 62H22, 15A69",
    "III":"15B51, 60J10, 15A03",
    "IV":"60J10, 60J27, 15B51",
    "V":"81T18, 81P45, 15A69, 15B51",
    "VI":"81T18, 60J10, 15B51",
    "VII":"62H22, 62C20, 62F03, 60J10",
    "VIII":"05B25, 05B40, 94B05, 15A03",
    "IX":"68Q70, 68T50, 15A69, 94A17",
}
SCOPES={
    "book": r"""The physical examples test finite models of propagation, composition and inference.
Agreement under a specified refinement leaves open the emergence of a metric, a physical clock
and a continuum law of gravity. The large-order and critical-cutoff arguments in
Propositions~\ref{Vapp:asymptotic} and~\ref{Vapp:wall} remain candidates for specialist review.
The comparisons do not select a preferred theory of quantum gravity.""",
    "I": r"""The term \emph{arithmetic tensor field} names the finite construction defined here.
Its mathematical costs count specific coordinates, indices or operations. A cost acquires
physical meaning through an explicit preparation, measurement and resource model.
The construction leaves open which of these costs, if any, a laboratory can access.
The proposed research programme sets out questions for testing these interpretations.""",
    "II": r"""The bounds depend on the independence of the private random choices and on what the
calibration record certifies. A residue supplied with a table contains information unavailable
from a finite sample of arbitrary real frequencies. Laboratory use would require a source model,
a calibration procedure and a test for drift. The classical bounds alone do not settle the
resources needed by quantum devices.""",
    "III": r"""The state counts refer to an autonomous transition used repeatedly under fixed
preparation and readout maps. A controller that selects a different transition at each step,
or a reset between readings, changes the experiment. The results concern the memory of a
particular stochastic realization. Interpreting hidden states as constituents of a physical
system would require additional observations.""",
    "IV": r"""A refinement map specifies how a coarse preparation sits inside a finer one.
Consistency along a chosen chain and consistency on every possible branch impose different
requirements. The continuous parameter in the completion comes from the prescribed
time coordinate. Inferring a physical clock, a microscopic geometry or a time-independent
generator for a different model would require separate arguments.""",
    "V": r"""The field model has a finite label group and specified boundary probes. Its sums over
colored histories provide a setting in which to test proposals about quantum spacetime.
The large-order estimate in Proposition~\ref{Vapp:asymptotic} and the critical-cutoff
argument in Proposition~\ref{Vapp:wall} are candidates for specialist review. A continuum
limit with gravitational dynamics remains open. No preferred interpretation of quantum
gravity is assumed.""",
    "VI": r"""Subdivision here preserves a specified set of labels and sums the inserted ones.
Changing the normalization or conditioning on a selected event can change the test, even
with the same propagator. A passing result concerns the stated comparison of boundary
observations. Extending it to background independence would require a wider class of
changes of discretization and a consistent account of the physical probes.""",
    "VII": r"""The distance unit is defined by a calibrated transition on a three-arm network.
The inference problem changes if the topology or attenuation law is unknown. A sample
budget presumes independent repetitions and the exact record specified in the theorem.
An experimental use would require checks of calibration, dependence and model fit before
interpreting an inferred link count as a physical length.""",
    "VIII": r"""The apparatus returns a flattening rank for a specified choice of linear probes.
Recovery concerns the relation space visible at the boundary. Extra internal degrees
of freedom can leave every answer unchanged. A reconstruction of a physical interior
would also need an account of how those probes are prepared, how rank is measured
and which interiors are admissible.""",
    "IX": r"""The experiments use finite grammars, explicit interpreters and synthetic inputs.
Success means that a representation preserves specified answers about derivations.
A claim about human comprehension, language acquisition or the performance of a deployed
parser would require independent linguistic evidence. The use of group field ideas in
the construction leaves open competing accounts of syntax and interpretation.""",
}

def setup(part):
    return (r"\newcommand{\classification}{"+MSC[part]+"}\n"+
            r"\newcommand{\localscope}{"+SCOPES[part]+"}\n")
