"""Exact checks for VII and VIII. Run with Python 3.10+ and no external packages."""

from fractions import Fraction
from functools import lru_cache
from itertools import combinations, product
from math import prod

Q = 3
PAIRS = ((0, 1), (0, 2), (1, 2))


def ternary(n):
    return product(range(Q), repeat=n)


def h(x):
    return 2 if x % 3 == 0 else -1


def order(k):
    return 1 if k == 1 else 2 ** max(1, k - 3)


def residue(x, k):
    return x.numerator * pow(x.denominator, -1, 2**k) % (2**k)


@lru_cache(None)
def star(arms):
    d = tuple(arms[i] + arms[j] for i, j in PAIRS)
    s = sum(arms)
    # Sum the three central labels independently of the Fourier formula.
    table = []
    for x in ternary(3):
        mass = sum(prod(Fraction(1 + h(a - c) * Fraction(1, 7**l), 3)
                        for a, l in zip(x, arms)) for c in range(3)) / 3
        formula = 1 + sum(Fraction(h(x[i] - x[j]), 7**r)
                          for (i, j), r in zip(PAIRS, d))
        assert mass == (formula + Fraction(h(sum(x)), 7**s)) / 27
        table.append(mass)
    assert sum(table) == 1
    return d, s, tuple(table)


def check_stars():
    for k in range(1, 17):
        t = 1
        while pow(7, t, 2**k) != 1:
            t += 1
        assert t == order(k)
    count = 0
    for D in range(2, 11):
        models = [star(a) for a in product(range(1, D), repeat=3)
                  if sum(a) - min(a) <= D]
        for k in range(1, 9):
            M = order(k)
            groups, signatures = {}, {}
            for d, s, table in models:
                key = tuple(residue(x, k) for x in table)
                signature = tuple(x % M for x in (*d, s))
                assert signatures.setdefault(signature, key) == key
                group = groups.setdefault(key, [])
                if group:
                    assert group[0][0] == signature
                group.append((signature, d))
            # Multiply all correlations by 7**D to compare integers.
            gap = min((max(abs(7**(D-a) - 7**(D-b)) for a, b in zip(u, v))
                       for g in groups.values()
                       for (_, u), (_, v) in combinations(g, 2)), default=None)
            assert gap == (7**M - 1 if M <= D - 2 else None)
            count += 1
    return count


def combine(coeffs, rows):
    return tuple(sum(x*y for x, y in zip(coeffs, col)) % Q for col in zip(*rows))


def span(rows, n):
    return {combine(x, rows) for x in ternary(len(rows))} if rows else {(0,)*n}


def unit(n, j):
    return tuple(int(i == j) for i in range(n))


def all_codes(n):
    # Each reduced row echelon form gives one code.
    for d in range(n + 1):
        for pivots in combinations(range(n), d):
            free = [(i, j) for i, p in enumerate(pivots)
                    for j in range(p+1, n) if j not in pivots]
            for values in ternary(len(free)):
                rows = [list(unit(n, p)) for p in pivots]
                for (i, j), v in zip(free, values):
                    rows[i][j] = v
                yield span(rows, n)


def multiply(a, b):
    # F3 or F9 in the basis 1, X with X^2 = -1.
    if len(a) == 1:
        return (a[0]*b[0] % Q,)
    assert len(a) == len(b) == 2
    x, y = a
    z, w = b
    return ((x*z - y*w) % Q, (x*w + y*z) % Q)


@lru_cache(None)
def cover(n, b):
    assert 1 <= b <= n <= 4
    if n == b:
        blocks = [tuple(unit(n, i) for i in range(n))]
    elif b == 1:
        blocks = [(v,) for v in ternary(n) if next((x for x in v if x), 0) == 1]
    elif n >= 2*b:
        d = n - b
        blocks = [tuple(unit(b, i) + multiply(a, unit(d, i)) for i in range(b))
                  for a in ternary(d)]
        blocks += [tuple((0,)*b + u for u in rows) for rows in cover(d, b)]
    else:
        d = n - b
        r = n - 2*d
        common = tuple(unit(n, i) for i in range(r))
        blocks = [common + tuple((0,)*r + u for u in rows)
                  for rows in cover(2*d, d)]
    assert len(blocks) == -(-(Q**n - 1) // (Q**b - 1))
    assert set.union(*(span(rows, n) for rows in blocks)) == set(ternary(n))
    assert all(len(span(rows, n)) == Q**b for rows in blocks)
    return blocks


def gf2_rank(rows):
    pivots = {}
    for x in rows:
        while x:
            i = x.bit_length()
            if i not in pivots:
                pivots[i] = x
                break
            x ^= pivots[i]
    return len(pivots)


def check_code(code, m, b):
    calls = 0

    def deficient(rows):
        nonlocal calls
        if not rows:
            return False
        assert len(rows) <= b
        calls += 1
        # Form the actual nonzero rows of the augmented indicator as bit sets.
        masks = {}
        for j, z in enumerate(code):
            y = tuple(sum(a*x for a, x in zip(u, z)) % Q for u in rows)
            masks[y] = masks.get(y, 0) | (1 << j)
        r = gf2_rank(masks.values())
        assert r == len(masks)
        return r < Q**len(rows)

    live = list(range(m))
    relations = []
    while live:
        n = len(live)
        for local in cover(n, min(b, n)):
            block = [combine(u, [unit(m, i) for i in live]) for u in local]
            if deficient(block):
                break
        else:
            break
        for row in block.copy():
            smaller = [r for r in block if r != row]
            if deficient(smaller):
                block = smaller
        v = block.pop()
        coeffs = []
        for u in block:
            rest = [r for r in block if r != u]
            coeffs.append(next((t for t in range(Q-1)
                                if deficient(rest + [combine((1, -t), (v, u))])), Q-1))
        rel = combine([1] + [-x for x in coeffs], [v] + block)
        relations.append(rel)
        live.remove(next(i for i in live if rel[i]))
    assert Q**(m - len(relations)) == len(code)
    reconstructed = {z for z in ternary(m)
                     if all(sum(x*y for x, y in zip(z, r)) % Q == 0 for r in relations)}
    assert reconstructed == code
    bound = sum(len(cover(n, min(n, b))) + Q*min(n, b) for n in range(1, m+1))
    assert calls <= bound
    if len(code) == Q**m:
        assert calls == len(cover(m, b))


def controls():
    # The three pairwise projections lose the total-length Fourier mode.
    short, long = [[residue(x, 2) for x in star((j,)*3)[2]] for j in [1, 2]]
    assert short != long
    for i, j in PAIRS:
        for a, b in ternary(2):
            assert sum(x-y for z, x, y in zip(ternary(3), short, long)
                       if z[i] == a and z[j] == b) % 4 == 0
    repetition = {z for z in ternary(3) if len(set(z)) == 1}
    zero_sum = {z for z in ternary(3) if sum(z) % 3 == 0}
    assert [len({(x-y) % 3 for x, y, z in code}) for code in (repetition, zero_sum)] == [1, 3]
    for i, j in PAIRS:
        for code in (repetition, zero_sum):
            masks = [sum(1 << (3*z[i]+z[j]) for z in code if z[3-i-j] == x)
                     for x in range(3)]
            assert gf2_rank(masks) == 3
    for m in range(1, 5):
        for b in range(1, m+1):
            assert sum(Q**len(rows)-1 for rows in cover(m, b)) >= Q**m-1
        assert len(cover(m, 1))*(Q-1) == Q**m-1
    print("Controls: pair marginals, cut ambiguity, difference probe and scalar charge.")


def check_codes():
    count = 0
    for m in range(1, 5):
        codes = list(all_codes(m))
        assert len({frozenset(c) for c in codes}) == (2, 6, 28, 212)[m-1]
        for code in codes:
            for b in range(1, m+1):
                check_code(code, m, b)
                count += 1
    return count


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so all checks are active")
    controls()
    print("Exact threshold and residue classification, (D, k) cases:", check_stars())
    print("Exact recovery, (ternary code, width) cases:", check_codes())
