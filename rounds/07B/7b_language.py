"""Exact finite controls for Paper IX. No external dependencies."""
from fractions import Fraction as F
from itertools import product


def residue(x, p, k):
    x = F(x)
    m = p**k
    return x.numerator * pow(x.denominator, -1, m) % m


def generators(table, p, k):
    # Enumerate the finite column span, including nonunit generators.
    m = p**k
    image = {tuple(sum(a*b for a,b in zip(row, coeff)) % m for row in table)
             for coeff in product(range(m), repeat=len(table[0]))}
    multiple = {tuple((p*a) % m for a in v) for v in image}
    b = 0
    while len(multiple)*p**b < len(image):
        b += 1
    assert len(image) == len(multiple)*p**b
    return b


def unary():
    # h_n = 1 when L divides n. f_n = a**n. The register is a cycle
    # plus an exponentially decaying state exactly when the residue fails to cycle.
    count = 0
    for p, k, a, L in product((2, 3), range(1, 5), (1, 2, 3, 4), range(1, 6)):
        m = p**k
        q = 1 + 2048*m
        beta = F(a, 1+4*m)
        correction = (pow(a, L, m) - 1) % m
        b = generators([[correction]], p, k)
        assert b == int(pow(a, L, m) != 1)
        z = [F(int(i==0))+F((a**i-int(i==0)) % m, q) for i in range(L)]
        for n in range(80):
            z.append(z[n]+F(correction, q)*beta**n)
        # Bound the omitted tail by summing the entire absolute innovation series.
        assert F(m-1, q)+F(correction, q)/(1-beta) < F(1, 512)
        for i, x in enumerate(z):
            assert abs(x-int(i%L==0)) < F(1, 512)
            assert residue(x, p, k) == pow(a, i, m)
        count += 1
    assert [2+int(pow(3,2,2**k)!=1) for k in range(1,6)] == [2,2,2,3,3]
    print(f"IX. {count} periodic pulse constructions passed, including repeated factors modulo p.")


def strict_tolerance():
    # All four divisors of X^2 - 1. For target (1,0) the middle two kernels
    # attain error 1/2 at (1/2, ±1/2), by the triangle inequality.
    divisors = [(lambda a: 1,0,F(1)), (lambda a:a-1,1,F(1,2)),
                (lambda a:a+1,1,F(1,2)), (lambda a:a*a-1,2,F(0))]
    for a, k, expected in [(2,3,[3,2,2,1]),(3,2,[2,1,1,1]),(3,3,[2,2,2,1])]:
        observed = [min(r+generators([[poly(a)]], 2, k)
                        for poly,r,err in divisors if err < eps)
                    for eps in [F(1,2),F(501,1000),F(1),F(1001,1000)]]
        assert observed == expected
    # Simultaneous multiplicities from two disjoint derivation families.
    delta = lambda n: 3*2**n+15*4**n
    H = [[delta(i+j) for j in range(2)] for i in range(2)]
    assert all(x % 2 == 0 for row in H for x in row) and generators(H,2,2) == 2
    print("IX. Strict tolerances and the two-generator difference with zero entrywise parity passed.")


def branching():
    # All ordered binary shapes with up to seven leaves. Each leaf has two
    # derivations. A second branch records leaf count mod L by cyclic convolution.
    shapes = {1:[(1,)]}
    for n in range(2,8):
        shapes[n]=[(left,right) for i in range(1,n)
                   for left in shapes[i] for right in shapes[n-i]]
    L, k, q = 3, 4, 1025
    def visit(t):
        if len(t)==1:
            return [0,1,0], F(2,17)
        x, a = visit(t[0])
        y, b = visit(t[1])
        return [sum(x[i]*y[(h-i)%L] for i in range(L)) for h in range(L)], a*b
    trials = 0
    for n, cases in shapes.items():
        for t in cases:
            y, a = visit(t)
            score = ((q-1)*y[0]+a)/q
            assert 0 <= score <= 1 and abs(score-int(n%L==0)) <= F(1,q)
            assert residue(score,2,k) == pow(2,n,2**k)
            trials += 1
    assert trials == 197
    print(f"IX. {trials} ordered binary trees passed the periodic interpreter and four-bit count test.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization.")
    unary()
    strict_tolerance()
    branching()
