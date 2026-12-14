"""Paper IX. Test the strict gap and enumerate complete versus compressed table errors."""
from itertools import product
from fractions import Fraction
from math import prod

def check(k,r,q):
    m = 2**k
    if q % m != 1:
        raise ValueError('q must be one modulo 2^k')
    words = list(range(16))
    weight = [2**i.bit_count() for i in words]
    selected = sorted(words, key=lambda i: (-weight[i], i))[:r]
    visible = [i for i in words if weight[i] % m]
    assert len(visible) <= r
    tail = sum(v*v for i,v in enumerate(weight) if i not in selected)
    vectors = []
    for x,y in zip(selected,visible + [None]*(r-len(visible))):
        local = []
        for site in range(3):
            a = [(w if site==0 else 1)*(j==x) for j,w in enumerate(weight)]
            b = [(w if site==0 else 1)*(j==y) for j,w in enumerate(weight)]
            local.append([q*u + ((v-u) % m) for u,v in zip(a,b)])
        vectors.append(local)
    def entry(i,j,l):
        return sum(a[i]*b[j]*c[l] for a,b,c in vectors)
    # Norm of a sum computed from all pairwise scalar products.
    norm = sum(prod(sum(u*v for u,v in zip(a,b)) for a,b in zip(s,t))
               for s,t in product(vectors, repeat=2))
    sq = 625*q**6 + norm - 2*q**3*sum(weight[i]*entry(i,i,i) for i in words)
    # Compare with direct residuals, including off-diagonal entries.
    residual = [entry(i,j,l) - (weight[i]*q**3 if i==j==l else 0)
                for i,j,l in product(words,repeat=3)]
    assert all(e % m == 0 for e in residual)
    assert sq == sum(e*e for e in residual)
    c = Fraction(entry(0,0,0),q**3)
    error = Fraction(sq,q**6)
    assert error-tail >= 2*abs(c) >= Fraction(2,c.denominator)
    return error

if __name__=='__main__':
    for k,r in product((1,2),(5,6)):
        values = [check(k,r,q) for q in (5,17,65,257,4097)]
        assert (values[-1] > 113) == (r==5)
        print(k,r,' '.join(f'{float(n):.8f}' for n in values))
