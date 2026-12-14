#!/usr/bin/env python3
"""Independent adversarial checks of the two papers, with no project imports."""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, lcm


def columns(a):
    return list(zip(*a))


def ident(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def multiply(a, b):
    bc = columns(b)
    return [[sum(x*y for x, y in zip(row, col)) for col in bc] for row in a]


def step(a, x):
    return [sum(u*v for u, v in zip(row, x)) for row in a]


def modular(a, b, q):
    bc = columns(b)
    return [[sum(x*y for x, y in zip(row, col)) % q for col in bc] for row in a]


def power(a, n):
    y = ident(len(a))
    for _ in range(n):
        y = multiply(a, y)
    return y


def contexts():
    # The restricted runs cannot see the distinction that a mixed run sees.
    rotation = (1, 2, 0)
    flag = [1, 0, 0]
    assert flag[1] == flag[2] and flag[rotation[1]] != flag[rotation[2]]
    # First and second intertwining, then equality of all decoded powers.
    encode, decode = (0, 1), (0, 1, 0)
    for t, expected in [((0, 1, 1), (True, False)), ((2, 1, 2), (False, True))]:
        assert all(t[t[i]] == t[i] for i in range(3))
        assert (all(t[i] == i for i in encode),
                all(decode[t[i]] == decode[i] for i in range(3))) == expected
        assert tuple(decode[t[i]] for i in encode) == (0, 1)
    # Test every permitted reduced characteristic polynomial lift at r=2, p=2.
    # Enumerate primitive rows and generate their right orbits without division.
    vectors = list(product(range(4), repeat=2))
    count = 0
    for (a, b), (c, d) in product(vectors, repeat=2):
        if (a+d) % 2 or (a*d-b*c) % 4 != 2:
            continue
        for x, y in vectors:
            if x % 2 or y % 2:
                u, v = x*a+y*c, x*b+y*d
                span = {((h*x+j*u) % 4, (h*y+j*v) % 4) for h, j in vectors}
                assert {(0, 0), (2, 0), (0, 2), (2, 2)} <= span
                count += 1
    assert count == 288
    print("I. Restricted contexts and both split counterexamples pass.")
    print("I. Stable spans checked for", count, "primitive row and transition pairs.")


def solvable(rows, q, p):
    """Solve augmented linear congruences. Strip p only if no unit pivot remains."""
    while q > 1 and rows:
        hit = next(((i, j) for i, row in enumerate(rows)
                    for j, x in enumerate(row[:-1]) if x % p), None)
        if hit is None:
            if any(row[-1] % p for row in rows):
                return False
            rows = [[x//p for x in row] for row in rows]
            q //= p
            continue
        i, j = hit
        u = rows.pop(i)
        inv = pow(u.pop(j), -1, q)
        for i, row in enumerate(rows):
            scale = row.pop(j)*inv % q
            if scale:
                rows[i] = [(x-scale*y) % q for x, y in zip(row, u)]
    return True


def source(p, n, cap, k):
    # Construct the actual stochastic source reduced modulo p^k and take powers.
    cycles, q = p**cap, p**k
    d = 1+n*cycles
    damp, s = pow(1+cycles, -1, q), pow(1+p, -1, q)
    t = [[(1-damp)*pow(d, -1, q) % q]*d for _ in range(d)]
    t[0][0] += damp
    for index in range(cycles):
        start = 1+n*index
        speed = s if index == cycles-1 else 1
        for j in range(n):
            t[start+(j+1) % n][start+j] += speed*damp
            t[0][start+j] += (1-speed)*damp
    assert all(sum(c) % q == 1 for c in columns(t))
    records = {"loop": [], "constant": []}
    if n % 2 == 0:
        records.update({"signed": [], "event": []})
    z = []
    a = ident(d)
    for j in range(2*d+1):
        z.append(sum(a[i][i] for i in range(d)) % q if j else 0)
        records["loop"].append(0)
        records["constant"].append(sum(row[1] for row in a) % q)
        if n % 2 == 0:
            score = sum((-1)**i*a[1+i][1] for i in range(n)) % q
            records["signed"].append(score)
            records["event"].append((1+score)*pow(2, -1, q) % q)
        a = modular(t, a, q)
    return z, records


def windows():
    # Each expected value is tested on both sides of its threshold, including
    # the one-cycle endpoint where the unrestricted loop optimum can be one.
    cases = [
        (2, 1, 3, 1, [1, 1]), (2, 1, 3, 2, [1, 5]),
        (2, 1, 3, 3, [1, 9]), (2, 1, 3, 4, [9, 9]),
        (2, 3, 3, 2, [9, 13]), (2, 3, 3, 3, [17, 25]),
        (2, 3, 3, 4, [25, 25]),
        (3, 2, 2, 1, [1, 1, 4, 4]), (3, 2, 2, 2, [10, 19, 10, 19]),
        (3, 2, 2, 3, [19, 19, 19, 19]), (3, 4, 2, 2, [28, 37, 28, 37]),
        (5, 2, 2, 2, [26, 51, 26, 51])]
    count = 0
    for p, n, cap, k, widths in cases:
        size = 1+n*p**cap
        q = p**k
        z, readings = source(p, n, cap, k)
        assert len(widths) == len(readings)
        for f, expected in zip(readings.values(), widths):
            for d in (expected-1, expected):
                rows = [[f[j-i] for i in range(1, d+1)] + [-f[j]]
                        for j in range(d, d+size)]
                for j in range(1, d+size+1):
                    row = [(z[j-i] if i < j else i if i == j else 0)
                           for i in range(1, d+1)]
                    rows.append(row+[-z[j]])
                assert solvable(rows, q, p) == (d == expected)
                count += 1
    print("I. Direct source powers agree with", count, "width decisions.")


def binary_rank(rows):
    pivots = {}
    for x in rows:
        while x:
            high = x.bit_length()
            if high in pivots:
                x ^= pivots[high]
            else:
                pivots[high] = x
                break
    return len(pivots)


def gauge_and_marks():
    # Each edge value at both ends. Use orbit representatives, no transform.
    raw, proj = {}, {}
    for a, b, c, d, e, f in product(range(3), repeat=6):
        triples = [(a, b, c), (a, d, e), (b, d, f), (c, e, f)]
        for table, base, data in [
                (raw, 27, [9*x+3*y+z for x, y, z in triples]),
                (proj, 9, [3*((y-x) % 3)+(z-x) % 3 for x, y, z in triples])]:
            i, j, k, l = data
            row = base*i+j
            table[row] = table.get(row, 0) ^ (1 << (base*k+l))
    assert (binary_rank(raw.values()), binary_rank(proj.values())) == (81, 27)
    # Group two ternary copies. Delete one of the nine rows at the x site.
    labels = list(product(range(3), repeat=2))
    words = [(x, y, tuple((a+b) % 3 for a, b in zip(x, y)),
              tuple((a-b) % 3 for a, b in zip(x, y)))
             for x in labels[1:] for y in labels]
    for pair in combinations(range(4), 2):
        assert len({(w[pair[0]], w[pair[1]]) for w in words}) == 72
    assert all(len({w[i] for w in words if w[0] == x}) == 9
               for x in labels[1:] for i in (1, 2, 3))
    # Distinguish counts from mark-position queries by direct history summation.
    for q, expected in [(2, [1, 5, 11]), (4, [5, 5, 15])]:
        for r in range(3):
            visible = 0
            for w in product(range(2), repeat=4):
                marks = [m for m in product(range(2), repeat=4)
                         if all(x <= y for x, y in zip(m, w))]
                visible += any(sum(comb(sum(m), j) for m in marks) % q
                               for j in range(r+1))
            assert visible == expected[r]
    print("I. Binary 81/27 cuts, six partial cuts and mark-query widths pass.")


def match_width(edges, cap, modulus):
    """Build actual equality measurements. Count generators by unit elimination."""
    sites = range(4)
    words = list(product(range(2), repeat=4))
    rows = []
    for size in range(cap+1):
        for pairs in combinations(edges, size):
            used = {v for e in pairs for v in e}
            if len(used) < 2*size:
                continue
            free = sorted(set(sites)-used)
            for bits in product(range(2), repeat=len(free)):
                weight = 2**sum(bits)
                rows.append([weight if all(w[i] == w[j] for i, j in pairs)
                             and tuple(w[i] for i in free) == bits else 0
                             for w in words])
    rank = 0
    while modulus > 1 and rows:
        pivot = next(((i, j) for i, row in enumerate(rows)
                      for j, x in enumerate(row) if x % 2), None)
        if pivot is None:
            rows = [[x//2 for x in row] for row in rows]
            modulus //= 2
        else:
            i, j = pivot
            u = rows.pop(i)
            inv = pow(u.pop(j), -1, modulus)
            for i, row in enumerate(rows):
                a = row.pop(j)*inv
                rows[i] = [(x-a*y) % modulus for x, y in zip(row, u)]
            rank += 1
    return rank


def match_and_arms():
    complete = list(combinations(range(4), 2))
    path = [(0, 1), (1, 2), (2, 3)]
    for edges, targets in [(complete, [[1, 7, 8], [5, 15, 16]]),
                           (path, [[1, 4, 5], [5, 12, 13]])]:
        for q, expected in zip((2, 4), targets):
            assert [match_width(edges, b, q) for b in range(3)] == expected
    assert 8**15*9**9 > 20**17 and 17**2*2 > 24**2
    assert 17**2*2 < 26**2

    def law(arms, q):
        # Return the full table and each two-arm marginal by direct summation.
        m = [[3 if x == y else 2 for y in range(3)] for x in range(3)]
        one = pow(7, -1, q)
        m = [[x*one % q for x in row] for row in m]
        tables = []
        for length in arms:
            a = ident(3)
            for _ in range(length):
                a = modular(a, m, q)
            tables.append(a)
        u, v, w = tables
        triples = list(product(range(3), repeat=3))
        full = [sum(u[i][s]*v[j][s]*w[k][s] for s in range(3))*pow(3, -1, q) % q
                for i, j, k in triples]
        pairs = [sum(x for x, abc in zip(full, triples) if (abc[i], abc[j]) == ab) % q
                 for i, j in combinations(range(3), 2) for ab in product(range(3), repeat=2)]
        return full, pairs

    for k, period in enumerate([1, 2, 2, 2, 4, 8, 16, 32], start=1):
        q = 2**k
        assert next(j for j in range(1, q) if pow(7, j, q) == 1) == period
        if period > 1:
            arms = (1, 2, 3)
            full, pairs = law(arms, q)
            alt, same = law([x+period//2 for x in arms], q)
            assert pairs == same and full != alt
            assert law([x+period for x in arms], q) == (full, pairs)
    print("I. Complete and path matching widths and eight calibrated periods pass.")


def stochastic(a, strict=False):
    return (all(sum(c) == 1 for c in columns(a))
            and all(x.denominator % 2 and (x > 0 if strict else x >= 0)
                    for row in a for x in row))


def kernel(j):
    t = F(1, 7**j)
    return [[(1-t)/3+t*(x == y) for y in range(3)] for x in range(3)]


def roots():
    for b, c in [(F(1, 3), F(3, 7)), (F(1, 7), 1)]:
        root = [[F(v, 3) for v in row] for row in
                ((1-b, 1+2*b, 1-b), (1+2*c, 1-c, 1-c),
                 (1+b-2*c, 1-2*b+c, 1+b+c))]
        assert power(root, 2) == kernel(1)
        assert stochastic(root, True) == (c != 1)
    other = [[F(v, 63) for v in row] for row in
             ((37, 16, 10), (12, 12, 39), (14, 35, 14))]
    assert stochastic(other, True) and power(other, 2) == kernel(1)
    # Exceptional odd block, b=3. Build the stationary completion by columns.
    w = [F(2, 15), F(1, 3), F(1, 3), F(1, 5)]
    z = w[:]
    slopes = (F(5, 9), F(81, 175), F(5, 9))
    for i, p in enumerate(slopes):
        z[(i+1) % 3+1] -= w[i+1]*p
        z[0] += w[i+1]*p
    cols = [z]
    for i, p in zip((2, 3, 1), slopes):
        col = z[:]
        col[0] -= p
        col[i] += p
        cols.append(col)
    t = columns(cols)
    assert stochastic(t, True) and step(t, w) == w
    assert power(t, 3) == [[(6*w[i]+int(i == j))/7 for j in range(4)]
                           for i in range(4)]
    print("I and III. Two positive square roots, a signed root and cubic return pass.")


def solve(a, b):
    """Row elimination over the rationals."""
    rows = [[F(x) for x in list(row)+[y]] for row, y in zip(a, b)]
    for i in range(len(a)):
        j = next(j for j in range(i, len(a)) if rows[j][i])
        rows[i], rows[j] = rows[j], rows[i]
        rows[i] = [x/rows[i][i] for x in rows[i]]
        for j, row in enumerate(rows):
            if i != j:
                rows[j] = [x-row[i]*y for x, y in zip(row, rows[i])]
    return [row[-1] for row in rows]


def interpolation():
    # Sample signed coordinates and solve for the observable without inverting M.
    b = [[F(x, 53) for x in row] for row in ((44, 0, 1), (1, 44, 1), (0, 1, 44))]
    x = [1, 0, 0]
    samples = []
    for j in range(37):
        if j % 12 == 0:
            samples.append(x)
        x = step(b, x)
    ell = solve(samples[:3], [1, F(1, 7), F(1, 49)])
    assert all(x.denominator % 2 for x in ell)
    alpha = [F(1, 5), F(2, 5), F(2, 5)]
    s = [[alpha[i]*ell[j]+(i == j)-(i == 0) for j in range(3)] for i in range(3)]
    # For each basis input recover deviations from the stationary distribution.
    w = [F(1, 3)]+[x/3 for x in alpha]*2
    e = columns([[1]+[0]*6, [0]+alpha+[0]*3, [0]*4+alpha])
    l = [[int(i == (j+2)//3) for j in range(7)] for i in range(3)]
    cols = []
    for unit in ident(7):
        tail = []
        for start in (1, 4):
            centered = [unit[i]-w[i] for i in range(start, start+3)]
            tail.extend(step(s, step(b, solve(s, centered))))
        cols.append([w[0]-sum(tail)]+[x+y for x, y in zip(w[1:], tail)])
    t = columns(cols)
    assert stochastic(t, True) and stochastic(e) and stochastic(l)
    rounded = [[round(10**6*x) for x in row[:4]] for row in t[:4]]
    assert rounded == [[900486, 55982, 61589, 34813], [16241, 830601, 964, 2533],
                       [13613, 45579, 852984, 56160], [19903, 18082, 34707, 856738]]
    y = e
    for j in range(37):
        if j % 12 == 0:
            decoded = multiply(l, y)
            target = kernel(j//12)
            assert (decoded == target) == (j <= 24)
            if j == 12:
                assert y != multiply(e, target)
        if j < 36:
            y = multiply(t, y)
    for i, row in enumerate(decoded):
        for j, value in enumerate(row):
            error = value-target[i][j]
            assert error.denominator % 2
            assert (error.numerator % 4 == 2 if i == j else error.numerator % 2 == 1)
    excess = decoded[0][0]-target[0][0]
    assert round(excess*10**12) == 21401592
    print("III. Seven-state interpolation and 36-step error profile pass.")


def cubic_criterion():
    for n in range(1, 169):
        good = []
        for g in range(8):
            x = 1
            for j in range(2*n):
                x = ((x << 1) & 7) ^ (g if x & 4 else 0)
                if j == n-1:
                    first = x
            if binary_rank([1, first, x]) == 3:
                good.append(g)
        assert bool(good) == (n % 42 != 0)
    perm = [t for t in permutations(range(4)) if t[0] < 2 <= t[2]]
    failures = [t for t in perm if not t[t[0]] < 2 <= t[t[2]]]
    assert (len(perm), len(failures)) == (8, 3)
    print("III. All binary cubics for 168 exponents and the four-state failures pass.")


def companion(a, n):
    """Compute a matrix power in the full matrix ring modulo four."""
    d = len(a)
    b = [[int(i == j+1) for j in range(d-1)]+[-x] for i, x in enumerate(a)]
    y = ident(d)
    while n:
        if n % 2:
            y = modular(y, b, 4)
        n //= 2
        if n:
            b = modular(b, b, 4)
    return y


def universal():
    n = 16*lcm(*(2**i-1 for i in range(1, 7)))
    assert n == 156240
    count = 0
    for d in range(1, 7):
        for a in product(range(4), repeat=d):
            b = companion(a, n)
            assert modular(b, b, 4) == b
            count += 1
    assert count == 5460
    rows = [
        (2, [1, 1, 0, 0, 3], [3, 2, 2, 2, 0]),
        (3, [1, 0, 0, 0, 0, 1], [0, 0, 2, 1, 1, 1]),
        (5, [1, 0, 0, 1], [0, 0, 2, 3]),
        (7, [1, 0, 1], [1, 3, 1]),
        (31, [1, 0, 0, 1, 0], [1, 2, 0, 1, 1])]
    for p, a, expected in rows:
        one = ident(len(a))
        assert a[0] % 2 and companion(a, n) == one
        got = companion(a, n//p)
        assert got != one and [row[0] for row in got] == expected
    print("III. Full companion matrices pass 5,460 tests and five prime witnesses.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with Python assertions enabled.")
    contexts()
    windows()
    gauge_and_marks()
    match_and_arms()
    roots()
    interpolation()
    cubic_criterion()
    universal()
