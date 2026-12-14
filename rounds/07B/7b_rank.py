"""Small exact checks for projected tetrahedra. Standard library only."""
from itertools import product, combinations
from collections import Counter

# Coefficients are 0, 1, w, 1+w in F4 with w^2+w+1=0.
MUL = ((0,0,0,0), (0,1,2,3), (0,2,3,1), (0,3,1,2))
NZ = range(1,4)
CONJ = (0,1,3,2)
BASIS = ((1,0,0),(0,1,0),(0,0,1))


def normalized(x):
    return tuple(MUL[CONJ[next(c for c in x if c)]][a] for a in x)


def matrix(x, y):
    # A 3-by-3 matrix as nine two-bit fields.
    return sum(MUL[a][b] << (6*i+2*j)
               for i,a in enumerate(x) for j,b in enumerate(y))


def times(v, c):
    return sum(MUL[c][(v >> i) & 3] << i for i in range(0,18,2))


def rank(rows):
    basis = {}
    for v in rows:
        while v:
            p = (v.bit_length()-1)//2
            a = v >> (2*p)
            if p in basis:
                v ^= basis[p][a]
            else:
                norm = times(v, CONJ[a])
                basis[p] = (0, norm, times(norm,2), times(norm,3))
                break
    return len(basis)


def frames():
    # First three projective vectors are the ordered coordinate axes.
    # Mod out residual diagonal row rescaling on the two extra points.
    pts = sorted({normalized(x) for x in product(range(4), repeat=3) if any(x)})
    assert len(pts) == 21
    def move(t, x):
        return normalized(tuple(MUL[c][z] for c,z in zip(t,x)))
    extra = sorted({min((move((1,i,j),x), move((1,i,j),y))
                        for i,j in product(NZ, repeat=2))
                    for x,y in product(pts,repeat=2)})
    return pts, [BASIS+t for t in extra]


def twisted():
    # Exhaust all 5-dimensional F4 matrix spaces spanned by rank-one matrices
    # with full row and column support, up to the normalizations in the note.
    pts, first = frames()
    multiples, twist = {}, {}
    for x, y in product(pts,repeat=2):
        v = matrix(x,y)
        multiples[v] = [times(v, c) for c in range(4)]
        for z in multiples[v][1:]:
            twist[z] = matrix(x, tuple(CONJ[b] for b in y))
    assert len(twist) == 1323
    hist = Counter()
    for J in combinations(range(5), 3):
        order = J+tuple(i for i in range(5) if i not in J)
        for xs, ys0 in product(first, repeat=2):
            ys = [ys0[order.index(i)] for i in range(5)]
            vectors = [matrix(x,y) for x,y in zip(xs,ys)]
            if rank(vectors) < 5:
                continue
            # All projective coefficient vectors, last nonzero entry set to one.
            sums, projected = [0], set()
            for v in vectors:
                projected.update(twist[z^v] for z in sums if (z^v) in twist)
                if v != vectors[-1]:
                    sums = [z^c for z in sums for c in multiples[v]]
            hist[rank(projected)] += 1
    print("V. Normalized frames per factor:", len(first))
    print("V. Five-generator cases by twisted rank:", sorted(hist.items()))
    assert hist == {5: 32859, 6: 20051, 7: 258}
    assert max(hist) < 9


def controls():
    # Count the zero, triangle and four-site flows in the additive group F3^n.
    for n in range(1, 4):
        g = 3**n
        V = list(product(range(3), repeat=n))
        add = {(x,y): tuple((a+b) % 3 for a,b in zip(x,y))
               for x,y in product(V, repeat=2)}
        neg = {x: tuple(-a % 3 for a in x) for x in V}
        zero = V[0]
        count = Counter()
        for a,b,c in product(V, repeat=3):
            d, e, f = neg[add[a,b]], add[a,neg[c]], add[b,c]
            assert add[add[d,e],f] == zero
            count[sum(any(t != zero for t in v)
                      for v in ((a,b,d), (a,c,e), (b,c,f), (d,e,f)))] += 1
        assert count == {0:1, 3:4*(g-1), 4:g**3-1-4*(g-1)}
        lo = g**3 + (g-1)*(2*g-1)
        hi = 1+3*(count[3]//2)+6*(count[4]//2)
        assert hi == 3*g**3-2-6*(g-1)
        print("V. Copies, analytic lower, descended upper:", n, lo, hi)
    # Check the 3- and 6-product decompositions on every multilinear basis tuple.
    def mult(x,y):
        a,b = x
        c,d = y
        return (a*c-b*d, a*d+b*c-b*d)
    def pair(x,y):
        a,b = x
        c,d = y
        return (-b*d, -(a-b)*(c-d), -a*c)
    def tr(x):
        return 2*x[0]-x[1]
    B = [(1,0), (0,1)]
    for x,y,z in product(B, repeat=3):
        assert tr(mult(mult(x,y),z)) == sum(t*tr(mult(u,z)) for t,u in
            zip(pair(x,y), [(1,0),(0,1),(-1,-1)]))
        for w in B:
            L,R = pair(mult((2,1),x), y), pair(z,w)
            assert tr(mult(mult(x,y), mult(z,w))) == sum(
                L[i]*R[j]*(1,0,-1)[(i+j)%3] for i,j in product(range(3),repeat=2))
    print("V. All eight triangle and sixteen four-color trace coefficients passed.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    controls()
    twisted()
