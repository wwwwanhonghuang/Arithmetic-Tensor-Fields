"""Independent count of zero-boundary momentum extensions for Paper V.

Assign three coordinates to each white tetrahedron, then impose the black
vertex equations. This avoids tracing strands and computing face lengths.
Only connected diagrams with a marked color-zero line are counted.
"""

from collections import Counter
from itertools import permutations, product
from math import factorial


# At a white vertex, use a=q01, b=q02 and c=q12. Antisymmetry and the
# four zero line sums determine every other entry of the momentum matrix.
WHITE = {
    (0, 1): (1, 0, 0),
    (0, 2): (0, 1, 0),
    (0, 3): (-1, -1, 0),
    (1, 2): (0, 0, 1),
    (1, 3): (1, 0, -1),
    (2, 3): (0, 1, 1),
}


def nullity(rows, width):
    """Kernel dimension over F_3, without recourse to a numerical rank."""
    pivots = {}
    for row in rows:
        for j in range(width):
            if row[j] == 0:
                continue
            if j not in pivots:
                pivots[j] = row if row[j] == 1 else [(-x) % 3 for x in row]
                break
            multiplier = row[j]
            for i in range(j, width):
                row[i] = (row[i] - multiplier * pivots[j][i]) % 3
    return width - len(pivots)


def constraints(p, n):
    # p[i][b] labels the white endpoint of the color-i line from black b.
    # Closing the marked pair by the identity color-zero matching is valid
    # at zero boundary momentum. Set a=b=0 at white zero, hence q03=0.
    for j in range(2):
        row = [0] * (3*n)
        row[j] = 1
        yield row

    # Each black line inherits its white endpoint's momentum row. The
    # black vertex must identify q_ij and -q_ji for all six color pairs.
    for b in range(n):
        for (i, j), coefficients in WHITE.items():
            row = [0] * (3*n)
            for v, c in enumerate(coefficients):
                u, w = 3*p[i][b] + v, 3*p[j][b] + v
                row[u] = (row[u] + c) % 3
                row[w] = (row[w] - c) % 3
            yield row


def count(n):
    identity = tuple(range(n))
    counts = Counter()
    for matchings in product(permutations(identity), repeat=3):
        # Collapse each matched color-zero pair to one point. Connectivity
        # is transitivity of the permutations of the other three colors.
        reached = {0}
        for _ in range(n):
            reached.update(pi[v] for v in tuple(reached) for pi in matchings)
        if len(reached) < n:
            continue
        p = (identity,) + matchings
        counts[nullity(constraints(p, n), 3*n)] += 1

    # The marked pair stays fixed. Simultaneous relabelings of all other
    # pairs act freely by transitivity and preservation of the colors.
    copies = factorial(n-1)
    assert all(v % copies == 0 for v in counts.values())
    return {d: value // copies for d, value in counts.items()}


def main():
    expected = [
        ((1,), 1, 3),
        ((3, 4), 7, 45),
        ((39, 36, 22), 97, 1035),
        ((869, 768, 366, 140), 2143, 30741),
    ]
    for n, (hist, total, scalar) in enumerate(expected, start=1):
        counts = count(n)
        assert counts == dict(enumerate(hist, start=1))
        assert sum(counts.values()) == total
        assert sum(3**d * v for d, v in counts.items()) == scalar
        print(f"V order {n}: by dimension {hist}, a={total}, b={scalar}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions to run the checks")
    main()
