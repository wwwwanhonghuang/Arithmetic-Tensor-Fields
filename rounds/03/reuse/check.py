"""Finite horizon candidate D3. Exact certificates, with no floating-point acceptance."""
from fractions import Fraction as Q
from math import gcd, lcm


if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def eye(d):
    return [[Q(i == j) for j in range(d)] for i in range(d)]


def mm(a, b):
    bt = list(zip(*b))
    return [[sum((u*v for u, v in zip(row, column) if u and v), Q(0))
             for column in bt] for row in a]


def power(a, n):
    r = eye(len(a))
    while n:
        if n % 2:
            r = mm(r, a)
        n //= 2
        if n:
            a = mm(a, a)
    return r


def inverse(a):
    d = len(a)
    b = [row+ident for row, ident in zip(a, eye(d))]
    for i in range(d):
        j = next(j for j in range(i, d) if b[j][i])
        b[i], b[j] = b[j], b[i]
        b[i] = [v/b[i][i] for v in b[i]]
        for t in range(d):
            if t != i:
                b[t] = [x-b[t][i]*y for x, y in zip(b[t], b[i])]
    return [row[d:] for row in b]


def construction(n, h, q):
    """Choose B near 7^(-1/n) I with a cyclic starting column modulo 2."""
    d = h+1
    assert q % 2 == 1 and (gcd(n, d) == 1 or gcd(n, d-1) == 1)
    # Find the largest even numerator below q times the positive real root.
    lo, hi = 0, q
    while hi-lo > 1:
        mid = (lo+hi)//2
        if 7*(2*mid)**n <= q**n:
            lo = mid
        else:
            hi = mid
    b = [[Q(2*lo, q)*int(i == j) for j in range(d)] for i in range(d)]
    for j in range(d):
        row = j+1 if j+1 < d else int(gcd(n, d) != 1)
        b[row][j] += Q(1, q)
    a = power(b, n)
    v = [[r[0]] for r in eye(d)]
    cols = []
    for _ in range(d):
        cols.append([row[0] for row in v])
        v = mm(a, v)
    krylov = [list(row) for row in zip(*cols)]
    inv = inverse(krylov)
    assert all(x.denominator % 2 for r in inv for x in r)
    ell = mm([[Q(1, 7)**j for j in range(d)]], inv)[0]
    alpha = [Q(1, 2*d-1)] + [Q(2, 2*d-1)]*(d-1)
    p = [[ell[j]*alpha[i] + (int(i == j)-int(i == 0) if j else 0)
          for j in range(d)] for i in range(d)]
    assert [sum(col) for col in zip(*p)] == ell and ell[0] == 1
    block = mm(mm(p, b), inverse(p))
    z = [Q(0)]*d
    mat = [r+z for r in block]+[z+r for r in block]
    e = [[Q(1), Q(0), Q(0)]]+[[Q(0), a, Q(0)] for a in alpha]+[
        [Q(0), Q(0), a] for a in alpha]
    l = [[Q(int(i == (j+d-1)//d)) for j in range(2*d+1)] for i in range(3)]
    w = [[sum(row)/3] for row in e]
    mw = mm(mat, w[1:])
    tail = [[w[i+1][0]-mw[i][0]+x for x in [Q(0)]+row] for i, row in enumerate(mat)]
    t = [[1-sum(col) for col in zip(*tail)]]+tail
    return t, e, l


def certificate(n, h):
    for q in (101, 1009, 10007, 100003, 1000003, 10000019):
        t, e, l = construction(n, h, q)
        if min(map(min, t)) > 0:
            break
    for m in (t, e, l):
        assert all(sum(col) == 1 for col in zip(*m))
        assert all(x >= 0 and x.denominator % 2 for r in m for x in r)
    assert min(map(min, t)) > 0 and mm(l, e) == eye(3)
    assert len(t) == 2*h+3
    k = [[Q(2+(i == j), 7) for j in range(3)] for i in range(3)]
    a = power(t, n)
    f = e
    for j in range(1, h+2):
        f = mm(a, f)
        assert (mm(l, f) == power(k, j)) == (j <= h)
        if j == 1:
            assert f != mm(e, k)
    return q


def poly_power(n, f):
    """x^n mod a monic binary polynomial, represented by coefficient bits."""
    top = 1 << (f.bit_length()-1)

    def mul(a, b):
        out = 0
        while b:
            if b & 1:
                out ^= a
            a <<= 1
            if a & top:
                a ^= f
            b >>= 1
        return out

    r, x = 1, (2 ^ f if top == 2 else 2)
    while n:
        if n & 1:
            r = mul(r, x)
        x = mul(x, x)
        n >>= 1
    return r


def obstruction():
    r = 8*lcm(*(2**i-1 for i in range(1, 7)))
    assert 2*r == 156240
    for f in range(2, 128):
        assert poly_power(r, f) == poly_power(2*r, f)
    # K and K^2 act on one centered direction by 1/7 and 1/49.
    assert pow(7, -1, 4) != pow(49, -1, 4)
    print("H=2, n=156240: 126 binary characteristic polynomials checked, D<=7 excluded.")


if __name__ == '__main__':
    for n, h in [(5, 1), (8, 1), (8, 2), (12, 1), (16, 3), (16, 4), (16, 5), (21, 3)]:
        q = certificate(n, h)
        print(f"n={n}, H={h}, D={2*h+3}, q={q}: split, positive, matches through H, fails at H+1.")
    obstruction()
