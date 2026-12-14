"""Independent IX audit. Exact integers and fractions only, no project imports."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import comb
from random import Random


def derivations():
    total = 0
    for n in range(7):
        forests = defaultdict(set)
        for path in product(range(3), repeat=n):
            word = marker = 0
            for i, production in enumerate(path):
                # Each prefix adds a high-order bit to the current word.
                word += (production != 0) << i
                marker += (production == 2) << i
            assert marker not in forests[word]
            forests[word].add(marker)
            total += 1
        assert set(forests) == set(range(2**n))
        for u, ids in forests.items():
            assert ids == {s for s in range(2**n) if s | u == u}
    return total


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def remove(v, orthogonal):
    out = list(v)
    for e in orthogonal:
        coefficient = F(dot(out, e), dot(e, e))
        out = [x - coefficient*y for x, y in zip(out, e)]
    return out


def independent(vectors):
    basis = []
    for v in vectors:
        part = remove(v, basis)
        if any(part):
            basis.append(part)
    return basis


def projections():
    rng = Random(721)
    count = 0
    for n in range(2, 7):
        unit = [[F(i == j) for i in range(n)] for j in range(n)]
        for cuts in product(range(n), repeat=3):
            r = sum(cuts)
            if r >= n:
                continue
            axes = []
            for c in cuts:
                basis = independent([[rng.randint(-3, 3) for _ in range(n)] for _ in range(c)])
                axes.append([remove(u, basis) for u in unit])
            x, y, z = axes
            w = [rng.choice([-4, -1, 0, 2, F(4, 3)]) for _ in unit]
            # Columns of the rectangular compression and of AD(I-Rz).
            a = [[v*t for v in x[i] for t in y[i]] for i in range(n)]
            cols = list(zip(*a))
            discarded = independent([
                [sum(row[i]*w[i]*(unit[j][i]-z[j][i]) for i in range(n)) for row in cols]
                for j in range(n)])
            trace = [dot(v, v) for v in (remove(col, discarded) for col in a)]
            assert all(0 <= c <= 1 for c in trace) and sum(trace) >= n-r
            energy = sum(sum(row[i]*w[i]*z[j][i] for i in range(n))**2
                         for row in cols for j in range(n))
            lower = sum(sorted(u*u for u in w)[:n-r])
            assert energy >= sum(c*u*u for c, u in zip(trace, w)) >= lower
            count += 1
    return count


def weak_approximation():
    # Tolerances stored as absolute squared error budgets, including equality.
    cases = 0
    for n in range(1, 4):
        ids = range(2**n)
        weights = [2**v.bit_count() for v in ids]
        order = sorted(ids, key=weights.__getitem__, reverse=True)
        tail = [sum(weights[i]**2 for i in order[r:]) for r in range(len(ids)+1)]
        assert tail[0] == 5**n
        for k in range(1, n+2):
            modulus = 2**k
            visible = [i for i in ids if weights[i] % modulus]
            assert len(visible) == sum(comb(n, s) for s in range(k))
            for budget in tail[:-1] + [F(x+y, 2) for x, y in zip(tail, tail[1:])]:
                r = max(len(visible), next(i for i, t in enumerate(tail) if t < budget))
                assert r == len(visible) or tail[r-1] >= budget
                q = modulus*2**24 + 1
                # A product uses one unit-vector factor per word block.
                factors = []
                for j, u in enumerate(order[:r]):
                    v = visible[j] if j < len(visible) else None
                    local = []
                    for site in range(3):
                        coeff = []
                        for t in ids:
                            a = (weights[t] if site == 0 else 1) * (t == u)
                            b = (weights[t] if site == 0 else 1) * (t == v)
                            coeff.append(q*a + ((b-a) % modulus))
                        local.append(coeff)
                    factors.append(local)
                loss = 0
                for i, j, l in product(ids, repeat=3):
                    value = sum(a[i]*b[j]*c[l] for a, b, c in factors)
                    error = value - q**3 * weights[i]*(i == j == l)
                    assert error % modulus == 0
                    loss += error*error
                assert loss < budget*q**6
                cases += 1
    # At n=k=1 and squared budget 1 a top-only product fits the reals
    # exactly at threshold but misses the odd entry at (0,0,0).
    dims = list(product(range(2), repeat=3))
    target = [2**i if i == j == k else 0 for i, j, k in dims]
    top = [2*i*j*k for i, j, k in dims]
    difference = [a-b for a, b in zip(target, top)]
    assert sum(x*x for x in difference) == 1 and any(x % 2 for x in difference)
    # If that entry had a nonzero rational value at optimal error, one of
    # the two shifted targets would violate the sharp real bound.
    for value in [F(1, 3), F(-11, 7), F(3, 2**40+1)]:
        assert any(1+2*d*(1-value)+d*d < (1+d)**2 for d in [F(1, 4), F(-1, 4)])
    return cases


def shell(d):
    q = 2**d
    levels = defaultdict(set)
    for digits in product(range(q), repeat=d):
        levels[dot(digits, digits)].add(1 + sum(a*(2*q)**i for i, a in enumerate(digits)))
    pool = max(levels.values(), key=len)
    assert len(pool)*(d*(q-1)**2+1) >= q**d
    assert max(pool) <= (2*q)**d
    assert all(x+y not in {2*z for z in pool} for x, y in product(pool, repeat=2) if x != y)
    return sorted(pool)


def extras(triples):
    left = defaultdict(set)
    right = defaultdict(set)
    spans = set()
    for x, y, z in triples:
        left[y].add(x)
        right[y].add(z)
        spans.add((x, z))
    return {(x, y, z) for y in left for x in left[y] for z in right[y] if (x, z) in spans} - triples


def extraction():
    count = 0
    for d in [1, 2, 3]:
        pool = shell(d)
        L = (2*2**d)**d
        # Take all starts at the first two sizes, and a sparse selection at d=3.
        for cap in [1, 2, L, L*len(pool)-1]:
            table = {(x, x+s, x+2*s) for x in range(1, min(64, L)+1)
                     for j, s in enumerate(pool) if (x-1)*len(pool)+j < cap}
            assert table and not extras(table)
            count += 1
    assert extras({(x, x+s, x+2*s) for x in range(1, 6) for s in (1, 2, 3)})
    return count


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    print(f"IX checked {derivations()} derivations and {projections()} exact mixed projection tests.")
    print(f"IX checked {weak_approximation()} simultaneous approximants and {extraction()} triangle samples.")
    print("IX rejected the real-only threshold product and an arithmetic progression with spurious triangles.")
