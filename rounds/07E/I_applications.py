"""Finite controls for the application examples in Paper I. Standard library only."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import comb, gcd


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def mm(A, B):
    return tuple(tuple(dot(row, col) for col in zip(*B)) for row in A)


def block(M):
    d = len(M)
    if not d:
        raise ValueError("nonempty matrix required")
    return tuple(tuple(F(v) for v in row) for row in M)


def permutation_root(m, factors):
    """Apply the cyclic contrast rule to standard columns."""
    d = m + 1
    cols = []
    for j in range(d):
        base = F(1,d)
        u = [int(i == j) - base for i in range(m)]
        w = [factors[(i-1) % m] * u[(i-1) % m] for i in range(m)]
        cols.append([base + x for x in w] + [base - sum(w)])
    return block(tuple(zip(*cols)))


def K(d, t):
    return tuple(tuple((1-t)/d + t*(i == j) for j in range(d)) for i in range(d))


def check_roots():
    t = F(1,7)
    bad = permutation_root(2, [F(1), t])
    good = permutation_root(2, [F(3,7), F(1,3)])
    assert bad[2][0] == F(-2,7) and mm(bad,bad) == mm(good,good) == K(3,t)
    assert all(i*i % 8 != 7 for i in range(8))
    assert mm(K(3,t), K(3,t))[0] == (F(17,49),F(16,49),F(16,49))
    # Choose simple units first, then determine the last contrast multiplier.
    cases = [(2,2,F(3,7)),(3,3,F(1,2)),(4,2,F(3,5)),(5,5,F(2,3)),
             (6,2,F(11,15)),(7,3,F(10,13))]
    for m,p,r in cases:
        d = m + 1
        assert d % p and gcd(p, r.numerator*r.denominator*t.denominator) == 1
        M = permutation_root(m, [r]*(m-1) + [t / r**(m-1)])
        assert all(x > 0 and x.denominator % p for row in M for x in row)
        assert all(sum(v) == 1 for v in (*M, *zip(*M)))
        R = M
        for _ in range(m-1):
            R = mm(R,M)
        assert R == K(d,t)
    p = F(49,625)
    assert 1-p > F(92,100) and (1-p).numerator % 128 == 64
    print("Stochastic roots: exact powers for m=2..7. Linear negative control and coherent contrast passed.")


@lru_cache(None)
def matchings(S):
    if not S:
        return ((),)
    x, *rest = S
    choices = list(matchings(tuple(rest)))
    for y in rest:
        for tails in matchings(tuple(i for i in rest if i != y)):
            choices.append(((x,y),) + tails)
    return tuple(choices)


def equality_checks():
    rows = 0
    for n in range(1,8):
        for b in range(n//2+1):
            lowest = [n+1]*(1<<n)
            # Evaluate every measurement row on every support word compatible with it.
            for M in matchings(tuple(range(n))):
                if len(M) > b:
                    continue
                used = {i for pair in M for i in pair}
                singles = [1<<i for i in range(n) if i not in used]
                pairs = [(1<<i)+(1<<j) for i,j in M]
                for test in product((0,1),repeat=len(singles)):
                    offset = dot(test,singles)
                    for both in product((0,1), repeat=len(pairs)):
                        idx = offset + dot(both,pairs)
                        lowest[idx] = min(lowest[idx],sum(test))
                    rows += 1
            for word, exponent in enumerate(lowest):
                w = word.bit_count()
                assert exponent == w - 2*min(w//2,b)
    print(f"Equality tests: {rows} measurement rows for 1..7 bits and every pair budget.")


def marks():
    for w in range(11):
        # Sum marked histories first, before selecting the requested subsets.
        coeff = [0]*(w+1)
        specific = {}
        for hist in range(1<<w):
            sub = hist
            while True:
                coeff[sub.bit_count()] += 1
                specific[sub] = specific.get(sub,0) + 1
                if not sub:
                    break
                sub = (sub-1) & hist
        assert coeff == [comb(w,j)*2**(w-j) for j in range(w+1)]
        assert len(specific)==2**w and all(x==2**(w-S.bit_count()) for S,x in specific.items())
    for k,expected in [(1,[1,5,11]),(2,[5,5,15])]:
        widths = []
        for r in range(3):
            widths.append(sum(comb(4,w) for w in range(5)
                              if any((comb(w,j)*2**(w-j))%(1<<k) for j in range(min(r,w)+1))))
        assert widths == expected
    assert sum(comb(4,w)*4**w for w in range(2,5)) == 608
    print("Marked histories: 0..10 ones. Four-bit aggregate widths [1,5,11] and [5,5,15] verified.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable Python assertions.")
    equality_checks()
    check_roots()
    marks()
