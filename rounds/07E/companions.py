"""Exact worked examples for the six focused studies. Run with Python 3.10+."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod
from pathlib import Path
from importlib.util import spec_from_file_location, module_from_spec
import sys

sys.dont_write_bytecode = True
ROUNDS = Path(__file__).resolve().parent.parent


def source(name, rel):
    spec = spec_from_file_location(name, ROUNDS / rel)
    m = module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def digit(x, modulus):
    return x.numerator * pow(x.denominator, -1, modulus) % modulus


def valuation(x):
    x = abs(x)
    assert x > 0
    def v(n):
        return (n & -n).bit_length()-1
    return v(x.numerator)-v(x.denominator)


def trits():
    pairs = list(product(range(3), repeat=2))
    values = [(a*b)%3 for a,b in pairs]
    assert Counter(values) == {0:5,1:2,2:2}
    assert Counter(values[:1]+values[3:]) == {0:3,1:2,2:2}
    # Outputs and latent words are represented directly, without a tensor-power routine.
    def law(q, weights):
        denom = 9*(3*q)**6
        return [F(sum(w*prod(q-1+3*(i == j) for i,j in zip(row, word*3))
                      for w,word in zip(weights,pairs)),denom)
                for row in product(range(3),repeat=6)]
    t = law(49,[1]*9)
    u = F(1,729)
    def tv(law):
        return sum(abs(a-b) for a,b in zip(t,law))/2
    base = tv([u]*729)
    signs = [x>u for x in t]
    assert all(x!=u for x in t)
    for m,missing in ((2,2),(4,1)):
        w = [0]*missing+[1+missing]+[1]*(8-missing)
        d0 = 27**2*7**12
        q = 1+m*(4*d0//m+1)
        a = law(q,w)
        assert len(a) == 729 and sum(a)==1 and min(a)>0
        assert sum(digit(x-y,m)!=0 for x,y in zip(t,a))==2
        assert signs == [x>y for x,y in zip(t,a)]
        assert tv(a)<base
        print("II",m,9-missing,q,sum(signs),base,"gain",base-tv(a))
    # Orthogonal before clearing, identical sign columns over the binary field.
    rows = [[(-1)**((i&j).bit_count()) for j in range(4)] for i in range(4)]
    assert all(sum(x*y for x,y in zip(rows[i],rows[j]))==4*(i==j)
               for i,j in product(range(4),repeat=2))
    assert {tuple(v%2 for v in row) for row in rows} == {(1,)*4}


def powers():
    a = source('dynamics','05/check_dynamics.py')
    for p,f in [(2,(1,1,0,0,3)),(3,(1,0,0,0,0,1)),(5,(1,0,0,1)),
                (7,(1,0,1)),(31,(1,0,0,1,0))]:
        e = 156240
        assert a.residue(f,e) == (1,)+(0,)*(len(f)-1)
        print("III",p,f,a.residue(f,e//p))
    m = source('timed','07/r7_time.py')
    m.validate(53,44,ROUNDS/'07/Review7/Twelve.lean',ROUNDS.parent/'lean/ATF/Witness.lean')
    T,E,L = m.example(53,44)
    x=E
    for j in range(1,37):
        x=m.mul(T,x)
        if j%12==0:
            v=m.mul(L,x)[0][0]-F(7**(j//12)+2,3*7**(j//12))
            assert (v!=0) == (j==36)
            print("III",j,"entry error",float(v),"valuation",valuation(v) if v else "infinite")
    model=a.base()
    for ratio in (1,3,2,5):
        if ratio>1:
            old=model
            model=a.extend(old,ratio)
            a.link(old,model)
        p,w=model
        v=min(w[(i+1)%len(p)]-t*x for i,(t,x) in enumerate(zip(p,w)))
        r=1-a.check_data(p,w)-max(p)
        assert min(v,r)>0
        print("IV",len(p),max(p),w[1]/w[0],f"{float(v):.8g}",f"{float(r):.8g}",min(v,r))
    for h in range(10):
        assert h == (h//5)*5+h%5 == (h//2)*2+h%2
        u=F(1000,1001)
        for t in (2,5):
            s=10//t
            def prob(x,i,d):
                return x**i / sum(x**j for j in range(d))
            assert prob(u,h,10) == prob(u**s,h//s,t)*prob(u,h%s,s)
    for k,expected in enumerate((25,25,25,49),1):
        m=2**k
        assert min(q for q in range(1,50) if (q-49)%(3*m)==0 and 2*q>=49)==expected


def sectors():
    z=F(1,7)
    z1=3*z**13/(1+2*z**6)
    z2=(6*z**19+6*z**21+33*z**23)/(7+10*z**6+16*z**12+6*z**14+6*z**16)
    for order,weight,bits in [('000',z**9,4),('001',z**6*z1,5),('2',z2,7)]:
        err=(z**3-weight)/27
        assert valuation(err)==bits
        print("VI",order,err,digit(err,2**(bits+1)))
    for d in (3,5,9,81):
        print("VI bare",d,valuation(7**(d-1)-1))
    assert valuation(F(19,81)-F(2241867,8967697))==3


def lengths():
    m=source('marginals','07A/check_marginals.py')
    full = {a:m.law(a) for a in m.TRIPLES}
    distance = {a:tuple(a[i]+a[j] for i,j in m.PAIRS) for a in full}
    for bits in (1,2,3,4,5,6,7,8):
        groups={}
        for a,p in full.items():
            groups.setdefault(m.record(p,2**bits),[]).append(a)
        if bits==6:
            print("VII",sorted(g for g in groups.values() if len(g)>1))
        if bits>=7:
            assert len(groups)==215
    for a in ((1,1,9),(1,9,1)):
        assert sorted(distance[a])==[2,10,10]
    A,B=full[1,1,9],full[1,9,1]
    chi=sum((A[x]-B[x])**2/B[x] for x in A)
    gap=F(1,49)-F(1,7**10)
    assert chi <= F(1372,321)*gap**2
    # Cauchy-Schwarz gives success <= 1/2+sqrt((1+chi)^m-1)/4.
    n=0
    power=F(1)
    while power<F(89,25):
        n+=1
        power*=1+chi
    print("VII exact swap chi",chi,"necessary samples",n)
    # Exact likelihood-ratio test of two swapped preparations.
    plus=sum(A[x] for x in A if A[x]>B[x])
    minus=sum(A[x] for x in A if A[x]<B[x])
    assert {A[x]/B[x] for x in A}=={plus/minus, minus/plus, F(1)}
    assert sum(B[x] for x in A if A[x]>B[x])==minus
    assert sum(B[x] for x in A if A[x]<B[x])==plus
    D=7**11
    a,b=int(plus*D),int(minus*D)
    c=D-a-b
    assert F(a,D)==plus and F(b,D)==minus
    j,last,cur,total,den=0,0,1,1,1
    # total is twice the Bayes success times D^j.
    while 5*total < 9*den:
        previous=(total,2*den)
        total=D*total+(a-b)*cur
        den*=D
        nxt,rem=divmod((2*j+1)*c*cur-j*(c*c-4*a*b)*last,j+1)
        assert rem==0 and nxt>0
        last,cur=cur,nxt
        j+=1
    print("VII likelihood crossing",j, previous[0]/previous[1],float(F(total,2*den)))
    # Certified upper bound on pairwise Hellinger affinity in every ambiguous class.
    from math import isqrt
    from itertools import combinations
    def affinity(P,Q):
        bound=10**12
        def upper(v):
            return F(1+isqrt((bound*bound*v.numerator)//v.denominator),bound)
        return sum(upper(P[x]*Q[x]) for x in P)
    P,Q=full[1,1,9],full[5,5,5]
    assert all((a-b)%8==0 for a,b in zip(distance[1,1,9],distance[5,5,5]))
    assert m.record(P,64)!=m.record(Q,64)
    lo=affinity(P,Q)-F(27,10**12)
    assert lo**(2*4954)>F(9,25)
    print("VII pair-only affinity lower",lo,"necessary samples",4955)
    for kind in ["full","pairs"]:
        cl={}
        for arms,P in full.items():
            key=m.record(P,64) if kind=="full" else tuple(t%8 for t in distance[arms])
            cl.setdefault(key,[]).append(P)
        rho=max(affinity(P,Q) for group in cl.values() for P,Q in combinations(group,2))
        neighbors=max(map(len,cl.values()))-1
        print("VII",kind,neighbors,rho,float(1-rho))
        for samples in range(1000,38000,100):
            x=samples*(1-rho)
            # Positive terms through degree 20 certify exp(x)>10*neighbors.
            exp,term=F(1),F(1)
            for i in range(1,21):
                term=term*x/i
                exp+=term
            if exp>10*neighbors:
                break
        assert exp>10*neighbors
        print("VII sufficient",samples)
    before = m.law((2,4,4))
    other = {x:F(sum(prod(49**d-1+3*(v==u) for d,v in zip((1,2,2),x))
                     for u in range(3)),81*49**5) for x in before}
    assert before == other


def relations():
    # C={(a,b,2a+b,2b)}. Queries are tuples of rows over F3.
    C={(a,b,(2*a+b)%3,2*b%3) for a,b in product(range(3),repeat=2)}
    unit=[tuple(int(i==j) for i in range(4)) for j in range(4)]
    def query(*rows):
        images={tuple(sum(i*j for i,j in zip(x,r))%3 for r in rows) for x in C}
        return {1:0,3:1,9:2}[len(images)]
    def minus(i,t,j):
        return tuple((v-t*w)%3 for v,w in zip(unit[i],unit[j]))
    initial=[query(*unit[:3])]+[query(*(unit[j] for j in range(3) if i!=j)) for i in range(3)]
    assert initial == [2,2,2,2]
    coefs=[[query(unit[1-i],minus(2,t,i)) for t in range(3)] for i in range(2)]
    assert coefs==[[2,2,1],[2,1,2]]
    remaining=[[query(unit[i],unit[3]) for i in range(2)],
               [query(minus(3,t,1)) for t in range(3)]]
    assert remaining==[[2,1],[1,1,0]]
    assert len({(a,b) for a,b,_,_ in C})==9
    print("VIII",initial,coefs,remaining)
    for q in (2,3,4,5,7,8,9):
        for m in range(1,8):
            assert ((q**m-1)//(q-1))*(q-1)==q**m-1


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    for test in (trits,powers,sectors,lengths,relations):
        test()
