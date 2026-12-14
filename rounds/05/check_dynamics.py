"""Independent integer, modular and stochastic checks for the dynamics audit."""
import ast
from fractions import Fraction as Q
from itertools import product
from math import prod
from pathlib import Path
import re


def serialized_tables():
    # Only the raw integer arrays are read. No project procedures are invoked.
    source = Path(__file__).resolve().parents[2] / "lean/ATF/Witness.lean"
    pairs = re.findall(r"def ([tel][579]) : Table := ⟨(\d+),\s*(\[.*?\])⟩", source.read_text(), re.S)
    records = {name: (int(q), ast.literal_eval(nums)) for name, q, nums in pairs}
    assert len(records) == len(pairs) == 9
    for d in (5, 7, 9):
        for key, h, w in [('e', d, 3), ('l', 3, d), ('t', d, d)]:
            q, rows = records[key + str(d)]
            assert q > 0 and q % 2 and len(rows) == h and all(len(r) == w for r in rows)
            assert all(type(x) is int and x >= int(key == 't') for r in rows for x in r)
            assert all(sum(r[j] for r in rows) == q for j in range(w))
        qt, t = records['t' + str(d)]
        qe, e = records['e' + str(d)]
        ql, l = records['l' + str(d)]
        valid, returned = [True] * 4, True
        for x in range(3):
            v, den = [row[x] for row in e], qe
            for step in range(25):
                if step % 8 == 0:
                    j = step // 8
                    # Closed form K^j = P + (I-P)/7^j. Propagate T one step at a time.
                    target = [7**j - 1 + 3*(i == x) for i in range(3)]
                    valid[j] &= all(3*7**j*sum(l[i][k]*v[k] for k in range(d))
                                    == den*ql*target[i] for i in range(3))
                    if j == 1:
                        returned &= all(21*qe*v[i] == den*sum(e[i][k]*target[k]
                                        for k in range(3)) for i in range(d))
                v = [sum(row[k]*v[k] for k in range(d)) for row in t]
                den *= qt
        assert valid == [True, True, d >= 7, d == 9] and returned == (d == 9)
    print('D1/D3: integer trajectories at 0, 8, 16 and 24 verified for all three witnesses.')


def primitive_test():
    # Any primitive vector can be made e1 by a basis change over Z/4.
    # Smaller dimensions embed by appending zero rows and columns.
    tested = 0
    for a,b,c,d,e,f,g,h,i in product(range(4), repeat=9):
        u,v,w = a,d,g
        for _ in range(3):
            u,v,w = (a*u+b*v+c*w)%4, (d*u+e*v+f*w)%4, (g*u+h*v+i*w)%4
        assert (u,v,w) != (3,0,0)
        tested += 1
    assert tested == 4**9
    # Signed cyclic shift in dimension four attains the module boundary.
    for x in product(range(4), repeat=4):
        a,b,c,d = x
        for _ in range(4):
            a,b,c,d = (-d)%4,a,b,c
        assert (a,b,c,d) == tuple((-i)%4 for i in x)
    print('D2: 262144 matrices exclude primitive fourth-power negation in dimension three.')


def residue(f, n):
    # Monic modulus with lower coefficients f, in ascending order.
    d = len(f)
    def mul(a,b):
        c = [0]*(2*d-1)
        for i,r in enumerate(a):
            for j,s in enumerate(b):
                c[i+j] += r*s
        for k in range(2*d-2,d-1,-1):
            for j,coef in enumerate(f):
                c[k-d+j] -= c[k]*coef
        return tuple(x%4 for x in c[:d])
    x = (0,1)+(0,)*(d-2) if d > 1 else ((-f[0])%4,)
    res = (1,)+(0,)*(d-1)
    while n:
        if n%2:
            res = mul(res,x)
        x = mul(x,x)
        n //= 2
    return res


def universal_exponent():
    n = 156240
    examples = {2: (1,1,0,0,3), 3: (1,0,0,0,0,1), 5: (1,0,0,1),
                7: (1,0,1), 31: (1,0,0,1,0)}
    assert n == 2**4*3**2*5*7*31
    tested = 0
    for d in range(1,7):
        for f in product(range(4),repeat=d):
            assert residue(f,2*n) == residue(f,n)
            tested += 1
    assert tested == 5460
    for p,f in examples.items():
        one = (1,)+(0,)*(len(f)-1)
        assert f[0]%2 and residue(f,n) == one and residue(f,n//p) != one
    print('D4: 5460 monic moduli and 5 companion witnesses give least universal exponent 156240.')


def base():
    return [Q(1,3), Q(3,7)], [Q(1,3), Q(1,3)]


def check_data(p,w):
    n = len(w)
    assert len(p) == n and min(p+w) > 0 and prod(p) == Q(1,7) and sum(w) == Q(2,3)
    assert all(v.denominator%2 for v in p+w) and all(v.numerator%2 for v in p)
    margins = [w[(i+1)%n]-w[i]*p[i] for i in range(n)]
    delta = sum(margins)
    assert min(margins)>0 and max(p)<1-delta and n*delta<2 and n*max(w)<7
    return delta


def split(data,r,c,u):
    p,w = data
    weights = [u**j for j in range(r)]
    theta = [t/sum(weights) for t in weights]
    fine = [v for t in p for v in [c]*(r-1)+[t/c**(r-1)]]
    return fine, [v*t for v in w for t in theta]


def extend(data,r):
    p,w = data
    a, top = max(p), 1-check_data(p,w)
    for m in range(2,100):
        q = 3**m
        lo,hi = 0,(q-1)//2
        while lo < hi:
            mid = (lo+hi)//2
            if Q(2*mid+1,q)**r > a:
                hi = mid
            else:
                lo = mid+1
        c = Q(2*lo+1,q)
        if a < c**r < top:
            break
    else:
        raise AssertionError("No interior point")
    for k in range(1,200):
        u = c+Q(1,3**k)
        pp,ww = split(data,r,c,u)
        delta = sum(x*(1-y) for x,y in zip(ww,pp))
        if max(pp)<1-delta and all(ww[(i+1)%len(ww)]>pp[i]*x for i,x in enumerate(ww)):
            check_data(pp,ww)
            return pp,ww
    raise AssertionError("No strict perturbation")


def step(data,x):
    # Actual real probability basis, represented by exact rationals.
    p,w = data
    y = [Q(0)]*len(x)
    for i,t in enumerate(p):
        y[1+(i+1)%len(p)] = w[(i+1)%len(p)] + (x[i+1]-w[i])*t
    y[0] = 1-sum(y)
    assert min(y)>0
    return y


def column(d,j):
    return [Q(i == j) for i in range(d+1)]


def l1(x,y):
    return sum(abs(a-b) for a,b in zip(x,y))


def link(old,new):
    p,w = old
    pp,ww = new
    b,n = len(w),len(ww)
    r = n//b
    assert r*b == n
    def enc(x):
        return [x[0]]+[x[i//r+1]*ww[i]/w[i//r] for i in range(n)]
    def dec(y):
        return [y[0]]+[sum(y[i+1:i+r+1]) for i in range(0,n,r)]
    delta = check_data(pp,ww)
    images = []
    for j in range(b+1):
        z = column(b,j)
        x = enc(z)
        assert dec(x) == z
        y = x
        for k in range(r):
            y = step(new,y)
            if k == 0:
                if j:
                    assert l1(x,y)*w[j-1] <= 2*(delta+Q(7,n))
                else:
                    assert l1(x,y) == 2*delta
        assert y == enc(step(old,z))
        if j:
            assert l1(x,y) >= 2*(1-w[j-1])
        images.append(dec(y))
    for j in range(n+1):
        x = column(n,j)
        for _ in range(r):
            x = step(new,x)
        assert dec(x) == images[0 if j == 0 else 1+(j-1)//r]


def audit_links():
    chain = [base()]
    for r in (3,2,5):
        chain.append(extend(chain[-1],r))
    for i in range(1,len(chain)):
        link(chain[i-1],chain[i])
    link(chain[0],chain[-1])
    x,c,u = Q(379,1001),Q(909,1001),Q(1000,1001)
    start = ([x,1/(7*x)], base()[1])
    check_data(*start)
    end = split(start,10,c,u)
    link(start,end)
    for m in (2,5):
        middle = split(start,m,c**(10//m),u**(10//m))
        assert split(middle,10//m,c,u) == end
        link(start,middle)
        link(middle,end)
    print('D5/D5a/D6: diamond 2–(4,10)–20 and fixed chain 2–6–12–60 passed exact column tests.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Use Python with assertions enabled.')
    serialized_tables()
    primitive_test()
    universal_exponent()
    audit_links()
