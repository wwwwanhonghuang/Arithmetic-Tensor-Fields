"""Parallel classes of lines. Exact local elimination and spectral error tests."""
from fractions import Fraction as F
from itertools import product
from collections import Counter
from math import comb


def incidence(p):
    points = list(product(range(p), repeat=2))
    def direction(x,y,d):
        return x if d == p else (y-d*x)%p
    H = [[int(direction(x,y,d)==b) for x,y in points]
         for d in range(p+1) for b in range(p)]
    columns = list(zip(*H))
    assert all(sum(a*b for a,b in zip(u,v)) == 1+p*(i==j)
               for i,u in enumerate(columns) for j,v in enumerate(columns))
    return H


def smith(A,p,k):
    # Row and column operations over the actual residue ring.
    m = p**k
    X = [[x%m for x in row] for row in A]
    pivots = []
    while X and X[0]:
        row = None
        g = 1
        while row is None and g < m:
            for i,u in enumerate(X):
                for j,x in enumerate(u):
                    if x%(g*p):
                        row, col = i, j
                        break
                if row is not None:
                    break
            if row is None:
                g *= p
        if row is None:
            break
        v = X.pop(row)
        inverse = pow(v[col]//g,-1,m)
        v = [x*inverse%m for x in v]
        assert v.pop(col)==g
        for i,u in enumerate(X):
            a = u.pop(col)
            assert a%g==0
            X[i] = [(x-a//g*y)%m for x,y in zip(u,v)]
        pivots.append(g)
    return Counter(pivots)


def tensor(A):
    return [[a*b for a in u for b in v] for u in A for v in A]


def widths(p,n,k):
    d = p*(p+1)//2
    return sum(comb(n,j)*d**(n-j)*(p*p-d)**j
               for j in range(min(n+1,k)))


def strict_real(p,n,tau):
    # tau is a bound on relative squared Frobenius error.
    energy = (p*p*(p+1))**n
    left, r = energy, 0
    for j in range(n+1):
        lam = p**n*(p+1)**(n-j)
        count = comb(n,j)*(p*p-1)**j
        if left-count*lam < tau*energy:
            return r + max(0, (left-tau*energy)//lam+1)
        left -= count*lam
        r += count
    raise ValueError("Use positive tolerance")


def main():
    for p in (2,3,5,7):
        H = incidence(p)
        for n,A in [(1,H)]+([(2,tensor(H))] if p<=3 else []):
            for k in range(1,n+3):
                v=smith(A,p,k)
                assert sum(v.values()) == widths(p,n,k)
                d=p*(p+1)//2
                assert v==Counter({p**j:comb(n,j)*d**(n-j)*(p*p-d)**j
                                   for j in range(min(k,n+1))})
            print("p,n",p,n,"elementary factors",sorted(v.items()))
    for n in (1,2,3,4,8,16):
        r=strict_real(3,n,F(1,4))
        print("ternary",n,"real",r,"arithmetic",
              [widths(3,n,k) for k in (1,2,3)])
    assert strict_real(3,2,F(1,4))==46
    # If the best rank-one approximation is the constant table, 1/p is not p-integral.
    for t in (1,2,5,10):
        a=3**t+1
        x=F((a-1)//3,a)
        assert x.denominator%3 and abs(x-F(1,3))==F(1,3*a)
        assert (3*x-1)**2==F(1,a*a)


if __name__ == "__main__":
    main()
