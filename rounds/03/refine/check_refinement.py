"""Finite exact-arithmetic regression tests for the III–IV research note.

Run with Python 3.10+ and no dependencies. Do not pass -O.
"""
from fractions import Fraction as F
from itertools import product

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

ONE = F(1)
TARGET = F(1, 7)
Q = 10**9 + 7


def matrix(rows):
    return tuple(tuple(map(F, row)) for row in rows)


def transpose(a):
    return tuple(zip(*a))


def mul(a, b):
    assert len(a[0]) == len(b)
    columns = transpose(b)
    return tuple(tuple(sum(x*y for x, y in zip(row, col) if x and y)
                       for col in columns) for row in a)


def identity(d):
    return matrix([[i == j for j in range(d)] for i in range(d)])


def power(a, n):
    result = identity(len(a))
    while n:
        if n % 2:
            result = mul(result, a)
        n //= 2
        if n:
            a = mul(a, a)
    return result


def kernel(t):
    return matrix([[(1-t)/3 + t*(i == j) for j in range(3)] for i in range(3)])


K = kernel(TARGET)


def residue(x, modulus):
    return (x.numerator * pow(x.denominator, -1, modulus)) % modulus


def validate(a, positive=False):
    assert all(sum(col) == 1 for col in transpose(a))
    for row in a:
        for x in row:
            assert x >= 0 and x.denominator % 2
            if positive:
                assert x > 0


def near_uniform(d):
    q, r = divmod(Q, d)
    return [F(q + (i < r), Q) for i in range(d)]


def near_root(t, n, k=1, residue_class=1):
    """Bracket the root exactly, then round down within a residue class."""
    low, high = 0, Q
    while high-low > 1:
        mid = (low+high)//2
        if F(mid, Q)**n <= t:
            low = mid
        else:
            high = mid
    x = F(low - (low-Q*residue_class) % (1 << k), Q)
    assert 0 < x < 1 and residue(x, 1 << k) == residue_class
    return x


def grouping(blocks, w):
    e = matrix([[3*w[i]*(i in b) for b in blocks] for i in range(len(w))])
    l = matrix([[i in b for i in range(len(w))] for b in blocks])
    validate(e)
    validate(l)
    assert mul(l, e) == identity(3)
    return e, l


def transition(a, w):
    """Lift the action a on f_j=e_j-e_0 to fix w."""
    d = len(w)
    assert sum(w) == 1 and len(a) == d-1
    tail = [w[i+1] - sum(x*y for x, y in zip(row, w[1:]))
            for i, row in enumerate(a)]
    v = [1-sum(tail)] + tail
    cols = [v]
    for col in transpose(a):
        cols.append([v[0]-sum(col)]+[x+y for x, y in zip(tail, col)])
    t = matrix(transpose(cols))
    validate(t, positive=True)
    assert mul(t, transpose([w])) == transpose([w])
    return t


def cycle(m, u):
    """Build an m+1 state stochastic lift with T^m E = E K(u)."""
    if m == 1:
        return kernel(u), identity(3), identity(3)
    h = m//2
    b = near_uniform(h)
    w = [F(1, 3)] + [x/3 for x in b+b]
    if m % 2:
        last = F(1, 5) if m == 3 else b[-1]/3
        w[0] -= last
        w.append(last)
    blocks = [[0] + ([m] if m % 2 else []), range(1, h+1), range(h+1, 2*h+1)]
    e, l = grouping(blocks, w)
    if m == 3:
        assert u == TARGET
        p = [F(5, 9), F(81, 175), F(5, 9)]
    else:
        x = near_root(u, m)
        p = [x]*(m-1) + [u/x**(m-1)]
    a = matrix([[p[j] if i == (j+1) % m else 0 for j in range(m)]
                for i in range(m)])
    return transition(a, w), e, l


def check_full(n, k):
    m = n if k is None else (1 if k == 1 else n & -n)
    s = n//m
    if k is None:
        u = TARGET
    else:
        mod = 1 << k
        a = next(x for x in range(1, mod, 2) if pow(x, s, mod) == residue(TARGET, mod))
        u = near_root(TARGET, s, k, a)
    t, e, l = cycle(m, u)
    validate(t, positive=True)
    assert len(t) == max(3, m+1)
    tn = power(t, n)
    out = mul(tn, e)
    goal = mul(e, K)
    assert out == mul(e, kernel(u**s))
    assert mul(l, tn) == mul(kernel(u**s), l)
    if k is None:
        assert out == goal
    else:
        delta = [[x-y for x, y in zip(r1, r2)] for r1, r2 in zip(out, goal)]
        assert all(residue(x, mod) == 0 for row in delta for x in row)
        assert max(sum(map(abs, col)) for col in transpose(delta)) < F(1, 10000)


def tower(factors):
    """Each level splits every nonzero state into r equally indexed copies."""
    x = near_root(TARGET, 2)
    a = matrix([[0, TARGET/x], [x, 0]])
    w = [F(1, 3)]*3
    levels = [(1, K, identity(3), identity(3)),
              (2, transition(a, w), identity(3), identity(3))]
    for r in factors:
        n, q = len(a), r*len(a)
        c, theta = near_root(TARGET, q), near_uniform(r)
        new = [[0]*q for _ in range(q)]
        for j in range(n):
            for z in range(r-1):
                new[r*j+z+1][r*j+z] = c
            for i in range(n):
                new[r*i][r*j+r-1] = a[i][j]/c**(r-1)
        a = matrix(new)
        w = [w[0]] + [x*y for x in w[1:] for y in theta]
        e = [[0]*(n+1) for _ in range(q+1)]
        l = [[0]*(q+1) for _ in range(n+1)]
        e[0][0] = l[0][0] = 1
        for i in range(q):
            e[i+1][i//r+1] = theta[i % r]
            l[i//r+1][i+1] = 1
        e, l = matrix(e), matrix(l)
        validate(e)
        validate(l)
        levels.append((q, transition(a, w), e, l))
    count = 0
    for i, (n, t, _, _) in enumerate(levels):
        enc = dec = identity(len(t))
        for q, fine, e, l in levels[i+1:]:
            enc, dec = mul(e, enc), mul(dec, l)
            assert mul(dec, enc) == identity(len(t))
            step = power(fine, q//n)
            assert mul(step, enc) == mul(enc, t)
            assert mul(dec, step) == mul(t, dec)
            count += 1
    return count


def diamond():
    """Construct levels directly. Compare the two paths from 2 to 12."""
    N = 6
    beta = near_root(TARGET, 2*N)
    delta = F(Q-1, Q)
    x = near_root(TARGET, 2)
    a2 = matrix([[0, TARGET/x], [x, 0]])

    def split(m, d):
        assert N % d == d % m == 0
        r = d//m
        mass = [delta**(h*(N//d)) for h in range(r)]
        e = [[0]*(2*m+1) for _ in range(2*d+1)]
        l = [[0]*(2*d+1) for _ in range(2*m+1)]
        e[0][0] = l[0][0] = 1
        for i in range(2*d):
            e[i+1][i//r+1] = mass[i % r]/sum(mass)
            l[i//r+1][i+1] = 1
        e, l = matrix(e), matrix(l)
        validate(e)
        validate(l)
        assert mul(l, e) == identity(2*m+1)
        return e, l

    levels = {}
    for m in [1, 2, 3, 6]:
        c = beta**(N//m)
        a = [[0]*(2*m) for _ in range(2*m)]
        for i in range(2):
            for j in range(m-1):
                a[i*m+j+1][i*m+j] = c
            for j in range(2):
                a[j*m][i*m+m-1] = a2[j][i]/c**(m-1)
        e, l = split(1, m)
        w = [sum(row)/3 for row in e]
        t = transition(matrix(a), w)
        levels[m] = t
        assert mul(power(t, 2*m), e) == mul(e, K)
    for m, d in product(levels, repeat=2):
        if d % m:
            continue
        e, l = split(m, d)
        step = power(levels[d], d//m)
        assert mul(step, e) == mul(e, levels[m])
        assert mul(l, step) == mul(levels[m], l)
    direct, reverse = split(1, 6)
    for m in [2, 3]:
        e1, l1 = split(1, m)
        e2, l2 = split(m, 6)
        assert mul(e2, e1) == direct
        assert mul(l1, l2) == reverse


def controls():
    # A decoded solution need not return the encoded state or be repeatable.
    p = kernel(F(0))
    t = matrix([[int(i == j) if min(i, j) < 3 else p[i-3][j-3]
                 for j in range(6)] for i in range(6)])
    e = matrix([[(TARGET if i < 3 else 1-TARGET)*(i % 3 == j)
                 for j in range(3)] for i in range(6)])
    l = matrix([[i == j % 3 for j in range(6)] for i in range(3)])
    for a in [t, e, l]:
        validate(a)
    assert mul(l, e) == identity(3) and mul(t, t) == t
    assert mul(l, mul(t, e)) == K and mul(t, e) != mul(e, K)
    assert mul(l, mul(power(t, 2), e)) != power(K, 2)
    # Injective encoders can hide all centered information modulo 2^k.
    for k in (2, 4, 8):
        a = F(2**k, 2**k+1)
        e = kernel(a)
        validate(e, positive=True)
        assert mul(e, kernel(1/a)) == identity(3)
        assert all(residue(x-y, 2**k) == 0
                   for row, target in zip(e, mul(e, K)) for x, y in zip(row, target))
    # Exhaust the 2x2 obstruction for m=4 over Z/4. A vector is primitive
    # precisely when at least one coordinate is odd.
    for a, b, c, d in product(range(4), repeat=4):
        for _ in range(2):
            a, b, c, d = ((a*a+b*c) % 4, b*(a+d) % 4, c*(a+d) % 4, (d*d+b*c) % 4)
        for x, y in product(range(4), repeat=2):
            if x % 2 or y % 2:
                assert ((a+1)*x+b*y) % 4 or (c*x+(d+1)*y) % 4


if __name__ == "__main__":
    cases = list(product(range(1, 17), [None, 1, 2, 5, 9]))
    for case in cases:
        check_full(*case)
    print(f"PASS {len(cases)} full-return constructions, n=1..16, exact or k=1,2,5,9")
    links = sum(tower(ratios) for ratios in [(2, 2, 2), (3, 2), (2, 3)])
    print(f"PASS {links} links in three finite towers, both intertwining directions")
    diamond()
    print("PASS diamond 2 -> 4 or 6 -> 12, both paths agree with direct maps")
    controls()
    print("PASS decoded and non-split controls, 3072 primitive-vector tests modulo 4")
