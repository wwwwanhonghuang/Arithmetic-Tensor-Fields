"""B24 finite common-rule mixtures. Python 3.10+, standard library only.

Independently enumerate the seven marked types at order two and evaluate
the 27-term parametrization of one order-six graph per momentum. Compare
direct changes of strand lengths with the proposed four-digit formula.
No per-graph normalization occurs before the sum.
"""
from collections import Counter
from itertools import product

MOD = 2**32
Z = pow(7, -1, MOD)
P = tuple((a, b, (-a-b) % 3) for a, b in product(range(3), repeat=2))
ZERO = (0, 0, 0)


def val(x):
    y = x % MOD
    return (y & -y).bit_length() - 1 if y else 32


def weight(row):
    return sum(x != 0 for x in row)


def vertex(a, b, c):
    return ((a, b, (-a-b) % 3), (-a % 3, c, (a-c) % 3),
            (-b % 3, -c % 3, (b+c) % 3),
            ((a+b) % 3, (c-a) % 3, (-b-c) % 3))


VERTICES = set(vertex(*u) for u in product(range(3), repeat=3))


def terms(rows, permutations, out):
    """Check both ends and record one length contribution per propagator."""
    k = rows[0][0]
    for i, row in enumerate(rows):
        incident = (row[0],) + tuple(rows[p[i]][j] for j, p in enumerate(permutations, 1))
        if incident not in VERTICES:
            return False
    lines = tuple(x for row in rows for x in row) + (k,)
    length = sum(map(weight, lines))
    assert length >= weight(k) and (length - weight(k)) % 2 == 0
    out[k].append((lines, length))
    return True


def second_order():
    """At order two only the empty swap pattern disconnects."""
    for mask in range(1, 8):
        perms = tuple((1, 0) if mask & (1 << c) else (0, 1) for c in range(3))
        table = {k: [] for k in P}
        for rows in product(VERTICES, repeat=2):
            terms(rows, perms, table)
        assert {len(t) for t in table.values()} == {3 if mask.bit_count() == 2 else 9}
        yield table


def sixth_order():
    """Use the B16 parametrization and check each matching and distinct lift."""
    perms = ((3, 2, 1, 0, 5, 4), (0, 3, 4, 2, 1, 5), (4, 2, 1, 5, 0, 3))
    table = {k: [] for k in P}
    for u, v, _ in P:
        for a, j, x in product(range(3), repeat=3):
            b, d, y = (u+v-j) % 3, (-j-v) % 3, (x+v-j) % 3
            arrays = ((u, a, a, u, b, b), (v, j, j, j, j, d), (x, y, x, x, y, y))
            rows = tuple(vertex(*args) for args in zip(*arrays))
            assert terms(rows, perms, table)
    assert all(len(t) == len(set(t)) == 27 for t in table.values())
    return table


def contribution(table, j, m):
    """Compute S(T,1), S(T,Y) from strand lengths and N delta from coset type."""
    y = pow(Z, m-1, MOD)
    space = {lines[j] for lines, _ in table[ZERO]}
    n, rem = divmod(len(table[ZERO]), len(space))
    assert not rem and n % 2 == 1
    cls = {1: "zero", 3: "constant" if (1, 1, 1) in space else "coordinate",
           9: "plane"}[len(space)]
    before, after, predicted = [], [], []
    for k in P:
        old = new = 0
        counts = Counter()
        for lines, length in table[k]:
            row = lines[j]
            counts[row] += 1
            old += pow(Z, length, MOD)
            new += pow(Z, length+(m-1)*weight(row), MOD)
        # Remove the common external factor z^s(k) so S is compared exactly.
        before.append(old * 7**weight(k) % MOD)
        after.append(new * 7**weight(k) % MOD)
        assert len(counts) == len(space) and set(counts.values()) == {n}
        representative = next(iter(counts))
        coset = {tuple((u+v) % 3 for u, v in zip(representative, h)) for h in space}
        assert set(counts) == coset
        if ZERO in coset:
            delta = 0
        elif cls == "zero":
            delta = y**weight(representative) - 1
        elif cls == "coordinate":
            delta = y**3 - 1
        else:
            assert cls == "constant"
            delta = -(y-1)**2*(2*y+1)
        predicted.append(n * delta % MOD)
    return cls, len(table[ZERO]), before, after, predicted


def compare(blocks, coeffs, h):
    assert len(blocks) == len(coeffs)
    d = sum(w*b[1] for w, b in zip(coeffs, blocks))
    if d % 2 == 0:
        raise ValueError("Even mass. Unit normalization is unavailable.")
    old, new, delta = [
        [sum(w*x for w, x in zip(coeffs, col))
         for col in zip(*(b[i] for b in blocks))] for i in (2, 3, 4)]
    assert old[0] % 2 == new[0] % 2 == d % 2 == 1
    cross = [v*old[0] - u*new[0] for u, v in zip(old, new)]
    assert all((c-d*f) % 2**(h+4) == 0 for c, f in zip(cross, delta))
    observed = min(map(val, cross))
    forecast = min(map(val, delta))
    assert min(observed, h+4) == min(forecast, h+4)
    return observed


def reduced_histogram(sign, options, y, h):
    """Independent count by the four projective boundary rows.

    After division by Y-1 the polynomial prediction modulo 8 is an
    evaluation at sign = -1 (even m) or +1 (odd m). Count its outputs
    by adding one graph at a time, and check the row formula against
    every directly enumerated coset, including both signs of each mode.
    """
    assert y % 8 == sign % 8 and h + 3 < 32
    unit = pow((y-1) // (2**h), -1, 8)

    def g(r):
        return sum(sign**j for j in range(r))

    def row(mask, color, k):
        c = mask.bit_count()
        if c == 1:
            i = mask.bit_length() - 1
            return 3*g(3)*int(k[i] != 0) if color in (0, i+1) else 0
        a = 1 if c == 2 else 3
        return a * (3*g(weight(k)) if color == 0 else g(3)*int(k[color-1] != 0))

    reps = [i for i, k in enumerate(P) if k in {(0, 1, 2), (1, 0, 2), (1, 2, 0), (1, 1, 1)}]
    dist = Counter({(0, 0, 0, 0): 1})
    for mask, group in enumerate(options, 1):
        new = Counter()
        for c, block in enumerate(group):
            values = [row(mask, c, k) % 8 for k in P]
            assert all(x % 2**h == 0 for x in block[4])
            assert values == [x // (2**h) * unit % 8 for x in block[4]]
            for v, count in dist.items():
                key = tuple((j + values[i]) % 8 for j, i in zip(v, reps))
                new[key] += count
        dist = new
    assert (0, 0, 0, 0) not in dist
    counts = Counter()
    for v, count in dist.items():
        counts[h + min(map(val, v))] += count
    return counts


def main():
    tables = list(second_order())
    sixth = sixth_order()
    bare = {k: [((k,), weight(k))] for k in P}
    seen = set()
    checks = 0
    for m in (2, 3, 5):
        h = val(pow(Z, m-1, MOD)-1)
        assert h + 4 < 32
        # Choose a color at the positive vertex away from the external mark.
        options = [[contribution(table, j, m) for j in range(4, 8)] for table in tables]
        counts = Counter()
        for blocks in product(*options):
            depth = compare(blocks, [1]*7, h)
            assert depth < 32
            counts[depth] += 1
            checks += 1
        assert sum(counts.values()) == 4**7
        reduced = reduced_histogram(-1 if m % 2 == 0 else 1, options, pow(Z, m-1, MOD), h)
        assert counts == reduced
        expected = (14336, 1616, 432) if m % 2 == 0 else (14336, 1568, 480)
        assert tuple(counts[h+j] for j in range(3)) == expected
        print(f"Factor {m}, baseline h={h}. Order-two depths and counts {sorted(counts.items())}.")
        # Three actual diagrams plus the bare line, with pairwise different classes.
        samples = {b[0]: b for group in options for b in group}
        samples["constant"] = contribution(sixth, 20, m)
        samples["zero"] = contribution(bare, 0, m)
        assert all(cls == b[0] for cls, b in samples.items()) and len(samples) == 4
        seen.update(samples)
        blocks = [samples[key] for key in ("zero", "coordinate", "constant", "plane")]
        for weights in product(range(-2, 3), repeat=4):
            if sum(weights) % 2 == 1:
                compare(blocks, weights, h)
                checks += 1
        closed = blocks[2:]
        assert compare(closed, [1, 2], h) >= min(2*h, h+4)
        assert compare(closed, [0, 1], h) >= h+4
        if h < 4:
            assert compare(closed, [1, 2], h) == 2*h
        try:
            compare(closed, [1, 1], h)
        except ValueError:
            pass
        else:
            raise AssertionError("Even normalization admitted")
    print(f"Checked {checks} order-two or signed mixtures, nine modes each. Classes {sorted(seen)}.")
    print("The closed-row controls passed and the even-mass cases were excluded.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    main()
