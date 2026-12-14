"""Independent finite audit of I, VII and VIII with integer arithmetic."""
from collections import defaultdict
from functools import lru_cache
from itertools import combinations, product


def join_test():
    # Left face words x-u and z. Right face word y-u-z.
    def w(t):
        return 3 if t % 3 == 0 else 2

    def table(full):
        return [sum(w(x-u)*w(z)*w(y-u-r)
                    for u, z, r in product(range(3), repeat=3) if not full or z == r)
                for x, y in product(range(3), repeat=2)]

    a, b = table(True), table(False)
    assert sum(a) % 2 == sum(b) % 2 == 1
    assert [t % 2 for t in a] == [int(i == j) for i, j in product(range(3), repeat=2)]
    assert all(t % 2 for t in b)
    print("I-A. Omitting one shared variable changes flat support from 3 to 9 entries.")


def rank2(rows):
    # Whole columns are represented by bits. Eliminate one column at a time.
    rows = list(rows)
    pivots = 0
    while any(rows):
        x = max(rows)
        rows.remove(x)
        rows = [r ^ x if r ^ x < r else r for r in rows]
        pivots += 1
    return pivots


def matching_test():
    # Two independent ternary trits at each corner. Cyclic order x,y,w,z.
    letters = list(product(range(3), repeat=2))
    rank = []
    for x in letters:
        mat = []
        for y in letters:
            row = 0
            for i, z in enumerate(letters):
                s = sum(all((c-a-b) % 3 == (d-a+b) % 3 == 0
                            for a, b, c, d in zip(x, y, z, w)) for w in letters)
                row |= (s % 2) << i
            mat.append(row)
        assert rank2(mat) == 9
        rank.extend(rank2(mat[:i] + [mat[i] ^ (1 << j)] + mat[i+1:])
                    for i, j in product(range(9), repeat=2))
    assert len(rank) == 729 and set(rank) == {8, 9}
    # Exact integer comparison for the weaker spectral exclusion.
    assert 19**5 < 8**5 * 9**2
    print("I-B. Opposite-corner sums have rank 9 on all rows and 8 or 9 after any one bit flip.")


def star_tables():
    triples = list(product(range(3), repeat=3))
    pairs = [(0, 1), (0, 2), (1, 2)]
    model = {}
    # Use the integer transition numerators, without a spectral expansion.
    move = [[(i == j) + 2 for i in range(3)] for j in range(3)]
    powers = [[[int(i == j) for i in range(3)] for j in range(3)]]
    for _ in range(11):
        powers.append([[sum(a*b for a, b in zip(v, w)) for v in powers[-1]]
                       for w in move])
    for lens in product(range(1, 12), repeat=3):
        d = max(lens[i] + lens[j] for i, j in pairs)
        if d > 12:
            continue
        A, B, C = [powers[t] for t in lens]
        den = 3 * 7**sum(lens)
        table = {xyz: sum(A[xyz[0]][l]*B[xyz[1]][l]*C[xyz[2]][l] for l in range(3))
                 for xyz in triples}
        assert sum(table.values()) == den
        marg = [sum(c for xyz, c in table.items() if (xyz[i], xyz[j]) == (0, 1))
                for i, j in pairs]
        corr = []
        for i, j in pairs:
            same = sum(c for xyz, c in table.items() if xyz[i] == xyz[j])
            a, rem = divmod((3*same-den)*7**12, 2*den)
            assert not rem and a == 7**(12-lens[i]-lens[j])
            corr.append(a)
        model[lens] = d, den, table, marg, corr
    wins = 0
    for k in range(1, 10):
        mod = 2**k
        period = next(i for i in range(1, mod+1) if pow(7, i, mod) == 1)
        full, partial, probes = {}, {}, {}
        for lens, (_, den, table, marg, _) in model.items():
            inv = pow(den, -1, mod)
            full[lens] = tuple(x*inv % mod for x in table.values())
            partial[lens] = tuple(x*inv % mod for x in marg)
            probes[lens] = tuple(table[p]*inv % mod for p in
                                 [(0, 0, 1), (0, 1, 0), (1, 0, 0), (0, 1, 2)])
        if k == 2:
            u, v = (1, 1, 1), (2, 2, 2)
            assert full[u] != full[v] and partial[u] == partial[v]
        assert len(set(full.values())) == len(set(probes.values()))
        for D in range(2, 13):
            expected = (7**period - 1)*7**(12-D) if period <= D-2 else None
            for readings in [full, partial]:
                classes = defaultdict(list)
                for lens, (d, _, _, _, corr) in model.items():
                    if d <= D:
                        classes[readings[lens]].append(corr)
                gap = min((max(abs(x-y) for x, y in zip(a, b))
                           for group in classes.values() for a, b in combinations(group, 2)),
                          default=None)
                assert gap == expected
            wins += 1
    print(f"VII-A. Pair-only and full-table worst-case gaps agree at all {wins} precision/range settings.")


def probe_search(q, m):
    # In F4 use {0,1,x,1+x} with x^2=x+1.
    def add(a, b):
        return a ^ b if q == 4 else (a+b) % q

    def mul(a, b):
        if q != 4:
            return (a*b) % q
        return ((0,0,0,0), (0,1,2,3), (0,2,3,1), (0,3,1,2))[a][b]

    def dot(x, y):
        r = 0
        for a, b in zip(x, y):
            r = add(r, mul(a, b))
        return r

    V = list(product(range(q), repeat=m))
    origin = frozenset([V[0]])
    spaces = {origin: ()}
    pending = [origin]
    while pending:
        S = pending.pop()
        for v in V:
            if v not in S:
                T = frozenset(tuple(add(a, mul(c, b)) for a, b in zip(w, v))
                              for w in S for c in range(q))
                if T not in spaces:
                    spaces[T] = spaces[S] + (v,)
                    pending.append(T)
    ordered = sorted(spaces, key=lambda S: (len(S), sorted(S)))
    # The response is the rank of the nonempty disjoint rows.
    masks = defaultdict(list)
    for U in ordered[1:]:
        blocks = defaultdict(int)
        for i, C in enumerate(ordered):
            images = {tuple(dot(row, x) for row in spaces[U]) for x in C}
            inter = sum(all(dot(v, x) == 0 for x in C) for v in U)
            assert inter*len(images) == len(U)
            blocks[len(images)] |= 1 << i
        masks[len(spaces[U])].append(tuple(blocks.values()))
    full = (1 << len(ordered)) - 1
    values = []
    for b in range(1, m+1):
        partitions = [p for width in range(1, b+1) for p in masks[width]]
        # Exact minimax on all decision trees, with all distinct response partitions.
        @lru_cache(None)
        def depth(S, detect):
            if S.bit_count() <= 1 or (detect and not (S >> (len(ordered)-1))):
                return 0
            best = len(ordered)
            for p in partitions:
                pieces = [block & S for block in p if block & S]
                if len(pieces) < 2:
                    continue
                best = min(best, 1 + max(depth(z, detect) for z in pieces))
            return best

        detection, recovery = depth(full, True), depth(full, False)
        ceiling = lambda n, w: (q**n - 1 + q**w - 2) // (q**w - 1)
        assert detection == ceiling(m, b)
        assert detection <= recovery <= sum(ceiling(n, min(n,b)) + q*min(n,b)
                                            for n in range(1,m+1))
        assert recovery >= (m-1)*(q-1) + 2
        assert (b+1)**recovery >= len(ordered) >= q**(m*m//4)
        if b == 1:
            assert detection == recovery
        values.append((detection, recovery))
        depth.cache_clear()
    print(f"VIII-A/B. q={q}, m={m}, {len(ordered)} codes, exact (detect, recover) by width {values}.")
    return values


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions for the audit.")
    join_test()
    matching_test()
    star_tables()
    assert probe_search(2, 3) == [(7,7), (3,4), (1,4)]
    assert probe_search(3, 3) == [(13,13), (4,6), (1,6)]
    assert probe_search(4, 2) == [(5,5), (1,5)]
