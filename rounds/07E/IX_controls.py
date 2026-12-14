"""Finite controls for serial width, normalized histories and output growth in Paper IX.

The exact computations below check instances of the written arguments. They do
not prove a lower bound over all rational realizations.
"""
from fractions import Fraction as F
from itertools import product
from math import comb
from collections import defaultdict


def valuation(x):
    if x == 0:
        raise ValueError("zero has no finite valuation")
    return (x & -x).bit_length() - 1


def width(matrix, m):
    """By row and column elimination over Z/m with m a power of two."""
    a = [[x % m for x in row] for row in matrix]
    count = 0
    while a and a[0]:
        nz = [(valuation(x), i, j) for i, row in enumerate(a) for j, x in enumerate(row) if x]
        if not nz:
            return count
        e, i, j = min(nz)
        a[0], a[i] = a[i], a[0]
        for row in a:
            row[0], row[j] = row[j], row[0]
        scale = pow(a[0][0] >> e, -1, m)
        pivot = [x*scale % m for x in a[0]]
        assert pivot[0] == 1 << e
        # After clearing the first column, column operations clear the pivot
        # row without changing the complementary block.
        a = [[(x - (row[0] >> e)*y) % m for x,y in zip(row[1:], pivot[1:])]
             for row in a[1:]]
        count += 1
    return count


def serial(n):
    words = ["".join(u) for u in product("01", repeat=n)]
    cases = 0
    for j in range(-1, n+1):
        w = {u: 2**u.count("1") if j == -1 else comb(u.count("1"), j) for u in words}
        weights = {"#".join([u]*3): z for u,z in w.items()}
        blocks = []
        for cut in range(3*n+3):
            heads = sorted({s[:cut] for s in weights})
            tails = sorted({s[cut:] for s in weights})
            blocks.append([[weights.get(x+y, 0) for y in tails] for x in heads])
        for k in range(1, n+2):
            m = 2**k
            active = {u for u in words if w[u] % m}
            cost = (n+1)*len(active) + sum(
                len({u[:i] for u in active}) + len({u[n-i:] for u in active})
                for i in range(n+1))
            assert sum(width(block, m) for block in blocks) == cost
            if j == -1:
                if k == 1:
                    assert cost == 3*n+3
                if k == n+1:
                    assert cost == (n+5)*2**n-2
            if n == 2 and k == 1:
                assert cost == {-1:9, 0:26, 1:16, 2:9}[j]
            cases += 1
    return cases


def deletions(n):
    """Exhaust nonempty deletion masks. Check residues after normalization."""
    weights = [2**u.bit_count() for u in range(2**n)]
    mass = sum(weights)
    assert mass == 3**n
    best = defaultdict(int)
    cases = 0
    for mask in range(1, 1 << len(weights)):
        kept = [w if mask >> i & 1 else 0 for i,w in enumerate(weights)]
        total = sum(kept)
        assert sum(abs(w*total-h*mass) for w,h in zip(weights, kept)) == 2*total*(mass-total)
        for k in range(1, n+2):
            eligible = all((w-h) % 2**k == 0 for w,h in zip(weights, kept))
            # Test the rational difference using its unreduced numerator and denominator.
            congruent = all((w*total-h*mass) % (2**(k+valuation(total))) == 0
                            for w,h in zip(weights, kept))
            assert eligible == congruent
            if eligible:
                key = (k,mask.bit_count())
                best[key] = max(best[key],total)
            cases += 1
    for (k,r),value in best.items():
        forced = [w for w in weights if w % 2**k]
        other = sorted((w for w in weights if not w % 2**k), reverse=True)
        assert value == sum(forced) + sum(other[:r-len(forced)])
    if n == 4:
        assert F(mass-best[2,6], mass) == F(56,81)
    return cases


def cyclic(k):
    """Independent checks of periods and rational output readouts."""
    m = 2**k
    t = 1
    while pow(3,t,m) != 1:
        t += 1
    assert t == (1 if k == 1 else 2**max(1,k-2))
    probes = 0
    if k >= 3:
        for stride in (1,3,5,7):
            for b in (1,3,5,7):
                z = [b*pow(3,stride*i,m) % m for i in range(t)]
                assert valuation(sum(z)) == k-1
                for h in range(1, k-1):
                    d = 2**h
                    difference = sum(z[j]-z[j+d//2] for j in range(0,t,d))
                    assert valuation(difference) == (k-2 if h == 1 else k-1)
                    probes += 1
    # Opening leaf counts run through all phases with both depth parities.
    q = 1+2**(k+6)
    for n in range(4, 4+max(t,2)):
        val = pow(3, n % t, m)
        centered = (val + m//2) % m - m//2
        for sign in (-1,1):
            for target in ((sign+1)//2, int(n % 2 == 0)):
                y = F((q-1)*target+centered,q)
                assert abs(y-target) < F(1,16)
                assert y.numerator * pow(y.denominator,-1,m) % m == pow(3,n,m)
    return t,probes


def brier():
    """Check every one-bit encoder at n=3 by counting sampled rule identities."""
    cases = 0
    for masses in ((1,1,1),(1,2,5),(0,0,1)):
        risks = []
        for encoder in range(256):
            pairs = defaultdict(lambda:[0,0])
            for mask in range(8):
                bit = encoder >> mask & 1
                for i, mass in enumerate(masses):
                    cue = mask >> i & 1
                    pairs[bit,i][0] += (2-cue)*mass
                    pairs[bit,i][1] += (1+cue)*mass
            # Conditional mean minimizes expected squared loss for each received pair.
            cost = sum((F(a*b,a+b) for a,b in pairs.values() if a+b), F(0))
            risks.append(cost / (8*3*sum(masses)))
            cases += 1
        assert min(risks) == F(2,9) + (1-F(max(masses),sum(masses)))/36
        if masses == (1,1,1):
            majority = sum(1 << x for x in range(8) if x.bit_count() > 1)
            first = sum(1 << x for x in range(8) if x & 1)
            assert risks[majority] == F(35,144) > risks[first] == F(13,54)
    return cases


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    print("Serial Hankel block comparisons,", sum(serial(n) for n in range(1,6)))
    print("Normalized deletion comparisons,", sum(deletions(n) for n in range(1,5)))
    rows = [cyclic(k) for k in range(1,11)]
    print("Periods for k=1 through 10,", [t for t,_ in rows])
    print("Nonconstant frequency probes,",sum(x for _,x in rows))
    print("Checked rational readouts at every phase and both structural signs.")
    print("Squared-loss encoder and query-law comparisons,",brier())
