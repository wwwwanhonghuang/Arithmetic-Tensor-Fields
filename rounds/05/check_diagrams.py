"""Independent checks for V and VI. Formal complex Gaussian moments via occupations."""
from collections import Counter
from fractions import Fraction
from itertools import permutations, product
from math import factorial, prod

X = list(product(range(3), repeat=3))
K = [x for x in X if sum(x) % 3 == 0]
S = [sum(v != 0 for v in x) for x in K]
IDX = {x: j for j, x in enumerate(X)}
DIFF = [[IDX[tuple((a-b) % 3 for a, b in zip(x, y))] for y in X] for x in X]


def rigid(n):
    """Fix names by first visit from the first external mark, in color order."""
    # Vertices 0 and n+1 are the external marks on the two sides.
    labels = tuple(range(1, n+1))
    pairings = list(permutations(labels))
    counts = Counter()
    for edge0 in permutations((0,)+labels):
        for rest in product(pairings, repeat=3):
            adj = [[] for _ in range(2*(n+1))]
            for color, perm in enumerate((edge0,)+rest):
                for a, b in zip((0,)+labels if not color else labels, perm):
                    adj[a].append(n+1+b)
                    adj[n+1+b].append(a)
            queue, rank = [0], {0: 0}
            for v in queue:
                for w in adj[v]:
                    if w not in rank:
                        rank[w] = len(rank)
                        queue.append(w)
            assert n+1 in rank
            if len(queue) == len(adj):
                code = tuple(tuple(rank[w] for w in adj[v]) for v in queue)
                counts[code] += 1
    assert set(counts.values()) == {factorial(n)**2}
    return len(counts)


def terms():
    """One byte per color and momentum mode, occupying slots 0 to 35."""
    rows = [[j for j in range(4) if i != j] for i in range(4)]
    for modes in product(range(9), repeat=4):
        if all((K[modes[i]][rows[i].index(j)] + K[modes[j]][rows[j].index(i)]) % 3 == 0
               for i in range(4) for j in rows[i] if i < j):
            yield sum(1 << (8*(9*i + k)) for i, k in enumerate(modes))


def gaussian(limit):
    """Compute the quotient before any modular reductions, retaining z formally."""
    assert 0 <= limit <= 4
    vertex = list(terms())
    assert len(set(vertex)) == len(vertex) == 27
    power = Counter({0: 1})
    vac, rooted = [], []
    for n in range(limit+1):
        if n:
            power = Counter(x+y for x, mult in power.items() for y in vertex
                            for _ in range(mult))
        assert sum(power.values()) == 27**n
        vacuum = Counter()
        marks = [Counter() for _ in K]
        totals = {}
        for key, coeff in power.items():
            a = key.to_bytes(36, 'little')
            # Matching the other three colors fixes the total marked-color momentum.
            p = tuple(sum(a[k]*K[k][j] for k in range(9)) % 3 for j in range(3))
            assert totals.setdefault(a[9:], p) == p
            degree = sum(i*s for i, s in zip(a, S*4))
            moment = coeff**2 * prod(factorial(i) for i in a)
            vacuum[degree] += moment
            for k in range(9):
                marks[k][degree+S[k]] += (a[k]+1)*moment
        vac.append(vacuum)
        # Subtract the coefficients of the nonconstant vacuum times earlier roots.
        for k, poly in enumerate(marks):
            for j in range(1, n+1):
                factor = (factorial(n)//factorial(j))**2
                for u, m in vac[j].items():
                    for v, r in rooted[n-j][k].items():
                        poly[u+v] -= factor*m*r
            for deg, val in list(poly.items()):
                if val == 0:
                    del poly[deg]
                    continue
                poly[deg], rem = divmod(val, factorial(n)**2)
                assert not rem and val > 0 and (deg-S[k]) % 2 == 0
        assert {sum(poly.values()) for poly in marks} == [{1}, {3}, {45}, {1035}, {30741}][n]
        assert all(marks[i] == marks[j] for i, j in product(range(9), repeat=2) if S[i] == S[j])
        rooted.append(marks)
    return rooted


def column(marks):
    """Inverse Fourier transform using real parts of conjugate pairs."""
    values = [sum(Fraction(m, 7**d) for d, m in poly.items()) for poly in marks]
    return [sum((2 if sum(a*b for a, b in zip(k, x)) % 3 == 0 else -1)*v
                for k, v in zip(K, values))/54 for x in X]


def residue(q, modulus):
    return q.numerator * pow(q.denominator, -1, modulus) % modulus


def chain(a, b, modulus):
    return tuple(sum(a[j]*b[i] for i, j in enumerate(row)) % modulus for row in DIFF)


def precision(a, b, k):
    return min(((x-y) & -(x-y)).bit_length()-1 if x != y else k for x, y in zip(a, b))


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    assert [rigid(n) for n in range(4)] == [1, 1, 7, 97]
    print("V: marked orbit sizes matched the factorial squares through order 3.")
    roots = gaussian(4)
    i, j = K.index((0, 1, 2)), K.index((1, 1, 1))
    assert [roots[1][t] for t in (0,i,j)] == [
        {0: 1, 6: 2}, {8: 1, 10: 1, 12: 1}, {13: 3}]
    assert [roots[2][t] for t in (0,i,j)] == [
        {0: 7, 6: 10, 12: 16, 14: 6, 16: 6}, {8: 1, 14: 8, 16: 7, 18: 12, 20: 6, 22: 11},
        {19: 6, 21: 6, 23: 33}]
    cols = [column(a) for a in roots]
    assert cols[1][0] == Fraction(3588546683, 96889010407)
    for i, x in enumerate(X):
        for j, y in enumerate(X):
            raw = sum(prod(2+((u-v-h) % 3 == 0) for u, v in zip(x, y)) for h in range(3))
            assert cols[0][DIFF[i][j]] == Fraction(raw, 3*7**3)
    for col in cols:
        assert min(col) > 0 and residue(sum(col), 2) == 1
    print("V: Gaussian occupations gave b_n = 1, 3, 45, 1035, 30741 and both spectral tables.")
    kernels = [tuple(residue(x/sum(col), 4096) for x in col) for col in cols]
    c = kernels[0]
    assert all(precision(z, c, 12) >= 4 for z in kernels)
    assert precision(kernels[1], c, 12) == 4
    # Fixed lists can do better than the uniform guarantee.
    c2 = chain(c, c, 4096)
    for test, bits in ((chain(c2, c, 4096), 4), (chain(c2, kernels[1], 4096), 5),
                       (kernels[2], 7)):
        assert precision(test, c, 12) == bits
        i = IDX[(0, 0, 1)]
        assert (test[i]-c[i]) % (2**(bits+1)) == 2**bits
    print("VI: B_2 and C^2 B_1 preserve exactly 7 and 5 bits, respectively.")
    p = c
    for m in range(2, 258):
        p = chain(p, c, 4096)
        expect = 1 if m % 2 == 0 else 2+((m-1) & -(m-1)).bit_length()
        assert precision(p, c, 12) == expect
        assert sum(p) % 4096 == 1
    print("VI: raw-label convolutions verified the first failing bit for m = 2 through 257.")
    histories = [tuple(int(i == 0) for i in range(27))]
    for m in range(1, 6):
        histories = [chain(a, b, 4096) for a in histories for b in kernels]
        assert min(precision(z, c, 12) for z in histories) == (4 if m % 2 else 1)
    print("VI: 3905 normalized order lists matched the uniform limits through length 5.")


if __name__ == "__main__":
    main()
