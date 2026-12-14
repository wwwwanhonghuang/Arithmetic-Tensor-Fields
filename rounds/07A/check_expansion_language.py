"""Exact finite controls for the proposed Paper IX extension. Standard library only."""
from fractions import Fraction as F
from itertools import product


def dimension(rows, k):
    """Compute log2 |M / 2M| by spanning columns over the residue ring."""
    modulus = 2**k
    module = {tuple(sum(a*b for a,b in zip(row, coeffs)) % modulus for row in rows)
              for coeffs in product(range(modulus), repeat=len(rows[0]))}
    twice = {tuple(2*x % modulus for x in col) for col in module}
    d = len(module).bit_length()-len(twice).bit_length()
    assert len(module) == len(twice) * (1 << d)
    return d


def frobenius(a, b):
    return sum((x-y)**2 for r,s in zip(a,b) for x,y in zip(r,s))


def congruent(a, b, k):
    return all((x-y).denominator%2 == 1 and (x-y).numerator%(2**k) == 0
               for r,s in zip(a,b) for x,y in zip(r,s))


def check():
    seq = (4,2,1,0,0)
    def block(n):
        return [[seq[i+j] for j in range(n)] for i in range(n)]
    for k in range(1,5):
        assert (dimension(block(2), k), dimension(block(3), k)) == (1,3)
        assert dimension([[2]],k) == (k>1)
    print("IX. Chain windows need 1 and 3 generators. The scalar 2 requires 0 at k=1 and 1 thereafter.")
    a = [[3,1],[1,3]]
    b = [[11,2],[2,14]]
    j = lambda x: [[x,x],[x,x]]
    assert [dimension(a, k) for k in range(1,5)] == [1,1,1,2]
    assert frobenius(a,j(2)) == 4 and not congruent(a,j(2),1)
    for q in (3,5,9,17,65,257):
        z = j(2+F(1,q))
        assert congruent(a,z,1)
        assert frobenius(a,z) == 4+F(4,q*q)
    c = [[3,6],[6,12]]
    assert dimension(b,1) == 1 and congruent(b,c,1)
    assert frobenius(b,c) == 100 and c[0][0]*c[1][1] == c[0][1]*c[1][0]
    print("IX. Rank-one approximations have strict gaps 4/q² in six trials and attain the second example's tail 100.")


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Use Python with assertions enabled.")
    check()
