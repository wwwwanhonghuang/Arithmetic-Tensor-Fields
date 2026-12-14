"""Small exact checks for the research note. Requires Python 3.9+ only.

All amplitudes are classical rational weights. These checks do not verify
the external arithmetic tensor geometry theorem or priority of the example.
"""
from fractions import Fraction as F
from itertools import product, combinations
from random import Random
from math import prod

G = range(3)
TRIPLES = tuple(product(G, repeat=3))
W = (F(3, 7), F(2, 7), F(2, 7))

def parity(x):
    assert x.denominator % 2
    return x.numerator % 2

def val2(n):
    assert n
    n = abs(n)
    return (n & -n).bit_length() - 1

def star(L):
    K = [[W[(a-b) % 3] for b in G] for a in G]
    A = [[F(i == j) for j in G] for i in G]
    for _ in range(L):
        A = [[sum(A[i][z]*K[z][j] for z in G) for j in G] for i in G]
    x = F(1,7**L)
    for i,j in product(G,repeat=2):
        assert A[i][j] == F(1,3)+x*(int(i==j)-F(1,3))
    return {t: sum(prod(A[s][a] for a in t) for s in G)/3 for t in TRIPLES}

def binary_rank(M):
    # Gaussian elimination over F_2 via binary row vectors.
    pivots = {}
    for row in M:
        x = sum(u << k for k,u in enumerate(row))
        while x:
            i = x.bit_length()-1
            if i not in pivots:
                pivots[i] = x
                break
            x ^= pivots[i]
    return len(pivots)

def apply(M,x):
    return tuple(sum(i*j for i,j in zip(r,x))%3 for r in M)

def boundary_check(D,B):
    # A one-vertex 2-complex. Rows give face and marked-loop winding numbers.
    total = {t:F(0) for t in product(G,repeat=len(B))}
    code = set()
    for a in product(G, repeat=len(B[0])):
        d,t = apply(D,a),apply(B,a)
        w = prod(W[k] for k in d)
        total[t] += w
        if not any(d):
            code.add(t)
    Z = sum(total.values())
    assert parity(Z)==1
    for t,z in total.items():
        assert parity(z/Z)==int(t in code)
    # Check every unordered proper cut, projecting onto the code on each side.
    count = 0
    I = tuple(range(len(B)))
    for k in range(1,len(B)):
        for L in combinations(I,k):
            if 0 not in L:
                continue
            R = tuple(i for i in I if i not in L)
            projs = lambda S: sorted({tuple(t[i] for i in S) for t in code})
            xs,ys = projs(L),projs(R)
            support = {(tuple(t[i] for i in L),tuple(t[i] for i in R)) for t in code}
            rank = binary_rank([[int((x,y) in support) for y in ys] for x in xs])
            assert rank * len(code)==len(xs)*len(ys)
            count += 1
    return count

def main():
    if not __debug__:
        raise SystemExit('Please run Python without the -O flag to enable checks.')
    rng = Random(20261214)
    cuts=0
    for _ in range(120):
        n = rng.randint(1,5)
        mat = lambda r:[tuple(rng.randrange(3) for _ in range(n)) for _ in range(r)]
        cuts += boundary_check(mat(rng.randint(1,5)),mat(rng.randint(2,4)))
    print('One-vertex complexes passed: 120. Nontrivial cuts checked:',cuts)
    print(' L     real excess P(a=b)-1/3    relative Frobenius error    v2(off diagonal K^L)')
    for L in (1,2,3,4,8,16,32):
        T = star(L)
        assert sum(T.values())==1
        x = F(1,7**L)
        for (a,b,c), y in T.items():
            assert parity(y)==int(a==b==c)
            assert sum(T[(a,(b+u)%3,(c+v)%3)] for u,v in product(G,repeat=2))/9==F(1,27)
        corr = sum(y for (a,b,c),y in T.items() if a==b)-F(1,3)
        assert corr==F(2,3)*x**2
        sq=sum(y*y for y in T.values())
        assert 27*sq == 1+6*x**4+2*x**6
        rel2=sum((y-F(1,27))**2 for y in T.values())/sq
        v=val2(7**L-1)
        if L%2==0:
            assert v == val2(L)+3
        print(f'{L:2d}       {float(corr):.9e}          {float(rel2)**.5:.9e}             {v}')
    print('All exact checks passed. Only the displayed decimals use floating point.')

if __name__=='__main__':
    main()
