"""A fixed positive transition with three open readouts and one loop series.

The test computes the input sequences from transitions, then calls the Round 7B
linear congruence test for every candidate dimension in the smallest example
and at each proposed minimum and its predecessor for the larger examples.
Run from a checkout with the Round 7B and 7D directories side by side.
"""
from fractions import Fraction
from pathlib import Path
from runpy import run_path

CLOSURE = Path(__file__).resolve().parent.parent / "07B" / "7b_closure.py"


def require(ok, reason):
    if not ok:
        raise AssertionError(reason)


def cyclic(p, N, cycles, delta):
    """(Unmixed transition, signed effect) with an absorbing state at 0."""
    D = 1 + N * cycles
    T0 = [[Fraction(0)] * D for _ in range(D)]
    T0[0][0] = Fraction(1)
    for c in range(cycles):
        start = 1 + N * c
        prob = Fraction(1, 1+p) if c == cycles-1 else Fraction(1)
        for j in range(N):
            T0[start + (j+1) % N][start+j] = prob
            T0[0][start+j] = 1-prob
    row = [0] + [(-1)**j for j in range(N)] + [0] * (D-N-1)
    return [[delta*x + (1-delta)/D for x in a] for a in T0], row


def first_digit(p, delta):
    """A positive stochastic candidate of dimension p+1 at k=1."""
    D = p+1
    B = [[(1+delta)/D - delta*(i == j) for j in range(D)] for i in range(D)]
    return B, [0, 1, -1] + [0] * (D-3)


def readings(data, p, k, lengths, delta, residue):
    """Measure the actual matrices at each length with preparation e_1."""
    T, row = data
    D, m = len(T), p**k
    require(all(x > 0 and x.denominator % p for a in T for x in a), "positivity or denominator")
    require(all(sum(col) == 1 for col in zip(*T)), "column sums")
    event = [Fraction(1+b, 2) for b in row]
    require(all(0 <= x <= 1 for x in event), "invalid event")
    A = [[residue(x, m) for x in a] for a in T]
    e = [residue(x, m) for x in event]
    power = [[int(i == j) for j in range(D)] for i in range(D)]
    const, signed, prob, loop = [], [], [], [0]
    for j in range(lengths+1):
        col = [a[1] for a in power]
        const.append(sum(col) % m)
        signed.append(sum(b*x for b, x in zip(row, col)) % m)
        prob.append(sum(b*x for b, x in zip(e, col)) % m)
        if j:
            loop.append(sum(a[i] for i, a in enumerate(power)) % m)
        require(const[j] == 1 and signed[j] == pow(residue(-delta, m), j, m), "open readings")
        require((2*prob[j]-1-signed[j]) % m == 0, "event conversion")
        if j < lengths:
            cols = list(zip(*power))
            power = [[sum(x*y for x, y in zip(a, b)) % m for b in cols] for a in A]
    return const, signed, prob, loop


def check_case(p, N, K, feasible, residue):
    require(p % 2 == 1 and N % 2 == 0 and N % p and K >= 2, "case assumptions")
    D = 1 + N*p**K
    delta = Fraction(1, 1+101*p**K)
    source = cyclic(p, N, p**K, delta)
    print(f"p={p}, N={N}, K={K}, D={D}. Loop alone, constant, signed, event, stochastic signed/event.")
    for k in range(1, K+2):
        const, signed, prob, loop = readings(source, p, k, 2*D, delta, residue)
        joint = 1 if k == 1 else 1+N*p**min(k,K)
        loop_cost = 1 if k == 1 else 1+(N-1)*p**k if k <= K else D
        signed_cost = 1+p if k == 1 else loop_cost
        event_cost = 1+p if k == 1 else joint
        costs = (loop_cost, joint, signed_cost, event_cost)
        for f, cost in zip(([], const, signed, prob), costs):
            # Padding by a zero state preserves every tested observation.
            dims = range(D+1) if D == 19 else (cost-1, cost)
            for d in dims:
                fits = feasible(f, loop, D, d, p, k)
                require(fits == (d >= cost), f"window test {(p,N,K,k,d,cost)}")
        if k == 1:
            witness = first_digit(p, delta)
        elif k <= K:
            witness = cyclic(p, N, p**k, delta)
        else:
            witness = source
        require(len(witness[0]) == event_cost, "stochastic width")
        observed = readings(witness, p, k, 2*D, delta, residue)
        require(observed == (const, signed, prob, loop), "stochastic witness")
        print(f"  k={k}  " + "  ".join(map(str, (*costs, event_cost))))


def main():
    helpers = run_path(str(CLOSURE))
    for case in [(3,2,2), (3,4,2), (5,2,2)]:
        check_case(*case, helpers["feasible"], helpers["residue"])
    print("All nine finite comparisons and positive stochastic witnesses passed.")


if __name__ == "__main__":
    main()
