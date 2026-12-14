"""Finite gauge comparisons for V and VI. No dependencies outside the standard library."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod

G = range(3)
z = F(1, 7)


def nu(x):
    if not x:
        return float("inf")
    a = abs(x.numerator)
    b = x.denominator
    return (a & -a).bit_length() - (b & -b).bit_length()


def W(t, x):
    return 1 + t*(2 if x % 3 == 0 else -1)


def dot(x, y):
    return sum(a*b for a, b in zip(x, y)) % 3


def points(n):
    return [x for x in product(G, repeat=n) if next((a for a in x if a), 0) == 1]


def projective():
    for n in range(1, 6):
        P = points(n)
        rows = [sum(1 << j for j, y in enumerate(P) if dot(x, y)) for x in P]
        for i, r in enumerate(rows):
            for j, s in enumerate(rows):
                assert 3*(r & s).bit_count()-2*r.bit_count() == (i == j)*3**(n-1)
    print("Projective inversion checked for ternary dimensions 1 through 5.")


def closed_criterion():
    # Small linear incidence systems with a repeated face direction and a zero coordinate.
    directions = ((1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, -1), (-1, 0, 0), (0, 0, 0))
    uses = {x: tuple(int(dot(x, d) != 0) for d in directions) for x in product(G, repeat=3)}
    projectors = (directions[:3], directions[:2], directions[2:4], directions[3:4], ())
    mod = 256
    powers = [pow(7, -e, mod) for e in range(60)]
    visible = masked = unchanged = 0
    for proj in projectors:
        B = {x: tuple(dot(x, d) for d in proj) for x in uses}
        keys = sorted(set(B.values()))
        zero = keys[0]
        active = [all(not uses[x][j] for x in B if B[x] == zero) for j in range(4)]

        def scores(exponents):
            coeffs = dict.fromkeys(keys, 0)
            for x, occupied in uses.items():
                a = sum(t*u for t, u in zip(exponents, occupied))
                coeffs[B[x]] += powers[a]
            common = pow(coeffs[zero], -1, mod)
            return tuple(v % mod for v in coeffs.values()), tuple(v*common % mod for v in coeffs.values())

        base = (1, 2, 3, 4, 2, 1)
        old = scores(base)
        for i, j, t, l in product((0, 1, 2, 4), repeat=4):
            new = scores((2+i, 2+j, 3+t, 4+l, 1, 3))
            valuations = [nu(7**v - 1) for v in (i, j, t, l)]
            h = min(valuations)
            if h == float("inf"):
                assert old == new
                unchanged += 1
                continue
            seen = any(a and value == h for a, value in zip(active, valuations))
            for u, v in zip(old, new):
                precision = min(nu(x-y) for x, y in zip(u, v))
                assert precision >= h and ((precision == h) == seen)
            visible += seen
            masked += not seen
    assert visible > 0 and masked > 0 and visible+masked+unchanged == 1280
    print(f"Leading digit in 1280 linear systems: {visible} visible, {masked} masked, {unchanged} unchanged.")


def disk():
    for a, b, x in product(range(1, 5), range(1, 5), G):
        # Two cells meeting at a diagonal, with either orientation of the shared edge.
        assert all(sum(W(z**a, s*h)*W(z**b, x-s*h) for h in G)/3 == W(z**(a+b), x)
                   for s in (-1, 1))
    def cylinder(counts):
        return [sum(prod(W(z**m, u+h) for u, m in zip(x, counts)) for h in G)
                /3**(len(counts)+1) for x in product(G, repeat=len(counts))]
    for size in (2, 3):
        k = cylinder((1,)*size)
        assert sum(k) == 1
        for t in product(range(1, 6), repeat=size):
            actual = min(nu(u-v) for u, v in zip(k, cylinder(t)))
            expect = (nu(z**(sum(t)-2)-1) if size == 2
                      else min(nu(z**(a-1)-1) for a in t))
            assert actual == expect
    print("Disk convolution and all 150 two-edge and three-edge cylinder comparisons passed.")


def disks_and_collar():
    def profile(b, m):
        return [sum(W(z, u-s)*W(z**m, s)*W(z, s)**(b-1) for s in G)/3 for u in G]
    for b in range(2, 11):
        a = profile(b, 1)
        assert nu(sum(a)) == 0
        for m in range(2, 19):
            d = profile(b, m)
            h = nu(z**(m-1)-1)
            assert nu(sum(d)) == 0
            assert min(nu(x-y) for x, y in zip(a, d)) == h+1
            assert min(nu(x/sum(a)-y/sum(d)) for x, y in zip(a, d)) == h+b-1
    print("153 closed-face examples passed, including the normalized h + b - 1 rule.")


def vertex(a, b, c):
    return tuple(tuple(t % 3 for t in r) for r in
                 [(a, b, -a-b), (-a, c, a-c), (-b, -c, b+c), (a+b, c-a, -b-c)])


def marked_graph():
    # Direct matching, with one crossing of color 1. A,B denote two positive vertices.
    all_rows = [vertex(*abc) for abc in product(G, repeat=3)]
    rows = set(all_rows)
    weight = lambda r: sum(int(i != 0) for i in r)
    spectra = {(a, b): Counter() for a, b in product(G, repeat=2)}
    for A, B in product(all_rows, repeat=2):
        if (A[0], B[1], A[2], A[3]) not in rows or (B[0], A[1], B[2], B[3]) not in rows:
            continue
        assert A[1] == B[1]
        s = weight(A[0])
        L = s + sum(map(weight, A+B))
        assert (L-s) % 2 == 0
        spectra[A[0][:2]][(L-s)//2, weight(B[2])] += 1
    for k, coeff in spectra.items():
        assert [sum(n for (q, r), n in coeff.items() if r == i) for i in range(4)] == [1, 0, 6, 2]
    cross = lambda k: sum(q*r*j for (q, r), j in spectra[k].items())
    assert (cross((0, 0)), cross((0, 1))) == (112, 145)

    def values(m, interior):
        def term(k, c):
            s = weight(vertex(*k, 0)[0])
            return sum(n*z**(2*q+s+(m-1)*(r if interior else s))
                       for (q, r), n in c.items())
        return [term(k, c) for k, c in spectra.items()]
    base = values(1, True)
    for m, interior in product(range(2, 35), (False, True)):
        alt = values(m, interior)
        h = nu(z**(m-1)-1)
        assert min(nu(a-b) for a, b in zip(alt, base)) == h + int(interior)
        assert min(nu(a/alt[0]-b/base[0]) for a, b in zip(alt, base)) == h + 4*int(interior)
    print("Order-two Wick graph: 729 vertex pairs, 81 assignments, mixed moments 112 and 145.")
    print("At 33 subdivision factors: exterior (h,h), interior (h+1,h+4) for raw and normalized.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with Python assertions enabled")
    projective()
    closed_criterion()
    disk()
    disks_and_collar()
    marked_graph()
