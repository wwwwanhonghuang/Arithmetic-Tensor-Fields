"""Independent exact tests for II-A, II-B and IV-A. Python 3.10+, no project imports."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


TRITS = range(3)
CELLS = list(product(TRITS, repeat=3))
MODULI = (2, 4, 8, 16, 32, 64)


def patch_test():
    """Any factorization through one value kills every two by two minor."""
    checked = 0
    for m in MODULI:
        # Three singleton markers in the first detector vs. the other two.
        raw = [int(x == y == z) for x, y, z in CELLS]
        # Mass excludes a single change. Enumerate *all* balanced pairs.
        for i, j in combinations(range(27), 2):
            for delta in range(1, m):
                v = raw.copy()
                v[i] = (v[i] + delta) % m
                v[j] = (v[j] - delta) % m
                assert (sum(v) - 3) % m == 0
                if m != 2:
                    assert any((v[r+a]*v[s+b] - v[r+b]*v[s+a]) % m
                               for r, s in combinations((0, 9, 18), 2)
                               for a, b in combinations(range(9), 2))
                checked += 1
    # Without the mass requirement the two deletions leave a single product.
    assert (1 - 3) % 4 != 0
    return checked


def law(q, n, weights):
    """Exact probabilities stored as integer numerators and one denominator."""
    table = {(v, c): prod(q-1 + 3*(x == c) for x in v) for v in CELLS for c in TRITS}
    nums = [sum(w*prod(table[v, c] for v, c in zip(block, center))
                for center, w in weights.items()) for block in product(CELLS, repeat=n)]
    den = sum(weights.values()) * (3*q)**(3*n)
    assert sum(nums) == den
    return nums, den


def endpoint_test():
    tested = 0
    for n, length, m in product((1, 2), (1, 2, 4), MODULI):
        N = 3**n
        q = 7**length
        centers = list(product(TRITS, repeat=n))
        target, den = law(q, n, dict.fromkeys(centers, 1))
        if q % m != 1:
            # For these choices the claimed marked target would fail.
            assert any((N*x - den*int(all(a == b == c for a, b, c in batch))) % m
                       for x, batch in zip(target, product(CELLS, repeat=n)))
            continue
        assert all((N*x - den*int(all(a == b == c for a, b, c in batch))) % m == 0
                   for x, batch in zip(target, product(CELLS, repeat=n)))
        # The scale makes the product coupling bound smaller than every cell gap.
        fine = 1 + m*(2*n*den + 1)
        uniform = den//N**3
        assert all(x != uniform for x in target)
        for h in range(N+1):
            d = N-h + int(h % m != 0)
            weights = dict.fromkeys(centers[:d], 1)
            weights[centers[0]] += N-d
            actual, scale = law(fine, n, weights)
            assert sum((x*den-y*scale) % m != 0 for x, y in zip(actual, target)) <= h
            assert all((y*scale - x*den)*(y-uniform) > 0 for x, y in zip(actual, target))
            error = sum(abs(x*den-y*scale) for x, y in zip(actual, target))
            assert error < scale * sum(abs(y-uniform) for y in target)
            tested += 1
    return tested


def moments():
    cases = 0
    for L in range(1, 5):
        q = 7**L
        p, den = law(q, 1, {(x,): 1 for x in TRITS})
        t = F(1, q)
        assert sum(F(x, den) for x, (a, b, _) in zip(p, CELLS) if a == b) == (1+2*t*t)/3
        # Group by identical cell likelihoods. Direct product sums use no random samples.
        groups = sorted(set(p))
        counts = [p.count(x) for x in groups]
        assert sorted(counts) == [3, 6, 18]
        assert all(x % 7 != 0 for x in groups)
        for n in (1, 2, 5, 12, 31):
            second = variation = mass = 0
            for i in range(n+1):
                for j in range(n+1-i):
                    exponents = (i, j, n-i-j)
                    copies = comb(n, i)*comb(n-i, j)*prod(x**k for x, k in zip(counts, exponents))
                    num = prod(x**k for x, k in zip(groups, exponents))
                    mass += copies*num
                    variation += copies*abs(27**n*num-den**n)
                    second += copies*num*num
            assert mass == den**n
            chi = F(27**n*second, mass**2) - 1
            tv = F(variation, 2 * 27**n * mass)
            assert chi+1 == (1 + 6*t**4 + 2*t**6)**n
            assert 4*tv**2 <= chi
            cases += 1
    return cases


def sample_control():
    # L=1. Agreement has null probability 1/3 and alternative 17/49.
    # For 100 trials even the optimal test is ruled out by the second moment.
    assert (1+F(6, 7**4)+F(2, 7**6))**100 < F(13, 9)
    n = 7**4

    def lower(a, b):
        # Exact binomial cdf at the largest count at or below the midpoint.
        term = (b-a)**n
        mass = term
        for j in range(1, n*50//147+1):
            term, rem = divmod(term*(n-j+1)*a, j*(b-a))
            assert rem == 0
            mass += term
        return F(mass, b**n)

    success = (lower(1, 3) + 1 - lower(17, 49))/2
    assert F(7591, 10000) < success < F(7592, 10000)


def column_scan():
    checked = 0
    for Q in (7, 49, 343):
        a = (Q-1)//3
        for q in range(1, Q+1, 2):
            actual = {m: [] for m in MODULI}
            # No symmetry between off-diagonal counts is assumed. Independent
            # relabeling of a column covers all three input labels.
            for x in range(q+1):
                dx = Q*x-q*a
                for y in range(q+1-x):
                    dy = Q*y-q*a
                    dz = Q*(q-x-y)-q*(a+1)
                    total = abs(dx)+abs(dy)+abs(dz)
                    assert total == 2*max(abs(dx), abs(dy), abs(dz))
                    checked += 1
                    if 3*total <= 4*q:
                        for m in MODULI:
                            if dx % m == dy % m == dz % m == 0:
                                actual[m].append((x, y, F(total, 2*q*Q)))
            for m in MODULI:
                expected = []
                if (Q-q) % (3*m) == 0 and 2*q >= Q:
                    expected.append(((q-1)//3, (q-1)//3, F(2*(Q-q), 3*q*Q)))
                assert actual[m] == expected
    # Extrapolation past the tolerance cap. True minimum 5, predicted value 7.
    eta = F(8, 35)
    best = {}
    for q in (1, 3, 5, 7):
        best[q] = min(max(abs(F(x, q)-F(2, 7)), abs(F(y, q)-F(2, 7)),
                          abs(F(q-x-y, q)-F(3, 7)))
                      for x in range(0, q+1, 2) for y in range(0, q+1-x, 2))
    assert best[5] == eta and min(q for q in best if best[q] <= eta) == 5
    assert min(q for q in best if (q-7) % 6 == 0 and 2*(7-q) <= 21*q*eta) == 7
    return checked


if __name__ == "__main__":
    print("II-A balanced two-cell perturbations:", patch_test())
    print("II-A strict improvements at the uniform TV endpoint:", endpoint_test())
    print("II-B exact product moment and TV comparisons:", moments())
    sample_control()
    print("II-B L=1: 100 trials insufficient, 2401 trials pass the midpoint test.")
    print("IV-A columns scanned:", column_scan())
    print("IV-A outside the tolerance cap: minimum 5, extrapolated prediction 7.")
