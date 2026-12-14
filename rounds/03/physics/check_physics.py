"""Round 3, Papers II and IV. Run with Python 3.10+ without -O."""

from fractions import Fraction as F
from itertools import combinations, product
from math import prod

if not __debug__:
    raise RuntimeError("Assertions must be enabled")


def residue(x, m):
    return x.numerator * pow(x.denominator, -1, m) % m


def common_size(n, h, m):
    return 3**n - h + int(h % m != 0)


def minor_bound(a, m):
    """Any nonzero 2x2 or 3x3 minor mod m certifies real rank."""
    rows = [a[i : i + 9] for i in (0, 9, 18)]
    for x, y, z in combinations(zip(*rows), 3):
        det = sum(x[j] * (y[j-2] * z[j-1] - z[j-2] * y[j-1]) for j in range(3))
        if det % m:
            return 3
    for x, y in combinations(zip(*rows), 2):
        if any((x[j] * y[j-1] - y[j] * x[j-1]) % m for j in range(3)):
            return 2
    return 1


def search_errors(m):
    """Enumerate normalized residue perturbations of all 27 cells, h <= 2."""
    origin = [pow(3, -1, m) * (i in (0, 13, 26)) for i in range(27)]
    best = 3
    for h in range(3):
        for sites in combinations(range(27), h):
            for changes in product(range(1, m), repeat=h):
                if sum(changes) % m:
                    continue
                a = origin.copy()
                for i, v in zip(sites, changes):
                    a[i] = (a[i] + v) % m
                best = min(best, minor_bound(a, m))
        assert best == common_size(1, h, m)


def law(n, t, keep):
    """Collapse the omitted centers into the first retained center."""
    words = list(product(range(3), repeat=n))
    size = len(words)
    kernels = [[prod((1 + (2 if x == y else -1) * t) / 3
                     for x, y in zip(word, center)) for word in words]
               for center in words[:keep]]
    weights = [F(size - keep + 1, size)] + [F(1, size)] * (keep - 1)
    return [sum(w * row[a] * row[b] * row[c] for w, row in zip(weights, kernels))
            for a, b, c in product(range(size), repeat=3)]


def check_laws(n):
    size = 3**n
    t = F(1, 49)
    target = law(n, t, size)
    uniform = F(1, size**3)
    distance = sum(abs(x - uniform) for x in target) / 2
    assert sum(target) == 1
    assert sum(x*x/uniform for x in target) == (1 + 6*t**4 + 2*t**6)**n
    for m in (2, 4, 8, 16):
        original = [residue(x, m) for x in target]
        for h in range(size + 1):
            d = common_size(n, h, m)
            # A power-of-three denominator also permits sampling from fair trits.
            candidate = law(n, F(1, 3**16), d)
            assert min(candidate) >= 0 and sum(candidate) == 1
            assert sum(residue(y, m) != x for x, y in zip(original, candidate)) <= h
            assert sum(abs(x-y) for x, y in zip(target, candidate))/2 < distance + F(1, 10**6)


def search_channels(Q, m):
    """Test every column with odd q <= Q. Permuting the input label gives
    the other columns independently. No symmetry of a competitor is assumed.
    """
    target = ((Q+2)//3, (Q-1)//3, (Q-1)//3)
    trials = [F(j, 12*Q) for j in range(9)]
    actual = {}
    for q in range(1, Q+1, 2):
        allowed = [[v for v in range(q+1) if (Q*v - q*x) % m == 0] for x in target]
        diagonal = set(allowed[0])
        for b, c in product(allowed[1], allowed[2]):
            if q-b-c not in diagonal:
                continue
            a = (q-b-c, b, c)
            err = F(sum(abs(Q*v - q*x) for v, x in zip(a, target)), 2*q*Q)
            if err > trials[-1]:
                continue
            for eta in trials:
                if err <= eta:
                    actual.setdefault(eta, (q, set()))
                    if actual[eta][0] == q:
                        actual[eta][1].add(a)
    for eta in trials:
        lower = 1/(F(1, Q) + 3*eta/2)
        q = Q - 3*m*((Q-lower)//(3*m))
        assert actual[eta] == (q, {((q+2)//3, (q-1)//3, (q-1)//3)})


if __name__ == "__main__":
    for modulus in (2, 4, 8, 16):
        search_errors(modulus)
    print("II: all normalized changes in up to two of 27 cells pass the minor bound.")
    for copies in (1, 2):
        check_laws(copies)
    print("II: all budgets for one and two copies pass residue, TV and normalization tests.")
    for denominator in (7, 49, 343):
        for modulus in (2, 4, 8, 16, 32, 64):
            search_channels(denominator, modulus)
    print("IV: exhaustive column searches confirm 162 minima and uniqueness at each minimum.")
