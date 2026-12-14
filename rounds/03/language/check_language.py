"""Exact finite checks for Paper IX. Run with Python 3.10 or newer."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb


if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def tables(n):
    """An explicit history expansion independent of the diagonal formula."""
    counts = Counter()
    signed = Counter()
    for history in product(("0", "1a", "1b"), repeat=n):
        word = "".join(rule[0] for rule in reversed(history))
        boundary = (word, word, word)
        counts[boundary] += 1
        signed[boundary] += (-1) ** history.count("1b")
    return counts, signed


def triangles(words, differences):
    """Evaluate (IX.2) from incident-pair labels, including unintended triangles."""
    triples = [(x, x + d, x + 2*d) for x in range(1, 5) for d in differences]
    assert len(triples) >= len(words)
    maps = [{}, {}, {}]
    for (x, y, z), word in zip(triples, words):
        for mapping, pair in zip(maps, ((x, y), (y, z), (z, x))):
            assert pair not in mapping
            mapping[pair] = word
    out = Counter()
    for (x, y), u in maps[0].items():
        for (t, z), v in maps[1].items():
            if y == t and (z, x) in maps[2]:
                out[u, v, maps[2][z, x]] += 2 ** u.count("1")
    return out


def valuation(q):
    assert q
    a, b = abs(q.numerator), q.denominator
    return (a & -a).bit_length() - (b & -b).bit_length()


def annihilator(rows):
    """Rational elimination with valuation-minimizing pivots."""
    mat = [[F(q) for q in row] for row in rows]
    pivots = {}
    for i, row in enumerate(mat):
        if not any(row):
            continue
        j = min((j for j, q in enumerate(row) if q), key=lambda h: valuation(row[h]))
        pivot = [q / row[j] for q in row]
        assert all(q.denominator % 2 for q in pivot)
        for k, other in enumerate(mat):
            mat[k] = pivot if k == i else [q - other[j]*p for q, p in zip(other, pivot)]
        pivots[j] = i
    free = sorted(set(range(len(rows[0]))) - pivots.keys())
    d = [F(1)] * len(rows[0])
    for j, i in pivots.items():
        d[j] = -sum((mat[i][h] for h in free), F(0))
    assert all(q.denominator % 2 for q in d)
    assert all(sum(a*b for a, b in zip(d, row)) == 0 for row in rows)
    assert len(free) >= len(d) - len(rows)
    return d, free


def check_arithmetic():
    # Includes even denominators and dependent rows.
    for items in product((F(0), F(2, 3), F(-1, 2)), repeat=6):
        d, free = annihilator([items[:3], items[3:]])
        for i, j in product(free, repeat=2):
            # A diagonal congruence with valuations 0, 1 and 2 modulo eight.
            entry = sum(a * (int(x == i == j) * 2**i + 8 * F(1+x+2*i-j, 3))
                        for x, a in enumerate(d))
            scaled = entry / 2**i
            assert scaled.denominator % 2
            assert scaled.numerator % 2 == int(i == j)
    # Two nonzero entries modulo four, despite determinant zero modulo four.
    for a, b, c, d in product(range(4), repeat=4):
        assert (a*c % 4, a*d % 4, b*c % 4, b*d % 4) != (2, 0, 0, 2)


def check_projection():
    # Project the length-two weighted diagonal onto complements of three
    # different one-dimensional spaces. Frobenius energies stay rational.
    idx = range(4)
    weights = [1, 2, 2, 4]
    vectors = [(1, 1, 0, -1), (0, 1, -2, 1), (3, 2, 1, 0)]
    residual = []
    energies = []
    for v in vectors:
        den = sum(x*x for x in v)
        p = [[F(a*b, den) for b in v] for a in v]
        residual.append([[int(i == j) - p[i][j] for j in idx] for i in idx])
        energies.append(sum(p[i][i]*weights[i]**2 for i in idx))
    x, y, z = residual
    remaining = sum(sum(weights[t]*x[i][t]*y[j][t]*z[k][t] for t in idx)**2
                    for i, j, k in product(idx, repeat=3))
    assert 0 <= 25 - remaining <= sum(energies)
    assert max(energies) <= max(weights)**2
    assert remaining >= min(weights)**2  # three slices, four entries


def check_windows():
    # Exact membership in the width n^(3/4) window, with integer arithmetic.
    for n in (4, 32, 128, 512):
        for k in (1, n//5, n//2, n, n+1):
            if k == 0:
                continue
            dropped = [t for t in range(n+1)
                       if (5*t-4*n)**4 > 5**4*n**3 and t >= k]
            loss = sum(comb(n, t) * 4**t for t in dropped)
            assert (25*loss)**2 * n <= 16 * 5**(2*n)
            assert all(2**t % 2**k == 0 for t in dropped)


def main():
    for n in range(8):
        counts, signed = tables(n)
        assert len(counts) == 2**n and sum(counts.values()) == 3**n
        assert sum(x*x for x in counts.values()) == 5**n
        for (u, v, w), c in counts.items():
            assert u == v == w and c == 2**u.count("1")
            assert signed[u, v, w] == int("1" not in u)
        survivors = [sum(x % 2**k != 0 for x in counts.values()) for k in range(1, n+2)]
        assert survivors == [sum(comb(n, t) for t in range(k)) for k in range(1, n+2)]
        if n == 4:
            assert survivors == [1, 5, 11, 15, 16]
            words = sorted(u for u, _, _ in counts)
            for k in range(1, 6):
                keep = [w for w in words if w.count("1") < k]
                assert triangles(keep, (1, 2, 4, 5)) == {
                    (w, w, w): 2**w.count("1") for w in keep}
            bad = triangles(words[:12], (1, 2, 3))
            assert any(u != v or v != w for u, v, w in bad)
    check_arithmetic()
    check_projection()
    check_windows()
    print("IX: histories n=0..7, triangle extraction and false triangle, "
          "729 elimination cases, mod-4 rank, projections and windows passed.")


if __name__ == "__main__":
    main()
