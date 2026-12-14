"""Exact finite checks for the supplementary calculations of papers IV and VI.

Python 3.9+ with the standard library. These tests exercise examples, not the
universal quantifiers in the paper proofs. No data files or network required.
"""
from fractions import Fraction as Q
from itertools import product
from math import prod


def multiply(A, B):
    assert len(A[0]) == len(B)
    cols = list(zip(*B))
    return [[sum(x*y for x, y in zip(row, col)) for col in cols] for row in A]


def identity(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def power(A, n):
    result = identity(len(A))
    for _ in range(n):
        result = multiply(A, result)
    return result


def normalized(weights):
    return [x / sum(weights) for x in weights]


def transition(w, factors):
    # Index zero is outside the cycle. Contrast i goes to its successor.
    n = len(factors)
    assert sum(w) == 1 and prod(factors) == Q(1, 7)
    z = w.copy()
    for i, p in enumerate(factors, 1):
        z[0] += w[i]*p
        z[1+i % n] -= w[i]*p
    T = [[v]*(n+1) for v in z]
    for i, p in enumerate(factors, 1):
        T[0][i] -= p
        T[1+i % n][i] += p
    assert all(sum(col) == 1 for col in zip(*T))
    assert all(x.denominator % 2 for row in T for x in row)
    assert multiply(T, [[x] for x in w]) == [[x] for x in w]
    return T


def link(n, theta):
    r = len(theta)
    assert sum(theta) == 1 and min(theta) > 0
    E = [[0]*(n+1) for _ in range(n*r+1)]
    L = [[0]*(n*r+1) for _ in range(n+1)]
    E[0][0] = L[0][0] = 1
    for i in range(n):
        for h, probability in enumerate(theta):
            E[1+i*r+h][1+i] = probability
            L[1+i][1+i*r+h] = 1
    return E, L


def check_link(T, Tfine, theta):
    E, L = link(len(T)-1, theta)
    S = power(Tfine, len(theta))
    assert multiply(L, E) == identity(len(T))
    assert multiply(S, E) == multiply(E, T)
    assert multiply(L, S) == multiply(T, L)
    return E, L


def check_iv():
    factors = [Q(1, 3), Q(3, 7)]
    T2 = transition([Q(1, 3)]*3, factors)
    assert [[63*x for x in row] for row in T2] == [
        [37, 16, 10], [12, 12, 39], [14, 35, 14]]
    assert power(T2, 2) == [[Q(2+int(i == j), 7) for j in range(3)] for i in range(3)]
    for c in [Q(5, 7), Q(7, 9)]:
        T4 = transition([Q(x, 27) for x in [9, 5, 4, 5, 4]],
                        [c, factors[0]/c, c, factors[1]/c])
        check_link(T2, T4, [Q(5, 9), Q(4, 9)])
        if c == Q(5, 7):
            assert T4[0][0] == Q(2143, 2835)
            assert list(map(min, T4)) == [Q(118, 2835), Q(13, 135),
                                           Q(1, 63), Q(47, 405), Q(1, 63)]
        else:
            assert min(T4[0]) == Q(-134, 11907)

    beta, delta = Q(15, 17), Q(8, 9)
    assert Q(3, 7) < beta**6 == Q(11390625, 24137569) < Q(1, 2)
    levels = [1, 2, 3, 6]
    T, E, L = {}, {}, {}
    for m in levels:
        c, u = beta**(6//m), delta**(6//m)
        w = [Q(1, 3)] + [x/3 for x in normalized([u**j for j in range(m)])]*2
        p = [c if j < m-1 else v/c**(m-1) for v in factors for j in range(m)]
        T[m] = transition(w, p)
        assert min(map(min, T[m])) > 0
        assert 3*m*c**(m-1)*(T[m][0][0]-c) > Q(1, 84)
        for k in levels:
            if k < m and m % k == 0:
                theta = normalized([u**j for j in range(m//k)])
                E[k, m], L[m, k] = check_link(T[k], T[m], theta)
    assert T[1] == T2
    for k in [2, 3]:
        assert multiply(E[k, 6], E[1, k]) == E[1, 6]
        assert multiply(L[k, 1], L[6, k]) == L[6, 1]
    assert [row[1]*269297 for row in E[1, 6][1:7]] == [
        59049, 52488, 46656, 41472, 36864, 32768]
    print("IV passed: one split, a negative control and both routes to twelve.")


def v2(x):
    x = Q(x)
    if not x:
        return float('inf')
    n, d = abs(x.numerator), x.denominator
    return (n & -n).bit_length() - (d & -d).bit_length()


def residue(x, modulus):
    return (x.numerator*pow(x.denominator, -1, modulus)) % modulus


def check_vi():
    X = list(product(range(3), repeat=3))
    N = [[sum(prod(2+int((yi-xi) % 3 == g) for yi, xi in zip(y, x))
              for g in range(3)) for x in X] for y in X]
    assert all(sum(col) == 1029 for col in zip(*N))
    for x, col in zip(X, zip(*N)):
        classes = [len({(yi-xi) % 3 for yi, xi in zip(y, x)}) for y in X]
        assert [classes.count(i) for i in [1, 2, 3]] == [3, 18, 6]
        assert all(a == [43, 38, 36][i-1] for i, a in zip(classes, col))
    col = [[int(i == 0)] for i in range(27)]
    data = {}
    for m in range(1, 65):
        col = multiply(N, col)
        t = Q(1, 7**m)
        entries = [(1+6*t*t+2*t**3)/27, (1-t**3)/27, (1-3*t*t+2*t**3)/27]
        assert all(Q(a[0], 1029**m) == entries[len(set(y))-1] for y, a in zip(X, col))
        data[m] = entries
        A, B, D = entries
        M = 2*(A+B)
        theta = B/M
        assert (v2(M), v2(A/M)) == (1, -1)
        if m == 1:
            assert M == Q(54, 343) and theta == Q(19, 81)
            continue
        h = v2(7**(m-1)-1)
        assert h == (1 if m % 2 == 0 else 3+v2(m-1))
        assert [v2(a-b) for a, b in zip(entries, data[1])] == [h+1, h, h+1+m % 2]
        assert v2(theta-Q(19, 81)) == h-1
        if m == 3:
            assert entries == [Q(4483963, 121060821), Q(1494578, 40353607),
                               Q(1494540, 40353607)]
            assert B-data[1][1] == Q(13072, 121060821)
            assert residue(B-data[1][1], 32) == 16
            assert M == Q(17935394, 121060821) and theta == Q(2241867, 8967697)
            assert [residue(x, 16) for x in (Q(19, 81), theta)] == [3, 11]
    for d in range(1, 33):
        for m in range(2, 64//d+1):
            assert min(v2(a-b) for a, b in zip(data[d*m], data[d])) == v2(7**(d*(m-1))-1)
    print("VI passed: 729 entries, 64 raw powers, conditional frequencies and endpoints.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run Python with assertions enabled")
    check_iv()
    check_vi()
    for k in range(2, 18):
        for v in range(1, 10):
            d = 2**v * (2**(k-1)+3)
            total = 37 if (k, v) == (4, 1) else d+1
            n, m = 2**v, 2**v * (1 + 2**(k-1))
            assert 0 < n < m < d < total and total % 2
            assert v2(Q(m-n, total)) == k+v-1
            assert v2(Q(m-n, d)) == k-1
            if (k, v) == (4, 1):
                assert (residue(Q(n, d), 16), residue(Q(m, d), 16)) == (3, 11)
    print("VI. 144 guard-digit tests passed for arbitrary positive three-outcome laws.")
