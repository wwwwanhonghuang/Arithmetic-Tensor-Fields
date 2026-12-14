"""Paper VIII. Reproduce the eight equal ranks by counting outputs over GF(4)."""
from itertools import product
from collections import Counter

F = range(4)
A, B = 2, 3
MUL = ((0,0,0,0), (0,1,2,3), (0,2,3,1), (0,3,1,2))
V = frozenset(product(F, repeat=3))
ZERO = frozenset({(0,0,0)})


def dot(u,v):
    return MUL[u[0]][v[0]] ^ MUL[u[1]][v[1]] ^ MUL[u[2]][v[2]]


def scalar(t,u):
    return tuple(MUL[t][x] for x in u)


def rank(code, rows):
    return len({tuple(dot(u,v) for u in rows) for v in code})


def main():
    points = {frozenset(scalar(t,u) for t in F) for u in V-ZERO}
    planes = {frozenset(v for v in V if dot(u,v)==0) for u in V-ZERO}
    codes = {V,ZERO} | points | planes
    probes = [((1,0,0),(0,1,0)), ((1,0,0),), ((1,1,0),),
              ((0,0,1),), ((1,0,1),), ((A,0,1),),
              ((1,A,0),(0,1,1)), ((1,B,0),(0,A,1))]
    target = frozenset((t,0,MUL[B][t]) for t in F)
    counts = [len(codes)]
    for i,rows in enumerate(probes,1):
        if rank(target,rows) != 4 or rank(V,rows) != 4**len(rows):
            raise ValueError("target or ambient rank")
        histogram = Counter(rank(code,rows) for code in codes)
        codes = {code for code in codes if rank(code,rows) == 4}
        counts.append(len(codes))
        print(i, sorted(histogram.items()), len(codes))
    if codes != {target}:
        raise ValueError("ambiguous output")
    print("Candidate counts", counts)


if __name__ == "__main__":
    main()
