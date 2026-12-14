"""Per-diagram checks of single-line precision. All calculations use integers."""
from itertools import product, permutations
from collections import Counter

P = tuple((a, b, (-a-b) % 3) for a, b in product(range(3), repeat=2))
ZERO = P[0]


def Q(a, b, c):
    t = ((a, b, -a-b), (-a, c, a-c), (-b, -c, b+c), (a+b, c-a, -b-c))
    return tuple(tuple(x % 3 for x in r) for r in t)


ROWS = tuple(Q(*x) for x in product(range(3), repeat=3))
RSET = set(ROWS)
S = {r: sum(x != 0 for x in r) for r in P}
MOD = 2**32
Z = pow(7, -1, MOD)


def val(x):
    return (x & -x).bit_length()-1 if x % MOD else 32


def graphs(n):
    # Index zero at each end meets an external mark, other zero-color
    # propagators match identically. A permutation maps negative to positive.
    for perm in product(tuple(permutations(range(n))), repeat=3):
        seen = {0}
        for _ in range(n):
            seen |= {p[i] for p in perm for i in seen}
        if len(seen) == n:
            yield [(i, p, q, r) for i, (p, q, r) in enumerate(zip(*perm))]


def assignments(g):
    out = {k: [] for k in P}
    for a in product(ROWS, repeat=len(g)):
        # The negative zero-color mark has the same momentum as the first mark.
        # Test all conjugate vertex triples, including their zero-color rows.
        for i, p, q, r in g:
            if (a[i][0], a[p][1], a[q][2], a[r][3]) not in RSET:
                break
        else:
            k = a[0][0]
            lines = tuple(row for v in a for row in v)+(k,)
            length = sum(map(S.get, lines))
            assert (length-S[k]) % 2 == 0
            out[k].append((lines, pow(Z, length, MOD)))
    assert len({len(v) for v in out.values()}) == 1 and len(out[ZERO]) % 2
    return out


def check_graph(g, counts):
    a = assignments(g)
    old = {k: sum(t for row, t in a[k]) for k in P}
    for j in range(4*len(g)+1):
        hspace = {row[j] for row, t in a[ZERO]}
        assert {row[j] for k in P for row, t in a[k]} == set(P)
        plane = len(hspace) == 9
        line = len(hspace) == 3 and (1, 1, 1) in hspace
        counts['plane' if plane else 'constant line' if line else 'zero slot'] += 1
        for m in [2, 3, 5]:
            y = pow(Z, m-1, MOD)
            h = val(y-1)
            new = {k: sum(t*pow(y, S[row[j]], MOD) for row, t in a[k]) for k in P}
            assert new[ZERO] % 2
            raw = min(val(new[k]-old[k]) for k in P)
            norm = min(val(new[k]*old[ZERO]-old[k]*new[ZERO]) for k in P)
            assert raw == h+int(plane or line)
            if plane:
                assert norm >= h+4
            elif line:
                assert norm >= min(2*h, h+4) and (h >= 4 or norm == 2*h)
            else:
                assert norm == h


def check_cosets():
    for m in range(2, 66):
        y = pow(Z, m-1, MOD)
        h = val(y-1)
        assert 6*(y*y-1)+2*(y**3-1) == 2*(y-1)*(y+2)**2
        assert val(2*(y**3-1)) == h+1 and val(3*(y*y-1)) >= h+1
        assert val(3*(3*y*y-1-2*y**3)) == 2*h


def constant_line():
    # The permutations send conjugate vertices to positive partners.
    g = ((3, 2, 1, 0, 5, 4), (0, 3, 4, 2, 1, 5), (4, 2, 1, 5, 0, 3))
    seen = {0}
    for _ in range(6):
        seen |= {r[i] for i in seen for r in g}
    assert seen == set(range(6))
    spectra = {}
    for k in P:
        u, v, _ = k
        terms = []
        for A, J, X in product(range(3), repeat=3):
            B, D, Y = (u+v-J) % 3, (-J-v) % 3, (X+v-J) % 3
            vectors = [(u, A, A, u, B, B), (v, J, J, J, J, D), (X, Y, X, X, Y, Y)]
            rows = [Q(*args) for args in zip(*vectors)]
            for i in range(6):
                t = (rows[i][0],)+tuple(rows[r[i]][j] for j, r in enumerate(g, 1))
                assert t in RSET
            weight = S[k]+sum(S[r] for vertex in rows for r in vertex)
            terms.append((rows[5][0], pow(Z, weight, MOD)))
        spectra[k] = terms
    assert {e for e, _ in spectra[ZERO]} == {(j, j, j) for j in range(3)}
    old = {k: sum(x for e, x in spectra[k]) for k in P}
    out = []
    for m in [2, 3, 5]:
        a = {k: sum(x*pow(Z, (m-1)*S[e], MOD) for e, x in spectra[k]) for k in P}
        h = val(pow(Z, m-1, MOD)-1)
        raw = min(val(a[k]-old[k]) for k in P)
        norm = min(val(a[k]*old[ZERO]-old[k]*a[ZERO]) for k in P)
        assert raw == h+1 and norm >= min(2*h, h+4)
        out.append((m, raw, norm))
    print("V. Sixth-order constant-line example (factor, raw, normalized):", out)


def main():
    check_cosets()
    constant_line()
    counts = Counter()
    for n in [1, 2, 3]:
        c = 0
        for g in graphs(n):
            c += 1
            check_graph(g, counts)
        assert c == (1, 7, 194)[n-1]
    print("V. Connected labeled diagrams after fixing zero-color matches: 1, 7, 194.")
    print("V. Single-line checks at subdivisions 2, 3 and 5:", sorted(counts.items()))
    print("V. Independent plane and constant-line polynomials checked at 64 depths.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    main()
