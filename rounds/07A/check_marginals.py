"""Exact negative controls for Paper VII. Python 3.8+, standard library only."""
from fractions import Fraction as F
from itertools import combinations, product
from math import prod, ceil, log
from collections import Counter

CELLS = tuple(product(range(3), repeat=3))
PAIRS = tuple(combinations(range(3), 2))
TRIPLES = tuple(a for a in product(range(1, 10), repeat=3) if sum(a) - min(a) <= 10)


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def law(arms):
    den = 81 * 7**sum(arms)
    return {x: F(sum(prod(7**d - 1 + 3*(z == u) for z, d in zip(x, arms))
                      for u in range(3)), den) for x in CELLS}


def pairs(table):
    return {(i, j, a, b): sum(p for x, p in table.items() if (x[i], x[j]) == (a, b))
            for i, j in PAIRS for a, b in product(range(3), repeat=2)}


def residue(p, m):
    return (p.numerator * pow(p.denominator, -1, m)) % m


def record(table, m):
    return tuple(residue(table[x], m) for x in CELLS)


def main():
    original = law((1, 2, 4))
    plane, cube = original.copy(), original.copy()
    for i, j, z in product(range(2), range(2), (0, 2)):
        if z == 2:
            plane[i, j, z] += F((-1)**(i+j), 101)
        cube[i, j, z] += F((-1)**(i+j+z//2), 101)
    for table in (original, plane, cube):
        require(sum(table.values()) == 1 and min(table.values()) > 0, "probability")
        require(original[0, 0, 1] == table[0, 0, 1], "fourth entry")
    before, after = pairs(original), pairs(plane)
    require(after[0, 1, 0, 1]-before[0, 1, 0, 1] == -F(1, 101), "changed pair")
    require(all(before[t] == after[t] for t in before if t[1] == 2), "other pairs")
    require(before == pairs(cube), "all pairs")
    require(tuple(residue(before[i, j, 0, 1], 64) for i, j in PAIRS) == (10, 26, 16),
            "six-bit marginal entries")
    laws = [law(a) for a in TRIPLES]
    for k in range(1, 9):
        m = 2**k
        allowed = {record(table, m) for table in laws}
        require(record(original, m) in allowed, "positive control")
        require(record(cube, m) not in allowed, "corrupted table accepted")
        print(f"k={k}, {len(allowed)} distinct tables for {len(laws)} ordered triples, cube rejected")
    gap = F(7**8 - 1, 7**10)
    full = Counter(record(t,64) for t in laws)
    marginal = Counter(tuple(residue(p[i,j,0,1],64) for i,j in PAIRS)
                       for p in map(pairs, laws))
    require(Counter(full.values()) == {1:211,4:1}, "full fiber counts")
    require(Counter(marginal.values()) == {1:186,2:12,5:1}, "pair fiber counts")
    for m, risk in ((36749, F(1,10)), (37887, F(9,100))):
        # A positive Taylor partial sum rigorously certifies the upper risk bound.
        x = 2*m*gap**2/9
        term = total = F(1)
        for j in range(1, 21):
            term *= x/j
            total += term
        require(total*risk > 3, "one-sided risk guarantee")
        print(f"{m} trials certify sample risk below {risk}")
    print("Pair and full fiber sizes", Counter(marginal.values()), Counter(full.values()))
    print("P(001) residue and full-swap difference",
          residue(original[0, 0, 1], 64), gap)
    print("Sample bounds for D=10 and k=6",
          ceil(321*log(89/25)/(1372*gap**2)), ceil(2430/(16*gap**2)))
    print("Positive law, faulty plane and corrected cube controls passed.")


if __name__ == "__main__":
    main()
