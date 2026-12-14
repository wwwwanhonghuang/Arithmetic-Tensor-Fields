"""Exact checks of the P00 obligations on small instances."""
from fractions import Fraction as Q
from itertools import product


def mul(a, b):
    return [[sum(x*y for x, y in zip(r, c)) for c in zip(*b)] for r in a]


def delta(a, b):
    return [[x-y for x, y in zip(r, s)] for r, s in zip(a, b)]


def norm(a):
    return max(sum(map(abs, c)) for c in zip(*a))


def steps():
    # Output columns of a stochastic bit channel, with one hidden register.
    enc = [[1, 0], [0, 0], [0, 1], [0, 0]]
    dec = [[1, 1, 0, 0], [0, 0, 1, 1]]
    k = [[Q(5, 7), Q(2, 7)], [Q(2, 7), Q(5, 7)]]
    cy = [[int((j+1) % 4 == i) for j in range(4)] for i in range(4)]
    ident = mul(dec, enc)
    assert ident == [[1, 0], [0, 1]]
    assert mul(dec, mul(cy, enc)) == ident
    assert mul(dec, mul(cy, mul(cy, enc))) != ident
    for perm in product(range(4), repeat=4):
        t = [[int(j == i) for j in perm] for i in range(4)]
        b = delta(mul(t, enc), mul(enc, k))
        e = [[0, 0] for _ in range(4)]
        actual, target = enc, ident
        for j in range(1, 5):
            d, f = mul(t, e), mul(b, target)
            e = [[x+y for x, y in zip(r, s)] for r, s in zip(d, f)]
            actual, target = mul(t, actual), mul(k, target)
            assert delta(actual, mul(enc, target)) == e
            assert norm(mul(dec, e)) <= norm(e) <= j*norm(b)
    print("F05: 256 deterministic maps, four horizons and a failed decoded iteration.")


def residues():
    for p, k, a in product([2, 3, 5], range(1, 5), range(1, 4)):
        m = p**k
        precision = p**(k+a)
        answers = {}
        for u, x in product(range(1, 10), range(-12, 13)):
            if u % p == 0:
                continue
            z, num = p**a * u, p**a * x
            key = (num % precision, z % precision)
            expected = x * pow(u, -1, m) % m
            reduced = key[0]//p**a * pow(key[1]//p**a, -1, m) % m
            assert expected == reduced == answers.setdefault(key, expected)
        bad = precision//p
        assert bad % (precision//p) == 0 and bad//p**a % m != 0
    # A nonzero test works on natural counts. Opposite signed terms cancel.
    assert bool(1 + (-1)) != (bool(1) or bool(-1))
    # A repeated index overcounts a scalar identity, an empty list loses it.
    assert [sum(1 for _ in indices) for indices in [[], [()], [(), ()]]] == [0, 1, 2]
    print("F01-F04 controls: multiplicity, cancellation and 36 precision settings.")


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions")
    steps()
    residues()
