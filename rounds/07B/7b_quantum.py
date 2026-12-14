"""Exact finite controls for the ternary channel note. Python 3.10+, standard library."""
from itertools import product
from math import inf

H = tuple(product(range(3), repeat=2))
V = tuple(product(range(3), repeat=4))
O = (0, 0, 0, 0)
P = {a: {1: 43, 2: 38, 3: 36}[len(set((*a, 0)))] for a in H}
assert sum(P.values()) == 343


def neg(z):
    return tuple(-a % 3 for a in z)


def bracket(w, z):
    a, b, c, d = w
    u, v, x, y = z
    return (c*u+d*v-a*x-b*y) % 3


def shift(c, s):
    a, b = c
    return ((a, b), (-b, a-b), (b-a, -a))[s % 3]


def mult(x, y):
    a, b = x
    c, d = y
    return a*c-b*d, a*d+b*c-b*d


def trace(c):
    return 2*c[0]-c[1]


def val(x):
    return (x & -x).bit_length()-1 if x else inf


def settings():
    groups = [tuple((0, 0, a, b) for a, b in H)]
    for s, t in H:
        groups.append(tuple((a, b, (s*a+t*b) % 3, (t*a-s*b) % 3) for a, b in H))
    assert {z for g in groups for z in g} == set(V)
    assert all(bracket(w, z) == 0 for g in groups for w in g for z in g)
    return groups


G = settings()
PAIR = [v for v in V if v < neg(v)]
CHAR = {z: tuple(bracket(w, z) for w in V) for z in V}
IDX = {z: i for i, z in enumerate(V)}
ADD = [[IDX[tuple((x+y) % 3 for x, y in zip(u, v))] for v in V] for u in V]


def witness(group, T, B, C, fill=False):
    q = 1 + 2**(8+(0 if C == inf else C))
    z, y = [v for v in group if v < neg(v)][:2]
    spec = {v: (1, 0) for v in PAIR if fill and v[:2] != (0, 0)}
    spec[z] = shift([(1, 2), (5, 0), (1, 0)][B-1], int(T == 3))
    if C < inf:
        spec[y] = (2**C, 0)
    weights = [9*q*P[w[:2]]+343*sum(trace(shift(c, -bracket(w, k)))
                                       for k, c in spec.items()) for w in V]
    den = 343*81*q
    assert min(weights) > 0 and sum(weights) == den and den % 2
    for i, h in enumerate(H):
        assert sum(weights[9*i:9*i+9]) == P[h]*81*q
    order, offset, ceiling = 1, inf, inf
    for k in PAIR:
        sums = [0, 0, 0]
        for j, x in zip(CHAR[k], weights):
            sums[j] += x
        mode = sums[0]-sums[2], sums[1]-sums[2]
        if k[:2] != (0, 0):
            assert mode == tuple(81*343*a for a in spec.get(k, (0, 0)))
        if fill:
            assert mode != (0, 0)
        a, b = mode
        h = min(val(a), val(b))
        if h:
            ceiling = min(ceiling, h)
        else:
            if b % 2:
                order = 3
            cube = mult(mult(mode, mode), mode)
            x, y = mult(cube, cube)
            offset = min(offset, min(val(x-den**6), val(y))-1)
    assert (order, offset, ceiling) == (T, B, C)
    return weights


def depth(T, B, C, m):
    n = m-1
    if n % T:
        return 0
    return 1 if n % 2 else min(C, B+val(n))


def check():
    tested = 0
    for T, B, C in product([1, 3], [1, 2, 3], [1, 2, 3, 5, inf]):
        for g in G[1:]:
            witness(g, T, B, C)
        for fill in (False, True):
            w = witness(G[1], T, B, C, fill)
            mod = 2**10
            row = [a*pow(sum(w), -1, mod) % mod for a in w]
            v = row
            for m in range(2, 18):
                new = [0]*81
                for p, line in zip(v, ADD):
                    for q, j in zip(row, line):
                        new[j] += p*q
                v = [r % mod for r in new]
                assert min(val(x-y) for x, y in zip(row, v)) == depth(T, B, C, m)
                tested += 1
    print(f"V. Ten commuting settings, 270 omitted-setting witnesses and {tested} exact power checks.")

    # Verify simultaneous approximation of the shift-only law in the
    # prescribed residue class of an incompatible example.
    w = witness(G[1], 3, 1, 5, True)
    D = sum(w)
    for j in [3, 7, 11, 15]:
        den = 343 * (1+2**(j+8))
        row = []
        mod = 2**6
        for i, a in enumerate(H):
            # Keep all nonzero phase weights positive while making them small.
            rest = [x * den * pow(D, -1, mod) % mod or mod
                    for x in w[i*9+1:i*9+9]]
            row += [P[a]*(den//343)-sum(rest)] + rest
        assert sum(row) == den and min(row) > 0
        assert all((x*D-y*den) % mod == 0 for x, y in zip(row, w))
        assert 2*sum(x for i, x in enumerate(row) if i % 9)*2**j < den
    print("V. Four fixed-profile rational lifts approach the shift law through diamond error < 2^-15.")

    # Shifted parity acts by x -> 2a-x with phase 2 b.(a-x).
    def parity(w, x):
        a, b, c, d = w
        u, v = x
        return ((2*a-u) % 3, (2*b-v) % 3), 2*(c*(a-u)+d*(b-v)) % 3

    for u, v in product(V, repeat=2):
        s = [0, 0, 0]
        for x in H:
            y, e = parity(u, x)
            z, f = parity(v, y)
            if x == z:
                s[(e+f) % 3] += 1
        assert (s[0]-s[2], s[1]-s[2]) == (9*(u == v), 0)
    print("V. All 6561 shifted-parity trace products certify the one-setting readout.")

    # Squared moduli of the normalized Fourier coefficients of omega^(x_1^2).
    probs = []
    for t in H:
        s = [0, 0, 0]
        for a, b in H:
            s[(a*a-t[0]*a-t[1]*b) % 3] += 1
        x, y = s[0]-s[2], s[1]-s[2]
        probs.append(x*x-x*y+y*y)
    assert probs == [27 if j == 0 else 0 for i, j in H]
    assert all(P[h] % 2 == int(h == (0, 0)) for h in H)
    assert shift((1, 0), 3) != shift((1, 0), 1)
    print("V. Quadratic phase and first-coordinate dephasing have the same one-use Bell law.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    check()
