"""Independent rational construction and test against the original three-label walk."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from ast import literal_eval
import re

pi = [0, 2, 1, 6, 7, 8, 4, 5, 3]
q = [[37,10,16], [14,14,35], [12,39,12]]
v = [-1,1,0,-1,1,0,0,0,0]
w = [-1,-1,2,0,0,0,3,0,-3]
a = F(11,21)
b = 1/(49*a**5)
D = 30438639
U = range(9)

def entry(y,x):
    coarse = F(q[y//3][x//3],189)
    perm = a*((y==pi[x])-F(y//3==pi[x]//3,3))
    return coarse+perm+(b-a)*v[y]*w[x]/9

def mul(A,B):
    return [[sum(x*y for x,y in zip(r,c)) for c in zip(*B)] for r in A]

def power(A,n):
    X = A
    for _ in range(1,n):
        X = mul(X,A)
    return X

def orbit(x):
    return 3*(sum(x)%3)+(x[0]-x[2])%3

def raw(y,x):
    return F(sum(product_weight(y,x,s) for s in range(3)), 3*343)

def product_weight(y,x,s):
    m=1
    for i,j in zip(y,x):
        m *= 2+((i-j-s)%3==0)
    return m

def main():
    T=[[entry(y,x) for x in U] for y in U]
    assert all(sum(r)==1 for r in T) and all(sum(c)==1 for c in zip(*T))
    assert min(map(min,T))==F(2,189)>0
    assert all(D%t.denominator==0 for row in T for t in row) and D%2==1
    # The six-step table is compared with a separately constructed walk.
    labels=list(product(range(3),repeat=3))
    C=[[raw(y,x) for x in labels] for y in labels]
    lift=[[T[orbit(y)][orbit(x)]/3 for x in labels] for y in labels]
    for n in (1,2,3,6):
        assert power(power(lift,6//n),n)==C
    S=power(T,6)
    assert all(S[orbit(y)][orbit(x)] == 3*raw(y,x) for x in labels for y in labels)
    # Ensure that the displayed construction is precisely the formal witness.
    formal=(Path(__file__).resolve().parents[1]/"Review7F/Sixth.lean").read_text()
    assert f"def D : Nat := {D}" in formal
    for name,M,d in (("step",T,D),("endpoint",S,343)):
        matrix=literal_eval(re.search(r"def "+name+r" : Table :=\s*(\[\[.*?\]\])",formal,re.S)[1])
        assert matrix==[[t*d for t in r] for r in M]
    for n in (2,3,6):
        L=power(T,6//n)
        assert len({L[i][i] for i in U})>1
    print("V  Positive sixth root. Minimum 2/189, scale 30438639 and exact 9-by-9 Lean tables.")
    print("V  All 729 raw entries match independent three-arm walks at m=1,2,3,6.")

if __name__=="__main__":
    main()
