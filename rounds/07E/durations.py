"""Random positive integer durations on the ternary field covariance."""
from fractions import Fraction as F
from math import prod,gcd,lcm,factorial
from itertools import permutations


def det3(columns):
    return sum((-1)**sum(i>j for h,i in enumerate(pi) for j in pi[h+1:])
               *prod(columns[i][j] for j,i in enumerate(pi))
               for pi in permutations(range(3)))


def moment(w,l):
    return sum(mass*F(1,7**(l*i)) for i,mass in enumerate(w,1))


def interpolate(values):
    nodes = [F(1,49**i) for i in range(1,len(values)+1)]
    result = []
    for j,y in enumerate(nodes):
        poly = [F(1)]
        for h,t in enumerate(nodes):
            if h==j:
                continue
            poly = [(a-t*b)/(y-t) for a,b in zip([0]+poly,poly+[0])]
        result.append((sum(a*x for a,x in zip(poly,values)),
                       sum(abs(a) for a in poly)))
    return result


def level(q):
    def v(x):
        return (abs(x)&-abs(x)).bit_length()-1
    assert q
    return v(q.numerator)-v(q.denominator)


def guard(N):
    nodes=[F(1,49**i) for i in range(1,N+1)]
    div=[prod(y-x for x in nodes if x!=y) for y in nodes]
    g=4*(N-1)+level(factorial(N-1))
    assert max(map(level,div))==g
    u=[2**g/z for z in div]
    assert all(x.denominator%2 for x in u) and level(u[0])==0
    assert all(moment(u,2*j)==0 for j in range(N-1))
    assert moment(u,2*(N-1))==2**g
    base=[F(1,2*N+1)]*(N-1)+[F(N+2,2*N+1)]
    for k in (1,2,5,10):
        Q=2**k*(2*N+1)*(1+int(max(map(abs,u))))+1
        w=[b+x*2**(k-1)/Q for b,x in zip(base,u)]
        assert min(w)>0 and sum(w)==1
        assert level(w[0]-base[0])==k-1
        assert level(moment(w,2*N-2)-moment(base,2*N-2))==g+k-1
    return g


def main():
    columns=[(1,F(1,49**i),F(1,343**i)) for i in range(1,5)]
    w=[(-1)**j*det3(columns[:j]+columns[j+1:]) for j in range(4)]
    D=lcm(*(x.denominator for x in w))
    u=[int(x*D) for x in w]
    v=[x//gcd(*u) for x in u]
    total=sum(max(0,x) for x in v)
    A=[F(max(x,0),total) for x in v]
    B=[F(max(-x,0),total) for x in v]
    assert sum(A)==sum(B)==1
    assert all(moment(A,l)==moment(B,l) for l in (2,3))
    assert moment(A,4)!=moment(B,4)
    print("signed",v,"mass",total)
    print("moments",moment(A,2),moment(A,3),"contrast",moment(A,4)-moment(B,4))
    assert level(moment(A,4)-moment(B,4))==6
    assert level(2*moment(v,4))==11
    print("guard digits, N=2..10",[guard(n) for n in range(2,11)])
    for weights in (A,B):
        vals=[moment(weights,2*j) for j in range(4)]
        out=interpolate(vals)
        assert [a for a,_ in out]==weights
        assert vals[2]>vals[1]**2
        print("persistent",vals[2],"independent",vals[1]**2)
    for N in range(2,7):
        amps=[a for _,a in interpolate([F(1)]+[F(0)]*(N-1))]
        print("cutoff",N,"worst amplification",f"{float(max(amps)):.7g}")
    # Recover masses by a rectangle of rational moments, retaining exact zeroes.
    for n in range(1,10):
        weights=[F(i+1,n*(n+1)//2) for i in range(n)]
        assert [w for w,_ in interpolate([moment(weights,2*j) for j in range(n)])]==weights


if __name__ == '__main__':
    main()
