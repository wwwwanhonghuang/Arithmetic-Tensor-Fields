"""Finite tests for BoundaryRows.md. Python 3.9+ and the standard library."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product


if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def require(value, message):
    if not value:
        raise AssertionError(message)


def parity(x):
    require(x.denominator % 2, "denominator not odd")
    return x.numerator % 2


def add(a, b):
    return tuple((x + y) % 3 for x, y in zip(a, b))


def neg(a):
    return tuple((-x) % 3 for x in a)


def word(x, y):
    return x, y, add(x, y), add(x, neg(y))


def gauge():
    def weight(t):
        return Fraction(2 if t % 3 else 3, 7)

    table = {(a, b, c, d): weight(c-a-b) * weight(d-a+b)
             for a, b, c, d in product(range(3), repeat=4)}
    total = sum(table.values())
    require(total == 9, "mass")
    for (a, b, c, d), z in table.items():
        expected = int(c == (a+b) % 3 and d == (a-b) % 3)
        require(parity(z) == parity(z / total) == expected, "flat fiber")
    print("81 gauge entries, total 9, raw and normalized parity agree")


def binary_rank(rows):
    pivots = {}
    for x in rows:
        while x:
            i = x.bit_length() - 1
            if i not in pivots:
                pivots[i] = x
                break
            x ^= pivots[i]
    return len(pivots)


def rank(code, cut):
    columns = {}
    rows = Counter()
    for w in code:
        a = tuple(w[i] for i in cut)
        b = tuple(w[i] for i in range(4) if i not in cut)
        rows[a] ^= 1 << columns.setdefault(b, len(columns))
    return binary_rank(rows.values())


def test(m):
    alphabet = list(product(range(3), repeat=m))
    full = {word(x, y) for x, y in product(alphabet, repeat=2)}
    n = len(alphabet)
    zero = (0,) * m
    for i in range(4):
        require(rank(full, (i,)) == n, "singleton rank")
    pairs = list(combinations(range(4), 2))
    for pair in pairs:
        require(rank(full, pair) == n*n, "balanced rank")
    cases = 0
    for k in range(1, n + 1):
        for kept in combinations(alphabet, k):
            restricted = {w for w in full if w[0] in kept}
            for pair in pairs:
                require(rank(restricted, pair) == k*n, "partial rank")
            # Use all translates as a deterministic cover. Choose the first
            # valid shift per output row to exclude overlaps exactly once.
            owner = {}
            for t in alphabet:
                for x in kept:
                    owner.setdefault(add(x, t), t)
            require(len(owner) == n, "translate cover")
            for omitted in (1, 2, 3):
                answer = Counter()
                for t in set(owner.values()):
                    lift = word(t, {1: zero, 2: neg(t), 3: t}[omitted])
                    require(lift[omitted] == zero, "unavailable selector")
                    for w in restricted:
                        z = tuple(add(a, b) for a, b in zip(w, lift))
                        if owner[z[0]] == t:
                            answer[z] += 1
                require(answer == Counter(full), "incorrect multiplicity")
            cases += 1
    require(cases == 2**n - 1, "subset enumeration")
    print(f"{m} copies, {cases} nonempty subsets, six cuts, three lift supports")


def two_matchings():
    n, k = 9, 8
    matchings = (((0, 1), (2, 3)), ((0, 2), (1, 3)))

    def capacity(matching, cut):
        return n ** sum((i in cut) != (j in cut) for i, j in matching)

    for size in (1, 2):
        for cut in combinations(range(4), size):
            require(max(capacity(m, cut) for m in matchings) == n**size,
                    "individual rank upper bound")
    # theta < 1 and sqrt(2) > 7/5, so (K/N) N^(7/5) is a lower bound.
    require((2*n + 1)**5 < k**5 * n**2, "spectral resource threshold")
    print("Two matching budgets pass separate cuts, fail joint threshold")


def controls():
    # Three overlaps of size two cover every row twice, so a naive
    # sum of translated projections is zero in characteristic two.
    count = Counter((x + t) % 3 for x in (0, 1) for t in range(3))
    require(all(count[x] == 2 for x in range(3)), "overlap control")
    # Two full rows contain 54 of the 81 entries. A test of the same
    # size can miss all nine nonzero entries.
    require(3**4 - 3**2 >= 2 * 3**3, "unstructured control")
    print("Overlap cancellation and arbitrary-entry controls passed")


if __name__ == "__main__":
    gauge()
    test(1)
    test(2)
    two_matchings()
    controls()
