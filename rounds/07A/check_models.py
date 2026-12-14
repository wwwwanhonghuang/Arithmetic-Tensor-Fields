"""Finite controls. Ordinary tensor rank and diamond norm arguments are in the notes."""
from collections import Counter
from itertools import product, combinations
from math import prod
from fractions import Fraction as F


def generators(rows, mod):
    """Minimum number of generators via |image| / |2 image|, for mod a power of 2."""
    cols = len(rows[0])
    image = {tuple(sum(a*b for a, b in zip(r, x)) % mod for r in rows)
             for x in product(range(mod), repeat=cols)}
    twice = {tuple(2*x % mod for x in v) for v in image}
    d = (len(image)//len(twice)).bit_length()-1
    assert 2**d * len(twice) == len(image)
    return d


def contexts():
    single = [(1, 0), (0, 2)]
    joint = [tuple(a*b for a in r for b in s) for r, s in product(single, repeat=2)]
    result = [generators(z, 4) for z in (single, joint, joint + [(1, 0, 0, 1)])]
    assert result == [2, 3, 4]
    for a, b, c, d in product(range(4), repeat=4):
        pair = (a*c, a*d, b*c, b*d)
        partial = (a*c, 2*a*d, 2*b*c, 0)
        assert all((sum(x*y for x, y in zip(row, pair))-t) % 4 == 0
                   for row, t in zip(joint, partial))
    for t, expected in [(F(1, 7), (3, 3)), (F(2, 7), (1, 3))]:
        q = [[t*(i == j)+(1-t)/3 for j in range(3)] for i in range(3)]
        ranks = tuple(generators([[a.numerator*pow(a.denominator, -1, m)
                                   for a in row] for row in q], m) for m in [2, 4])
        assert ranks == expected
    print("I. Free coordinates modulo four for single, product, equality:", result)
    print("I. 256 product inputs and both ternary detector tables passed.")


def vertex():
    edges = tuple(combinations(range(4), 2))
    raw, projected = [], []
    for labels in product(range(3), repeat=6):
        ports = tuple(tuple(t for (i, j), t in zip(edges, labels) if v in (i, j))
                      for v in range(4))
        raw.append((ports[:2], ports[2:]))
        flow = tuple(tuple(t if v == i else -t % 3
                           for (i, j), t in zip(edges, labels) if v in (i, j))
                     for v in range(4))
        if all(sum(f) % 3 == 0 for f in flow):
            projected.append((flow[:2], flow[2:]))
    cross = lambda s: (s[0][1:], s[1][1:])
    assert len(set(raw)) == 729
    assert all(cross(l) == tuple(zip(r[0][:2], r[1][:2])) for l, r in raw)
    assert Counter(Counter(cross(l) for l, r in raw).values()) == {9: 81}
    assert all(len({t[i] for t in projected}) == len(projected) == 27 for i in [0, 1])
    # Check a second way in position space, grouping edges by orbit at each site.
    def orbit(x):
        a, b, c = x
        return ((a-c) % 3, (b-c) % 3)
    pos = Counter((tuple(map(orbit, l)), tuple(map(orbit, r))) for l, r in raw)
    assert Counter(pos.values()) == {3: 243}
    def profile(i):
        groups = {}
        for l, r in pos:
            groups.setdefault((l, r)[i], set()).add((r, l)[i])
        distinct = set(map(frozenset, groups.values()))
        assert len(groups) == 81 and len(distinct) == 27
        assert all(len(s) == 3 for s in distinct) and len(set.union(set(), *distinct)) == 81
    profile(0)
    profile(1)
    # Binary cut-space products. A simultaneous shift on edge 01 permutes
    # the first coordinate in the orbit basis at each of sites 0 and 1.
    def shift(x):
        return ((x[0]+1) % 3, x[1])
    assert all(pos[((shift(u), shift(v)), r)] == count for ((u, v), r), count in pos.items())
    H = tuple(product(range(3), repeat=2))
    supports = [frozenset(x for i, x in enumerate(H) if m >> i & 1) for m in range(1, 512)]
    fixed = [s for s in supports if frozenset(map(shift, s)) == s]
    assert len(fixed) == 7
    distinct = {frozenset(l for l, r in pos if r == col) for col in {r for l, r in pos}}
    for u, v in product(fixed, repeat=2):
        s = frozenset(product(u, v))
        assert all(not (c & s) or c <= s for c in distinct)
    assert len([s for s in fixed if len(s) == 3])**2 == 9
    print("V. Binary cut: 49 nonzero product vectors in a 9-dimensional subspace of 27.")
    print("V. Raw cut: 81 disjoint 3-by-3 blocks. Projected cut: 27 blocks, 27 distinct flows.")
    print("V. Both cut projections distinguish all 27 flows, checked on 729 assignments.")


def trace_control():
    # Check all 16 coefficients of the four-input multilinear trace identity.
    def mul(x, y):
        a, b = x
        c, d = y
        return a*c-b*d, a*d+b*c-b*d
    def pair(x, y):
        a, b = x
        c, d = y
        return (-b*d, -(a-b)*(c-d), -a*c)
    for x, y, z, w in product(((1, 0), (0, 1)), repeat=4):
        a, b = mul(mul(x, y), mul(z, w))
        L, R = pair(mul((2, 1), x), y), pair(z, w)
        assert 2*a-b == sum(L[i]*R[j]*(1, 0, -1)[(i+j) % 3]
                            for i, j in product(range(3), repeat=2))
    print("V. Six-product trace formula: all 16 integral multilinear coefficients agree.")


def channels():
    H = tuple(product(range(3), repeat=2))
    def numerator(x):
        return sum(prod(2+((a-u) % 3 == 0) for a in (*x, 0)) for u in range(3))
    n = {x: numerator(x) for x in H}
    assert Counter(n.values()) == {43: 1, 38: 6, 36: 2} and sum(n.values()) == 343
    # 1, omega and omega² on the integral basis (1, omega).
    roots = ((1, 0), (0, 1), (-1, -1))
    exponents = [(sum(x)-sum(y)) % 3 for x in H for y in H]
    assert Counter(exponents) == {0: 27, 1: 27, 2: 27}
    for m in (1, 2, 3):
        z = tuple(sum(roots[(sum(x)*m) % 3][i] for x in H) for i in range(2))
        assert z == ((9, 0) if m == 3 else (0, 0))
    dist = {(a, b): int(a == b == 0) for a, b in H}
    tested = 0
    for m in range(1, 66):
        dist = {(a, b): sum(n[x, y]*dist[(a-x) % 3, (b-y) % 3] for x, y in H)
                for a, b in H}
        den = 343**(m-1)
        assert sum(dist.values()) == 343*den
        for k in range(1, 17):
            mod = 2**k
            classical = all((dist[h]-den*n[h]) % mod == 0 for h in H)
            # A matrix unit's translates have distinct supports. Only its phase class matters.
            coherent = all((dist[h]*roots[e*m % 3][i]-den*n[h]*roots[e][i]) % mod == 0
                           for e in set(exponents) for i in (0, 1) for h in H)
            assert classical == (pow(7, m-1, mod) == 1)
            assert coherent == (classical and (m-1) % 3 == 0)
            tested += 1
    print(f"V. {tested} classical and coherent precision tests passed on the gauge quotient.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use Python with assertions enabled")
    contexts()
    vertex()
    trace_control()
    channels()
