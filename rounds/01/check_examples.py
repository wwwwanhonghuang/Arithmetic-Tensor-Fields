"""Finite sanity checks for the Round 1 review. Python 3.10+ standard library."""
from fractions import Fraction as F
from itertools import product, combinations
from math import comb

def require(condition):
    if not condition:
        raise AssertionError("Failed control")

def parity(a):
    a = F(a)
    require(a.denominator % 2 == 1)
    return a.numerator % 2

def rank2(matrix):
    rows = [[v % 2 for v in r] for r in matrix]
    rank = 0
    for c in range(len(rows[0])):
        k = next((j for j in range(rank,len(rows)) if rows[j][c]),None)
        if k is None:
            continue
        rows[k],rows[rank] = rows[rank],rows[k]
        for j in range(rank+1,len(rows)):
            if rows[j][c]:
                rows[j] = [x ^ y for x,y in zip(rows[rank],rows[j])]
        rank += 1
    return rank

labels = range(3)
def tuples(n):
    return list(product(labels,repeat=n))

def profile(code):
    n = len(next(iter(code)))
    profile = []
    for k in range(1,n):
        for cut in combinations(range(n),k):
            other = [j for j in range(n) if j not in cut]
            left = {tuple(x[j] for j in cut) for x in code}
            right = {tuple(x[j] for j in other) for x in code}
            pairs = {(tuple(x[j] for j in cut),tuple(x[j] for j in other)) for x in code}
            rank = rank2([[int((x,y) in pairs) for y in right] for x in left])
            require(rank*len(code) == len(left)*len(right))
            profile.append(rank)
    return profile

rep = {(a,a,a) for a in labels}
sumzero = {(a,b,(-a-b)%3) for a,b in tuples(2)}
mds = {(a,b,(a+b)%3,(a-b)%3) for a,b in tuples(2)}
require(profile(rep) == profile(sumzero) == [3]*6)
require(profile(mds) == [3]*4+[9]*6+[3]*4)
require(len(rep) == 3 and len(sumzero) == 9)
print("Cut matrices checked for three ternary codes, 26 nontrivial ordered cuts in total.")

# A single internal label with two independent equalities.
def w(x):
    return F(3 if x%3 == 0 else 2,7)

for a,b,c in tuples(3):
    weight = sum(w(a-z)*w(b-z)*w(c-z) for z in labels)
    require(parity(weight) == int((a,b,c) in rep))
    require(parity(w(a+b+c)) == int((a,b,c) in sumzero))
print("Boundary reductions checked for all 27 triples in each model.")

I = [[int(i==j) for j in range(4)] for i in range(4)]
H = [[(-1)**((i&j).bit_count()) for j in range(4)] for i in range(4)]
require(all(sum(x*y for x,y in zip(H[i],H[j])) == 4*I[i][j]
            for i,j in product(range(4),repeat=2)))
require(rank2(I) == 4 and rank2(H) == 1)
print("Walsh basis change checked. Primitive ranks over F2 are 4 and 1.")

def K(l,a,b):
    return F(1,3) + F(1,7**l)*(int(a==b)-F(1,3))

for l in range(9):
    for a,b in tuples(2):
        require(sum(K(l,a,i)*w(i-b) for i in labels) == K(l+1,a,b))
    probs = []
    for a,b,c in tuples(3):
        p = sum(K(l,i,a)*K(l,i,b)*K(l,i,c) for i in labels)/3
        require(parity(p) == int(a==b==c))
        probs.append((a,b,c,p))
    require(sum(p for _,_,_,p in probs)==1)
    # Real part of the product of a character and its conjugate.
    require(sum((1 if a==b else F(-1,2))*p for a,b,c,p in probs) == F(1,7**(2*l)))
    require(sum(27*(p-F(1,27))**2 for a,b,c,p in probs) == 6*F(1,7**(4*l))+2*F(1,7**(6*l)))
print("Walk, three-arm boundary, parity and correlations checked at lengths 0 through 8.")

require(all(pow(u,n,8)==1 and pow(u,n,4)!=pow(7,-1,4)
            for n in range(2,21,2) for u in (1,3,5,7)))
print("Scalar obstruction checked on odd residue classes for even powers 2 through 20.")

counts = []
for n in range(101):
    value,rem = divmod(comb(4*n,n),3*n+1)
    require(rem==0)
    if value%2:
        counts.append(n)
require(counts == [0,1,5,21,85])
print("Odd counts for rooted ordered 4-ary trees through order 100:", counts)

for n in range(7):
    words = range(2**n)
    # The accepted triples produced by repeatedly prefixing a shared bit.
    outputs = [(0,0,0)]
    for j in range(n):
        outputs=[tuple(value+bit*(2**j) for value in xyz) for xyz in outputs for bit in (0,1)]
    accepted = set(outputs)
    require(len(accepted)==len(outputs)==2**n)
    errors = 0
    for triple in product(words,repeat=3):
        target = len(set(triple)) == 1
        require(target == (triple in accepted))
        errors += int(target)
    require(F(errors,2**(3*n)) == F(1,2**(2*n)))
print("Ordered triple-copy tables, parse counts and always-reject errors checked through n = 6.")
print("All finite checks passed. They are not general formal proofs.")
