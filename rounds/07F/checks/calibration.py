"""Test Paper II's cap and grid using sorted rational sets and exact binomial tails."""
from math import comb
from fractions import Fraction as F
from itertools import pairwise

def grid(d, known):
    denominators = [d] if known else range(1, d+1, 2)
    return sorted({F(a,b) for b in denominators for a in range(b+1)})

def residue(x, k):
    return x.numerator * pow(x.denominator, -1, 2**k) % (2**k)

def check_gap(d, known):
    h = 1 if known else d-2
    g = grid(d,known)
    gap = F(1,d*h)
    assert min(y-x for x,y in pairwise(g)) == gap
    p = F(d//2,d)
    q = F(d//2+1,d) if known else F(d//2-1, d-2)
    assert p in g and q in g and abs(q-p)==gap
    for k in (1,2,3,7,16,72):
        assert residue(p,k) != residue(q,k)
    assert F(1,3)*p*(1-p)/gap**2 == F((d*d-1)*h*h,12)

def nearest_success(g,n):
    # Find the binomial acceptance interval of each grid point.
    # On a tie select the smaller grid value.
    worst = F(1)
    lo = 0
    for j,p in enumerate(g):
        hi = int(n*(p+g[j+1])/2) if j+1 < len(g) else n
        a,b = p.as_integer_ratio()
        if a==b or not a:
            s=int(lo <= (n if a else 0) <= hi)
        else:
            term=comb(n,lo)*a**lo*(b-a)**(n-lo)
            s=term
            for i in range(lo,hi):
                term,extra=divmod(term*(n-i)*a, (i+1)*(b-a))
                assert extra==0
                s+=term
        worst = min(worst, F(s,b**n))
        lo = hi+1
    assert lo==n+1
    return worst

def bayes(d,known,n):
    # Best equal-prior decision even with randomized rules.
    a,b=d//2,d
    c,e=(a+1,b) if known else (a-1,b-2)
    value = sum(comb(n,i)*max(a**i*(b-a)**(n-i)*e**n,
                              c**i*(e-c)**(n-i)*b**n) for i in range(n+1))
    return F(value,2*(b*e)**n)

if __name__=='__main__':
    for d in range(3,130,2):
        for known in (False, True):
            check_gap(d,known)
    print("Odd caps and grids through 129, six residue precisions. All exact gaps attained.")
    for d in (3,5,7,9):
        for known in ((True,) if d==3 else (False,True)):
            h=1 if known else d-2
            n=((d*d-1)*h*h-1)//12
            assert bayes(d,known,n) < F(2,3)
            m=3*(d*h)**2
            assert nearest_success(grid(d,known),m) >= F(2,3)
            print("D",d,"H",h,"insufficient",n,"sufficient",m)
    assert 3*9**2 < F((9**2-1)*7**2,12)
    print("With D=9 even first-bit recovery under the cap needs more samples than exact grid recovery.")
