"""Direct contraction at vertices. Fix the external neighbors and the color-zero matching."""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
from math import factorial

TRITS = range(3)
ROW = {}
for a,b,c in product(TRITS, repeat=3):
    # Independent upper triangular entries q01=a, q02=b, q12=c.
    q = ((0,a,b,-a-b),(-a,0,c,a-c),(-b,-c,0,b+c),(a+b,c-a,-b-c,0))
    r0,r1,r2,r3 = (tuple(u % 3 for j,u in enumerate(row) if i!=j) for i,row in enumerate(q))
    ROW[r1,r2,r3] = r0
assert len(ROW)==27 and len(set(ROW.values()))==9
s = lambda k: sum(t!=0 for t in k)
MODE = [(0,0,0),(0,1,2),(1,1,1)]
Q = [(r,m,s(m)+sum(map(s,r))) for r,m in ROW.items()]


def count(n):
    # Each conjugate vertex i receives row j from holomorphic vertex p_j[i],
    # including color zero from i itself except for 0, where the output mark lies.
    ans, melon, types = [Counter() for _ in range(3)], [Counter() for _ in range(3)],0
    for p in product(permutations(range(n)), repeat=3):
        wave = {0}
        for _ in range(n-1):
            wave |= {f[i] for i in wave for f in p}
        if len(wave)!=n:
            continue
        types += 1
        local=[Counter() for _ in range(3)]
        for vs in product(Q,repeat=n):
            k=vs[0][1]
            if k not in MODE:
                continue
            # All nonzero vertices have specified conjugate row zero.
            for i in range(1,n):
                key=vs[p[0][i]][0][0],vs[p[1][i]][0][1],vs[p[2][i]][0][2]
                if ROW.get(key)!=vs[i][1]:
                    break
            else:
                key=vs[p[0][0]][0][0],vs[p[1][0]][0][1],vs[p[2][0]][0][2]
                out=ROW.get(key)
                if out is None:
                    continue
                assert out==k
                degree=sum(v[2] for v in vs)+s(out)
                assert (degree-s(k))%2==0
                local[MODE.index(k)][degree]+=1
        totals=[sum(x.values()) for x in local]
        assert len(set(totals))==1 and totals[0] in [3,9,27]
        for i,z in enumerate(local):
            ans[i]+=z
            if n==2 and sum(f[0] for f in p)%2:
                melon[i]+=z
    for z in ans:
        for key in z:
            z[key],rem=divmod(z[key],factorial(n-1))
            assert not rem
    return types//factorial(n-1),ans,melon


def nu(x):
    if not x:
        return 100
    a,b=abs(x.numerator),x.denominator
    return (a&-a).bit_length()-(b&-b).bit_length()


def spectra(polys):
    return [sum(F(c,7**p) for p,c in d.items()) for d in polys]


def normalized(polys):
    vals=spectra(polys)
    return [v/vals[0] for v in vals]


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    coeffs=[]
    raw=[]
    for n in (1,2,3):
        types,ans,melon=count(n)
        assert (types,sum(ans[0].values()))==[(1,3),(7,45),(97,1035)][n-1]
        raw.append(spectra(ans))
        coeffs.append(normalized(ans))
        assert types >= factorial(n)**2 and raw[-1][0] >= types
        print(f'n={n} types={types} assignment sum={sum(ans[0].values())}')
        if n==2:
            assert [sum(d.values()) for d in melon]==[36]*3
            assert nu(spectra(melon)[0]) == 2
            assert melon == [{0:4,6:10,12:10,14:6,16:6},
                             {8:1,14:5,16:7,18:9,20:6,22:8},
                             {19:6,21:6,23:24}]
            print('Melonic zero-mode valuation 2 and three spectra confirmed.')
            coeffs.append(normalized(melon))
    bare=[F(1,7**s(k)) for k in MODE]
    delta=lambda x: [nu(a-b) for a,b in zip(x,bare)]
    for desc,arr,expected in zip(['B1','B2','normalized melonic order 2','B3'],
                                 coeffs,[[5,4],[9,7],[4,3],[5,4]]):
        assert delta(arr)[1:] == expected
        print(desc,delta(arr)[1:])
    assert delta([x*y*y for x,y in zip(coeffs[0],bare)])[1:] == [6,5]
    for m,odd in product(range(1,10), (1,-1,F(3,5),F(-9,7))):
        t=2**m*odd
        acc=bare.copy()
        for i,vector in enumerate(raw,1):
            acc=[x+t**i*y for x,y in zip(acc,vector)]
            assert nu(acc[0])==0
            diff=delta([a/acc[0] for a in acc])
            assert min(diff)==diff[2]==m+4
    assert nu(1+raw[0][0])>0
    print("C^2 B_1 passes five bits. All 108 finite truncation tests give m+4.")
    print("The order-one denominator at odd coupling t=1 is a nonunit.")


if __name__=='__main__':
    main()
