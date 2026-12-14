"""A finite optimum for query-aware encoding. No fitted parameters."""
from itertools import combinations
from fractions import Fraction as F


def bit(x,i):
    return (x>>i)&1


def law(name,n):
    def weight(x,i):
        if name=="independent":
            return 1
        if name=="priority":
            return (7,3,2,1)[i]
        if name=="even":
            return int(x.bit_count()%2==0)
        if name=="feedback":
            return 1+2*bit(x,i)
        raise ValueError(name)
    return [[weight(x,i) for i in range(n)] for x in range(2**n)]


def losses(W):
    n=len(W[0])
    N=2**n
    return [[sum(w for i,w in enumerate(row) if bit(x^y,i))
             for y in range(N)] for x,row in enumerate(W)]


def exact(W,size):
    A=losses(W)
    total=sum(map(sum,W))
    # Decoders with unused messages are covered by augmenting their codebooks.
    best,book=min((sum(min(row[y] for y in B) for row in A),B)
                  for B in combinations(range(len(A)),size))
    return F(best,total),book


def partition(W,size):
    # Each block optimizes every output bit separately.
    n=len(W[0])
    best=sum(map(sum,W))
    blocks=[]
    def visit(x):
        nonlocal best
        score=sum(min(sum(W[z][i] for z in block if bit(z,i)==v)
                      for v in (0,1)) for i in range(n) for block in blocks)
        if score>=best:
            return
        if x==len(W):
            best=score
            return
        for block in blocks:
            block.append(x)
            visit(x+1)
            block.pop()
        if len(blocks)<size:
            blocks.append([x])
            visit(x+1)
            blocks.pop()
    visit(0)
    return F(best,sum(map(sum,W)))


def parity_control():
    masks=[x for x in range(16) if not x.bit_count()%2]
    for v in (F(0),F(1,16),F(1,8),F(3,16),F(1,4),F(1)):
        score=lambda x,y:F((x^y).bit_count(),4)+v*(y.bit_count()%2)
        costs={B:sum(min(score(x,y) for y in B) for x in masks)/8
               for B in combinations(range(16),2)}
        assert min(costs.values())==min(F(1,4)+v,F(3,8))
        assert min(t for B,t in costs.items() if set(B)<=set(masks))==F(3,8)
        if v<=F(1,4):
            for d,base in [(1,F(3,8)),(3,F(5,16))]:
                assert {t for (a,b),t in costs.items() if (a^b).bit_count()==d}=={base+v/2}
    print("All parity-constrained and mixed pairs checked at six penalty values.")


def main():
    parity_control()
    for name in ("independent","priority","even","feedback"):
        small=law(name,3)
        for size in (1,2,3,4):
            assert exact(small,size)[0]==partition(small,size)
        W=law(name,4)
        target={"independent":[32,20,12,8,0],"priority":[104,48,24,8,0],
                "even":[16,8,6,0,0],"feedback":[32,24,15,8,0]}[name]
        for b in (0,1,2,3,4):
            cost,book=exact(W,2**b)
            assert cost*sum(map(sum,W))==target[b]
            print(name,b,cost,book)
            assert (cost==0)==(b>=4-int(name=="even"))
        assert exact(W,1)[0]==(F(1,4) if name=="feedback" else F(1,2))


if __name__=="__main__":
    main()
