"""Independent finite challenges for the language appendix and boundary queries.

The visibility experiment sums word weights. The cap check groups products
by determinant equality, without a spectral radius restriction. The query
tests use raw output sets on actual codes over prime fields.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product
from math import comb, prod


def visibility():
    # Exact sum on words. Truncation must retain every visible diagonal label.
    expected = {
        1: (3, 3, 2), 2: (7, 9, 5), 3: (15, 21, 12), 4: (31, 52, 30),
        5: (63, 122, 74), 6: (127, 278, 177), 8: (1527, 2284, 1280),
    }
    for n, target in expected.items():
        weights, invisible = [], []
        seen = [0, 0]
        moduli = 2**max(1, n//4), 3**max(1, n//6)
        for word in product((1, 2, 3), repeat=n):
            a = prod(word)
            flags = [a % m != 0 for m in moduli]
            seen = [x + y for x, y in zip(seen, flags)]
            weights.append(a*a)
            if not any(flags):
                invisible.append(a*a)
        norm = sum(weights)
        assert norm == 14**n and norm % 10 != 0

        def min_kept(eligible):
            dropped = count = 0
            for w in sorted(eligible):
                if (dropped+w)*10 > norm:
                    break
                count += 1
                dropped += w
            return len(weights) - count

        v = len(weights) - len(invisible)
        row = v, min_kept(invisible), max(max(seen), min_kept(weights))
        assert row == target
        if n == 2:
            assert F(sum(invisible), norm) == F(18, 49)
        if n == 8:
            by_weight = sorted(invisible, reverse=True)
            assert [sum(by_weight[i:]) for i in (0, 756, 757)] == [
                1055398464, 147654144, 147467520]
            assert 10*147467520 < norm < 10*147654144
        print("IX words", n, "visible union, diagonal, products", *row)

    # A second calculation sums probabilities by inclusion-exclusion.
    # Here I and J are negatively correlated. Do not multiply the marginals.
    for n in (2, 8, 32, 128, 256):
        k, h = max(1, n//4), max(1, n//6)
        left = sum(comb(n, i)*4**i*10**(n-i) for i in range(k))
        right = sum(comb(n, j)*9**j*5**(n-j) for j in range(h))
        joint = sum(comb(n, i)*4**i*comb(n-i, j)*9**j
                    for i in range(k) for j in range(h))
        loss = 1 - F(left + right - joint, 14**n)
        if n == 2:
            assert loss == F(18, 49)
        if n == 8:
            assert loss == F(1055398464, 1475789056)
        if n == 256:
            assert loss > F(9, 10)
        print("IX visible-only loss per million, floor", n, int(loss*10**6))


def denominator():
    # The competitor (2+1/q)J has loss <=8. Thus every entry of any
    # better candidate differs by <3 from the corresponding target.
    # No assumption about its distance from 2 or the deviation numerator.
    for Q in range(1, 16):
        q = Q - (Q % 2 == 0)

        def pair_losses(center):
            entries = sorted({F(a, b) for b in range(1, Q+1, 2)
                              for a in range((center-3)*b+1, (center+3)*b, 2)})
            best = {}
            for x, y in combinations_with_replacement(entries, 2):
                value = (x-center)**2 + (y-center)**2
                if value <= 8:
                    key = x*y
                    best[key] = min(best.get(key, value), value)
            return best

        diag, off = pair_losses(3), pair_losses(1)
        optimum = min(diag[x]+off[x] for x in diag.keys() & off.keys())
        assert optimum == 4 + F(4, q*q)
    print("IX denominator caps 1 through 15, full loss box passed")


def parity_block():
    # Compute completed readings only. Modulo two, a cue 0 can contribute
    # only a V and a cue 1 only an N. Packed bits index actual fragments.
    def rank(rows):
        pivots = {}
        for v in rows:
            while v:
                p = v.bit_length()
                if p not in pivots:
                    pivots[p] = v
                    break
                v ^= pivots[p]
        return len(pivots)

    for d in range(4):
        m = 2*d+2
        words = [''.join(w) for i in range(m+1) for w in product("01", repeat=i)]
        contexts = [(w[:i], w[i:]) for w in words for i in range(len(w)+1)]

        def response(z):
            return 0 if '00' in z else comb(z.count('0'), d) % 2

        def test(l, r):
            return sum(response(l+w+r) << i for i, w in enumerate(words))

        rows = [test(l, r) for l, r in contexts]
        dim = 4*(d+1)
        assert rank(rows) == dim
        shorter = [v for v, (l, r) in zip(rows, contexts) if len(l+r) < m]
        assert rank(shorter) == dim-1
        mask = (1 << sum(len(w) < m for w in words)) - 1
        assert rank(v & mask for v in rows) == dim-1
    print("IX completed-context blocks, orders 0 through 3 passed")


def dot(x, y, p):
    return sum(a*b for a, b in zip(x, y)) % p


def unit(n, i):
    return tuple(int(j == i) for j in range(n))


def difference(a, t, b, p):
    return tuple((x-t*y) % p for x, y in zip(a, b))


def reduced_bases(n, d, p):
    """One reduced row echelon matrix for every d-dimensional subspace."""
    for pivots in combinations(range(n), d):
        slots = [(i, j) for i, c in enumerate(pivots)
                 for j in range(c+1, n) if j not in pivots]
        for values in product(range(p), repeat=len(slots)):
            rows = [list(unit(n, j)) for j in pivots]
            for (i, j), v in zip(slots, values):
                rows[i][j] = v
            yield tuple(map(tuple, rows))


@lru_cache(None)
def span(rows, n, p):
    cols = list(zip(*rows)) if rows else [()] * n
    return frozenset(tuple(dot(c, t, p) for c in cols)
                     for t in product(range(p), repeat=len(rows)))


@lru_cache(None)
def cover(n, w, p):
    e = tuple(unit(n, i) for i in range(n))
    if n == w:
        blocks = [e]
    elif w == 1:
        blocks = list(reduced_bases(n, 1, p))
    elif w == n-1:
        blocks = [e[:-2]+(difference(e[-2], t, e[-1], p),) for t in range(p)]
        blocks += [e[:-2]+(e[-1],)]
    else:
        assert (n, w) == (4, 2)
        # The graph of multiplication by a+bX on F_p[X]/(X^2-dX-c).
        c, d = {2: (1, 1), 3: (2, 0)}[p]
        blocks = [((1, 0, a, b), (0, 1, b*c % p, (a+b*d) % p))
                  for a, b in product(range(p), repeat=2)]
        blocks += [e[-2:]]
    assert len(blocks) == (p**n-2)//(p**w-1)+1
    assert len(set().union(*(span(b, n, p) for b in blocks))) == p**n
    return tuple(blocks)


def oracle(code, p, m, b):
    log = []

    def deficient(rows):
        assert 1 <= len(rows) <= b
        assert len(span(tuple(rows), m, p)) == p**len(rows)
        outputs = {tuple(dot(row, z, p) for row in rows) for z in code}
        log.append(len(outputs))
        return len(outputs) < p**len(rows)

    return deficient, log


def eliminate(code, p, m, b):
    """Recover C via queries lifted to original coordinates and stored rows."""
    ask, log = oracle(code, p, m, b)
    live = list(range(m))
    equations = []
    while live:
        n = len(live)
        w = min(b, n)
        blocks = cover(n, w, p)
        start = len(log)
        for block in blocks:
            rows = [tuple(r[live.index(i)] if i in live else 0 for i in range(m))
                    for r in block]
            if ask(rows):
                break
        else:
            break
        for row in rows[:]:
            other = [r for r in rows if r != row]
            if other and ask(other):
                rows = other
        v, basis = rows[-1], rows[:-1]
        eq = v
        for i, u in enumerate(basis):
            rest = basis[:i] + basis[i+1:]
            chosen = next((t for t in range(1, p-1)
                           if ask(rest + [difference(v, t, u, p)])), p-1)
            eq = difference(eq, chosen, u, p)
        assert len(log)-start <= len(blocks)+w+(p-2)*(w-1)
        live.remove(next(i for i in live if eq[i]))
        equations.append(eq)
    result = frozenset(x for x in product(range(p), repeat=m)
                       if all(dot(r, x, p) == 0 for r in equations))
    assert result == code
    return len(log)


def line_search(code, p, m, allow_zero):
    """Probe hyperplanes by an explicit basis, then test one candidate line."""
    ask, log = oracle(code, p, m, m-1)
    e = [unit(m, j) for j in range(m)]
    for i in range(m-1):
        if not ask(e[:i]+e[i+1:]):
            break
    else:
        return e[-1], len(log)
    x = list(e[i])
    for j in range(i+1, m):
        x[j] = p-1
        for t in range(p-1):
            rows = [e[k] for k in range(m) if k not in (i, j)]
            if ask(rows + [difference(e[i], -t, e[j], p)]):
                x[j] = t
                break
    if allow_zero and all(size == p**(m-1) for size in log):
        if not ask([tuple(x)]):
            return None, len(log)
    return tuple(x), len(log)


def boundaries():
    for p, m, expected in ((2, 2, 5), (3, 2, 6), (5, 2, 8), (2, 3, 16),
                           (3, 3, 28), (5, 3, 64), (2, 4, 67), (3, 4, 212)):
        universe = frozenset(product(range(p), repeat=m))
        cases = [None] + [x for x, in reduced_bases(m, 1, p)]
        costs, guaranteed = [], []
        for x in cases:
            code = universe if x is None else frozenset(
                z for z in universe if dot(x, z, p) == 0)
            if x is not None:
                known, queries = line_search(code, p, m, False)
                assert known == x
                guaranteed.append(queries)
            result, cost = line_search(code, p, m, True)
            assert x == result
            costs.append(cost)
        assert max(costs) == (m-1)*(p-1)+2
        assert max(guaranteed) == (m-1)*(p-1)+1
        codes = {span(rows, m, p) for d in range(m+1)
                 for rows in reduced_bases(m, d, p)}
        assert len(codes) == expected
        depths = [max(eliminate(c, p, m, b) for c in codes) for b in range(1, m+1)]
        print("VIII q, m, codes, line depths without and with zero, elimination depths",
              p, m, len(codes), max(guaranteed), max(costs), *depths)
    # Failure of independence: with probability 1/10 a fixed fault persists.
    bound = 8*F(3, 5)**15
    assert bound < F(4, 1000) < F(1, 10)
    print("VIII one persistent fault exceeds the independent repetition bound")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    visibility()
    denominator()
    parity_block()
    boundaries()
