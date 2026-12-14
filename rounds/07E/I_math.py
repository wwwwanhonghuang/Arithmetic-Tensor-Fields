"""Finite controls for the mathematical appendices of Paper I.

All matrix reductions and combinatorial tests are exact. The two printed
asymptotic comparisons are numerical illustrations, never decision tests.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, pi, sqrt


def val(x, p):
    """Valuation of a nonzero rational number."""
    x = F(x)
    if not x:
        raise ValueError("zero has infinite valuation")
    a, b = x.numerator, x.denominator
    v = 0
    while a % p == 0:
        a //= p
        v += 1
    while b % p == 0:
        b //= p
        v -= 1
    return v


def residue(x, modulus):
    x = F(x)
    return x.numerator * pow(x.denominator, -1, modulus) % modulus


def integral(x, p):
    return F(x).denominator % p != 0


def eliminate(rows, p):
    """Select row generators by lowest valuation and clear their pivot.

    Each pivot uses integral row operations. The returned rows stay in
    original coordinates. Clearing a pivot row by column operations would
    leave the remaining submatrix unchanged, so the pivot valuations
    are also the nonzero Smith exponents.
    """
    mat = [tuple(map(F, r)) for r in rows]
    assert all(integral(x, p) for row in mat for x in row)
    basis, exponents = [], []
    while mat:
        pivot = min(((val(x, p), i, j)
                     for i, r in enumerate(mat)
                     for j, x in enumerate(r) if x), default=None)
        if pivot is None:
            break
        v, i, j = pivot
        row = mat.pop(i)
        basis.append(row)
        exponents.append(v)
        for k, old in enumerate(mat):
            ratio = old[j] / row[j]
            assert integral(ratio, p)
            mat[k] = tuple(x - ratio*y for x, y in zip(old, row))
            assert mat[k][j] == 0
    assert exponents == sorted(exponents)
    return tuple(basis), tuple(exponents)


def dots(x, y):
    return sum(a*b for a, b in zip(x, y))


def small_diagrams():
    f, g = (1, 2, 4), (3, 1, 2)
    together = sum(f[i]*g[i] for i in range(3))
    fresh = sum(f[i]*g[j] for i, j in product(range(3), repeat=2))
    assert (fresh, together) == (42, 13)
    assert F(fresh, 9) == F(14, 3)
    assert F(together, 3) != F(together, 9)
    # Trace with the two positions of the diagonal weight.
    assert (1*2 - 3*2) % 4 == 0 and (1*2 - 3*2) % 8 != 0
    # Least allowance on a finite family of numerator-total records.
    def guard(family):
        costs = [0]
        for (a, z), (b, w) in combinations(family, 2):
            if a*w != b*z:
                t = min(val(x, 2) for x in (a-b, z-w) if x)
                u = val(a*w-b*z, 2) - val(z, 2) - val(w, 2)
                costs.append(t-u)
        return max(costs)
    for n in range(1, 10):
        powers = [2**i for i in range(1, n+1)]
        assert guard([(z*(5+z), z) for z in powers]) == 0
        assert guard([(a, z) for z in powers for a in (0, z)]) == n
    print("Shared source, weighted closure and finite guard controls passed.")


def diagonal_entries(values):
    return tuple(tuple(v if i == j else 0 for j in range(len(values)))
                 for i, v in enumerate(values))


def state_certificate():
    units = diagonal_entries((1, 1, 1))

    def unary(x):
        return (0, 2*x[0], 2*x[1])

    def binary(x, y):
        return (x[1]*y[1], x[2]*y[2], 0)

    def forward(basis):
        yield from map(unary, basis)
        for x, y in product(basis, repeat=2):
            yield binary(x, y)

    def backward(effects):
        for row in effects:
            yield tuple(dots(row, unary(x)) for x in units)
            for sibling in reached:
                yield tuple(dots(row, binary(x, sibling)) for x in units)
                yield tuple(dots(row, binary(sibling, x)) for x in units)

    def sweeps(initial, extend):
        basis, _ = eliminate(initial, 2)
        log = [basis]
        for _ in range(20):
            enlarged, _ = eliminate([*basis, *extend(basis)], 2)
            log.append(enlarged)
            if enlarged == basis:
                return log
            basis = enlarged
        raise AssertionError("example should already be stable")

    def exps(basis):
        return eliminate(basis, 2)[1]

    def pair(E, U):
        return tuple(tuple(dots(e, u) for u in U) for e in E)

    forward_log = sweeps(diagonal_entries((1, 8, 64)), forward)
    reached = forward_log[-1]
    backward_log = sweeps(diagonal_entries((1, 64, 1024)), backward)
    observers = backward_log[-1]
    assert list(map(exps, forward_log)) == [
        (0, 3, 6), (0, 1, 4), (0, 1, 2), (0, 1, 2)]
    assert list(map(exps, backward_log)) == [
        (0, 6, 10), (0, 1, 8), (0, 1, 3), (0, 1, 3)]
    assert [exps(pair(rows, reached)) for rows in backward_log] == [
        (0, 7, 12), (0, 2, 10), (0, 2, 5), (0, 2, 5)]
    H = pair(observers, reached)
    assert H == diagonal_entries((1, 4, 32))
    assert eliminate(H, 3)[1] == (0, 0, 0)
    f0, f1, f2 = reached
    assert tuple(binary(binary(x, f2), f1)[0] for x in reached) == (0, 0, 32)
    depths = [(sum(a < k for a in exps(H)),
               sum(max(k-a, 0) for a in exps(H))) for k in range(1, 9)]
    assert depths == [(1, 1), (1, 2), (2, 4), (2, 6),
                      (2, 8), (3, 11), (3, 14), (3, 17)]
    print("Forward sweeps", list(map(exps, forward_log)))
    print("Backward sweeps", list(map(exps, backward_log)))
    print("Free width and class logarithm at depths 1 to 8", depths)


def fixed_support():
    # Enumerate all support rectangles of the stochastic 4-by-4 example.
    labels = range(4)
    support = {(i, j) for i, j in product(labels, repeat=2)
               if (j-i) % 4 in (0, 1)}
    subsets = [s for k in range(1, 5) for s in combinations(labels, k)]
    rectangles = [set(product(a, b)) for a, b in product(subsets, repeat=2)]
    assert len(support) == 8
    assert max(len(r) for r in rectangles if r <= support) == 2
    P = [[F(int((i, j) in support), 2) for j in labels] for i in labels]
    assert eliminate(P, 3)[1] == (0, 0, 0)
    print("The stochastic example has rank 3 and maximum positive rectangle 2.")


def polynomial(costs, n):
    row = [1]
    for _ in range(n):
        nxt = [0]*(len(row)+max(costs))
        for i, count in enumerate(row):
            for a in costs:
                nxt[i+a] += count
        row = nxt
    return row


def widths():
    for n in (1, 2, 3, 4, 6, 8, 16):
        row = polynomial((0, 2, 5), n)
        assert sum(row) == 3**n
        assert sum(row[:6]) == 1+2*n+comb(n, 2)
        if n <= 8:
            brute = Counter(map(sum, product((0, 2, 5), repeat=n)))
            assert row == [brute[i] for i in range(len(row))]
        print("n, four width counts", n, *(sum(row[:k])
                                         for k in (3, 6, n, 2*n)))
    for n in (4, 8, 12, 16, 24, 32, 64, 128):
        boundary = n//4
        exact = sum(comb(n, j) for j in range(boundary+1))
        doubled = polynomial((0, 2), n)
        assert exact == sum(doubled[:2*boundary+1])
        assert exact == sum(doubled[:2*boundary+2])
        approx = 1.5*(4/3**0.75)**n / sqrt(2*pi*n*3/16)
        print("Binomial n and leading-term ratio", n, f"{exact/approx:.5f}")

    # At n=8,k=3 the two word sets have disjoint supports.
    words = list(product((2, 3), repeat=8))
    diag = [2**w.count(2)*3**w.count(3) for w in words]
    active2 = [i for i, x in enumerate(diag) if x % 8]
    active3 = [i for i, x in enumerate(diag) if x % 27]
    assert len(active2) == len(active3) == 37
    assert set(active2).isdisjoint(active3)
    e, f = 27*pow(27, -1, 8), 8*pow(8, -1, 27)
    assert (e+f) % 216 == 1 and (e*f) % 216 == 0
    for source in range(len(words)):
        outputs = [0]*len(words)
        for a, b in zip(active2, active3):
            wire = e*(source == a)+f*(source == b)
            outputs[a] = diag[a]*e*wire % 216
            outputs[b] = diag[b]*f*wire % 216
        assert outputs == [(source == i)*x % 216 for i, x in enumerate(diag)]
    print("All 256 input columns pass the 37-register CRT construction.")


def weight(t, f):
    return (1-t)/3 + t*(f % 3 == 0)


def array(t, s):
    return {(x, y, u, v): weight(t, u-x-y)*weight(s, v-x+y)
            for x, y, u, v in product(range(3), repeat=4)}


def flatten(A, cut):
    other = [i for i in range(4) if i not in cut]
    entries = {}
    for labels, value in A.items():
        left = tuple(labels[i] for i in cut)
        right = tuple(labels[i] for i in other)
        entries[left, right] = value
    rows = product(range(3), repeat=len(cut))
    cols = list(product(range(3), repeat=len(other)))
    return [[entries[i, j] for j in cols] for i in rows]


def gauge():
    t = F(1, 7)
    raw = array(t, t)
    # Independent generation by choosing the two fluxes.
    histories = {}
    for x, y, i, j in product(range(3), repeat=4):
        entries = (x, y, (x+y+i) % 3, (x-y+j) % 3)
        histories[entries] = F((2+(i == 0))*(2+(j == 0)), 49)
    assert histories == raw and sum(raw.values()) == 9
    nums = [9, 6, 4]
    assert Counter(49*a for a in raw.values()) == {9: 9, 6: 36, 4: 36}
    print("Four-loop numerator array")
    rows = flatten(raw, (0, 1))
    for row in rows:
        assert sum(row) == 1
        print(*(int(49*x) for x in row))
    for k in range(1, 6):
        print("Modulus, raw, normalized", 2**k,
              *(residue(F(a, b), 2**k) for b in (49, 441) for a in nums))
    for x in range(3):
        free = [[sum(raw[x, y, u, v] for u in range(3))
                 for v in range(3)] for y in range(3)]
        assert eliminate(free, 2)[1] == (0, 0, 0)
    cuts = [(0, 1), (0, 2), (0, 3)]
    for cut in cuts:
        assert eliminate(flatten(raw, cut), 3)[1] == (0,)*9
        cleared = {x: 49*y for x, y in raw.items()}
        assert eliminate(flatten(cleared, cut), 7)[1] == (0,)*4+(1,)*4+(2,)

    parameters = (F(0), F(1), F(1, 7), F(2, 7), F(8, 21), F(-4, 9))
    for t, s in product(parameters, repeat=2):
        A = array(t, s)

        def profile(a):
            return (0, val(a, 2), val(a, 2)) if a else (0,)

        left, right = profile(t), profile(s)
        joint = tuple(sorted(a+b for a in left for b in right))
        smaller = tuple(sorted(left[1:]+right[1:]))[:2]
        expected = [(0,)+smaller]*2+[left, right]
        for j, want in enumerate(expected):
            assert eliminate(flatten(A, (j,)), 2)[1] == want
        for cut in cuts:
            assert eliminate(flatten(A, cut), 2)[1] == joint
    print("All seven cuts checked for 36 choices of face parameters.")


def two_masks():
    # For two copies, pack each two-bit string as an integer from 0 to 3.
    # A word is (q, u, v) with labels (q,u),(q,u),(q,v),(q,v).
    strings = range(4)
    words = list(product(strings, repeat=3))

    def kept(mask, q, u):
        # One bit of mask decides each of the four one-site settings.
        for i in range(2):
            index = 2*((q >> i) & 1) + ((u >> i) & 1)
            if not mask & (1 << index):
                return False
        return True

    small = [w for w in words if kept(7, w[0], w[1]) and kept(7, w[0], w[2])]
    assert len(small) == 25
    all_terms, selected = Counter(), Counter()
    for (q, u, v), (i, j, k) in product(
            small, product((0, 1), (0, 3), (0, 3))):
        out = q ^ i, u ^ j, v ^ k
        all_terms[out] += 1
        if q in (1, 2):
            selected[out] += 1
    assert selected == Counter(words)
    assert sum(all_terms.values()) == 200 and len(all_terms) == 64
    assert Counter(all_terms.values()) == {1: 24, 2: 8, 5: 32}
    print("Omitting the filter, multiplicity histogram",
          sorted(Counter(all_terms.values()).items()))

    def first(options):
        # First successful shift in a fixed list.
        return next(i for i in strings if options(i))

    count = 0
    for a, b in product(range(1, 16), repeat=2):
        common = [q for q in (0, 1) if (a & (3 << (2*q)))
                  and (b & (3 << (2*q)))]
        for ones in range(3):
            kind = [q for q in strings if q.bit_count() == ones and
                    all(((q >> j) & 1) in common for j in (0, 1))]
            if not kind:
                continue
            # Select class shift locally and internal shifts separately.
            cls = {q: first(lambda i: (q ^ i) in kind) for q in strings}
            def local(mask):
                return {(q, u): first(lambda j: kept(mask, q ^ cls[q], u ^ j))
                        for q, u in product(strings, repeat=2)}
            A, B = local(a), local(b)
            counts = Counter()
            for q, u, v in words:
                if not (kept(a, q, u) and kept(b, q, v)):
                    continue
                for i, j, k in words:
                    x, y, z = q ^ i, u ^ j, v ^ k
                    if cls[x] == i and A[x, y] == j and B[x, z] == k:
                        counts[x, y, z] += 1
            assert counts == Counter(words)
            count += 1
    assert count == 369
    print("Two-copy mask and nonempty type tests", count)

    # Every pair projection can be full when a triple fails.
    tri = [(x, y, (x+y) % 3) for x, y in product(range(3), repeat=2)]
    for i, j in combinations(range(3), 2):
        assert len({(t[i], t[j]) for t in tri}) == 9
    assert (0, 0, 1) not in tri
    print("Pairwise freedom does not determine a triple.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with Python assertions enabled.")
    small_diagrams()
    state_certificate()
    fixed_support()
    widths()
    gauge()
    two_masks()
