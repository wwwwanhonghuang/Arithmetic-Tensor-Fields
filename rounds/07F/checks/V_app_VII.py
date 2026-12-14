"""Independent integer and rational controls for the V appendix and VII."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial, prod


def active_flows():
    # Impose the four sum constraints on raw edge assignments.
    edges = tuple(combinations(range(4), 2))
    for values in product(range(3), repeat=6):
        x = dict(zip(edges, values))
        x.update({(j, i): -x[i, j] % 3 for i, j in edges})
        rows = [tuple(x[i, j] for j in range(4) if j != i) for i in range(4)]
        if all(sum(v) % 3 == 0 for v in rows) and any(values):
            yield tuple((i, v) for i, v in enumerate(rows) if any(v))


def occupations():
    flows = list(active_flows())
    assert Counter(map(len, flows)) == {3: 8, 4: 18}
    mark = (0, (1, 1, 1))
    assert not any(mark in t for t in flows if len(t) == 3)
    # Count ordered pairs. The coefficients of n choose 2 must be
    # combined before squaring in the Gaussian moment.
    pairs = Counter(tuple(sorted(u + v)) for u, v in product(flows, repeat=2))
    marked = {a: w for a, w in pairs.items() if mark in a and len(a) == 7}
    assert len(marked) == 24 and set(marked.values()) == {2}
    moments = Counter()
    for a, w in marked.items():
        assert sum(bool(x) for _, row in a for x in row) == 16
        assert sorted(Counter(i for i, _ in a).values()) == [1, 2, 2, 2]
        moments[prod(factorial(c) for c in Counter(a).values())] += 1
    assert moments == {1: 18, 2: 6}
    for n in (2, 3, 4, 20):
        weight = F()
        for a, w in marked.items():
            remaining = prod(factorial(n - j) for j in Counter(i for i, _ in a).values())
            weight += F((comb(n, 2)*w)**2 * remaining *
                        prod(factorial(c) for c in Counter(a).values()), factorial(n)**4)
        endpoint = F(sum(mark in u for u in flows)*sum(len(v) == 3 for v in flows),
                     n*n*(n-1))
        assert weight - endpoint == F(6, n*n*(n-1))
    print("V    24 marked occupations of size 7, weights 18 + 2*6, endpoint 24")


def binary_trace():
    # Identify a binary tensor with its packed truth table. Breadth-first
    # search over all nonzero products gives the minimum binary rank.
    for d, rank in ((3, 3), (4, 6)):
        tests = tuple(product(range(2), repeat=d))
        target = sum((int((sum(x[:-1]) - x[-1]) % 3 != 0) << j)
                     for j, x in enumerate(tests))
        terms = [sum(int(all((a >> b) & 1 for a, b in zip(args, x))) << j
                     for j, x in enumerate(tests))
                 for args in product((1, 2, 3), repeat=d)]
        reached = {0}
        frontier = {0}
        for _ in range(rank):
            assert target not in reached
            frontier = {x ^ term for x in frontier for term in terms} - reached
            reached.update(frontier)
        assert target in frontier
    print("V    binary trace ranks 3 and 6 by unrestricted product search")


def rank_mod_7(rows):
    """Nonzero minors after reducing the cube root to 2 mod 7."""
    pivots = {}
    for row in rows:
        v = list(row)
        for j in range(len(row)):
            if v[j] % 7:
                if j not in pivots:
                    pivots[j] = [(a*pow(v[j], -1, 7)) % 7 for a in v]
                    break
                v = [(a-v[j]*b) % 7 for a, b in zip(v, pivots[j])]
    return len(pivots)


def channel_blocks():
    # Generate all affine supports directly by subsets. No list of lines
    # or multiplicity assumption is needed.
    labels = tuple(product(range(3), repeat=2))
    zero = labels[0]
    def add(x, y, scale=1):
        return tuple((a+scale*b) % 3 for a, b in zip(x, y))
    def affine(s):
        return all(add(add(x, y, -1), z) in s for x, y, z in product(s, repeat=3))
    supports = [s for k in range(1, 10) for s in combinations(labels, k) if affine(s)]
    assert Counter(map(len, supports)) == {1: 9, 3: 12, 9: 1}
    raw = Counter()
    for x, y, z in product(range(3), repeat=3):
        raw[(x-z) % 3, (y-z) % 3] += prod(2 + (a == 0) for a in (x, y, z))
    shifts = Counter({zero: 1})
    for depth in range(1, 7):
        new = Counter()
        for x, y in product(labels, repeat=2):
            new[add(x, y)] += raw[x]*shifts[y]
        shifts = new
        for support in supports:
            def counts(d):
                j = Counter((a*d[0]+b*d[1]) % 3 for a, b in support)
                # Sum b -> omega^(b.d) as an Eisenstein integer.
                return j[0]-j[2], j[1]-j[2]
            def power(d):
                x, y = counts(d)
                u, v = 1, 0
                for _ in range(depth):
                    u, v = u*x-v*y, u*y+v*x-v*y
                return u, v
            record = {d: power(d) for d in labels}
            # Reduce only the unnormalized record matrix. The rational
            # shift weights have denominator 343^depth and stay separate.
            rows = [[u+2*v for y in labels for u, v in [record[add(x, y, -1)]]]
                    for x in labels]
            assert rank_mod_7(rows) == len(support)
            negative = 0
            for d in labels[1:]:
                u, v = record[d]
                det = (shifts[d]*shifts[add(zero, d, -1)]*len(support)**(2*depth)
                       - shifts[zero]**2*(u*u-u*v+v*v))
                negative += det < 0
            assert negative == 9//len(support)-1
    print("V    22 affine supports at six depths, Gram minors and partial transpose signs")


def seam_pairs():
    for q in range(1, 10):
        counts = [(i, j, k, q-i-j-k) for i in range(q+1)
                  for j in range(q-i+1) for k in range(q-i-j+1)]
        # Three times the event probabilities in units of 7^(-3q).
        values = [tuple(7**(3*q)-7**(q-i) for i in n) for n in counts]
        delta = 6 * 7**(q-1-(q-1)//2)
        closest = Counter()
        for a, b in combinations(values, 2):
            gaps = [abs(x-y) for x, y in zip(a, b)]
            assert max(gaps) >= delta
            if max(gaps) == delta:
                closest[sum(bool(g) for g in gaps)] += 1
        assert closest[2] > 0
        if q == 2:
            assert closest[4] == 3
    print("V    seam gaps through length 9, including four-line ties at length 2")


X = tuple(product(range(3), repeat=3))
IJ = tuple(combinations(range(3), 2))


def star(arms):
    # Power the integer transition (3,2,2) by repeated convolution.
    shifts = [[1, 0, 0]]
    for _ in range(max(arms)):
        p = shifts[-1]
        shifts.append([2*sum(p)+j for j in p])
    den = 3*7**sum(arms)
    return {x: F(sum(prod(shifts[l][(v-u) % 3] for l, v in zip(arms, x))
                     for u in range(3)), den) for x in X}


def residue(p):
    return (p.numerator * pow(p.denominator, -1, 64)) % 64


def records():
    pairs, full = defaultdict(list), defaultdict(list)
    laws = {}
    for lengths in product(range(1, 10), repeat=3):
        if any(lengths[i]+lengths[j] > 10 for i, j in IJ):
            continue
        d = laws[lengths] = star(lengths)
        assert sum(d.values()) == 1
        full[tuple(map(residue, d.values()))].append(lengths)
        entries = tuple(residue(sum(d[x] for x in X if (x[i], x[j]) == (0, 1)))
                        for i, j in IJ)
        pairs[entries].append(lengths)
    assert Counter(map(len, full.values())) == {1: 211, 4: 1}
    assert Counter(map(len, pairs.values())) == {1: 186, 2: 12, 5: 1}
    four = {(1, 1, 1), (1, 1, 9), (1, 9, 1), (9, 1, 1)}
    assert set(next(v for v in full.values() if len(v) > 1)) == four
    assert set(pairs[48, 48, 48]) == four | {(5, 5, 5)}
    return laws


def tail(a, b, c, n, k):
    """Exact probability of a sum >= k for scores 0,1,2 with masses a,b,c."""
    assert a > 0 and 1 <= k <= n+(c>0)
    den = (a+b+c)**n
    prev, curr = 0, a**n
    below = curr
    for j in range(k-1):
        num = (n-j)*b*curr + (2*n-j+1)*c*prev
        nxt, rem = divmod(num, (j+1)*a)
        assert not rem and nxt > 0
        prev, curr = curr, nxt
        below += curr
    return den-below, den


def compare(t, low, high, scale=100000):
    num, den = t
    assert low * den < scale * num < high * den


def complement(t):
    num, den = t
    return den-num, den


def controls():
    # Direct small-sample sums independently test coefficient extraction
    # and the endpoints of the acceptance intervals, including ties.
    for l in range(1, 7):
        masses = (7, 3, 5)
        ways = Counter()
        for path in product(range(3), repeat=l):
            ways[sum(path)] += prod(masses[x] for x in path)
        for k in range(1, l+2):
            assert tail(*masses, l, k) == (sum(v for i, v in ways.items() if i >= k), 15**l)


def gap():
    laws = records()
    p0, p1, q = laws[1, 1, 1], laws[1, 1, 9], laws[5, 5, 5]
    def masses(law, scale, f):
        return tuple(sum(law[x] * scale for x in X if f(*x) == j) for j in range(3))
    def both(a, b, c):
        return int(a == c) + (b == c)
    def lead(a, b, c):
        return 1 + (a == b) - (a == c)
    a = (148, 152, 43)
    b = (887779348, 860876952, 228670443)
    c = (430438476, 1089547391, 457340876)
    assert masses(p0, 343, both) == a
    assert masses(p1, 7**11, both) == b
    assert masses(p1, 7**11, lead) == c
    # Verify the binary crossing by both strict and non-strict tails,
    # independently of the recurrence for successive tie probabilities.
    for n, lower in ((3982, 899984123), (3983, 900012363)):
        win_or_tie, den = tail(*c, n, n)
        win, den2 = tail(*c, n, n+1)
        assert den == den2
        compare((win+win_or_tie, 2*den), lower, lower+2, 10**9)
        assert (5*(win+win_or_tie) >= 9*den) == (n == 3983)
    print("VII  binary threshold 3,983 verified by independent score tails")
    compare(complement(tail(*a, 8400, 5714)), 3237, 3238)
    compare(tail(*b, 8400, 5714), 3312, 3313)
    compare(complement(tail(*c, 8400, 8401)), 3192, 3193)
    assert max(3*3238, 3313+2*3193) < 10000
    print("VII  8,400 full-record trials suffice, maximum certified risk below 0.098")

    m = 11600
    pstar = {x: F(49 + 3*(x[0] == x[1]) - 1, 27*49) for x in X}
    for d, d0 in ((p1, pstar), (q, dict.fromkeys(X, F(1, 27)))):
        assert sum(d0.values()) == 1
        assert m*sum(abs(d[x]-d0[x]) for x in X)/2 < F(1, 10000)
    assert m * F(2, 3) * (F(3, 7**10)+F(1, 7**15)) < F(1, 10000)
    compare(tail(2, 1, 0, m, 3960), 3393, 3394)
    compare(tail(32, 17, 0, m, 3960), 89765, 89766)
    assert F(3393, 100000) > F(1, 30) + F(1, 10000)
    assert F(89766, 100000) < F(9, 10) - F(1, 10000)
    print("VII  11,600 pair-record trials fail by a simultaneous testing obstruction")

    m = 16500
    compare(tail(2, 1, 0, m, 5612), 3294, 3295)
    compare(complement(tail(32, 17, 0, m, 5612)), 3215, 3216)
    assert F(3295, 100000)+F(2*m, 3*7**10) < F(1, 30)
    print("VII  16,500 pair-record trials suffice by agreement counts")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to enable the certificate checks")
    occupations()
    binary_trace()
    channel_blocks()
    seam_pairs()
    controls()
    gap()
