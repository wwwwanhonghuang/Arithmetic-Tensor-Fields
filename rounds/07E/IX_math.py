"""Paper IX technical appendices. Exact calculations, no external dependencies."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import comb, factorial


def brute(word):
    """Independently visit the three rule identities at every position."""
    hist = Counter()
    for path in product(range(3), repeat=len(word)):
        selected = tuple(int(r >= 2-x) for x, r in zip(word, path))
        if all(not (a and b) for a, b in zip(selected, selected[1:])):
            hist[sum(selected)] += 1
    return hist


def packed(word, d, modulus=None):
    """Return the N and V ending counts in the basis 1,t,...,t^d at z=1+t."""
    left = [1] + [0]*d
    right = [0]*(d+1)
    for x in word:
        u = [(2-x)*(a+b) for a, b in zip(left, right)]
        v = [(1+x)*(a+b) for a, b in zip(left, [0]+left[:-1])]
        if modulus:
            u = [a % modulus for a in u]
            v = [a % modulus for a in v]
        left, right = u, v
    return tuple(left), tuple(right)


def times(a, b):
    return tuple(sum(a[i]*b[j-i] for i in range(j+1)) for j in range(len(a)))


def add(a, b):
    return tuple(x+y for x, y in zip(a, b))


def matmul(a, b):
    return tuple(add(times(a[2*i], b[j]), times(a[2*i+1], b[2+j]))
                 for i in range(2) for j in range(2))


def leaf(x, d):
    a, b = 2-x, 1+x
    return ((a,)+(0,)*d, (a,)+(0,)*d, ((b,b)+(0,)*d)[:d+1], (0,)*(d+1))


@lru_cache(None)
def shapes(word):
    if len(word) == 1:
        return (leaf(word[0], 2),)
    return tuple(matmul(r, l) for cut in range(1, len(word))
                 for l in shapes(word[:cut]) for r in shapes(word[cut:]))


def grammar():
    paths = valid = trees = 0
    for n in range(8):
        for x in product(range(2), repeat=n):
            hist = brute(x)
            valid += sum(hist.values())
            paths += 3**n
            a, b = packed(x, n)
            expected = tuple(sum(c*comb(j, i) for j, c in hist.items()) for i in range(n+1))
            assert add(a, b) == expected
            for m in (2, 4, 16, 81):
                c, d = packed(x, n, m)
                assert tuple(t % m for t in add(c,d)) == tuple(t % m for t in expected)
            if 1 <= n <= 6:
                matrices = shapes(x)
                assert len(matrices) == comb(2*n-2, n-1)//n
                assert len(set(matrices)) == 1
                m = matrices[0]
                assert add(m[0], m[2]) == (expected+(0,0))[:3]
                trees += len(matrices)
    assert (paths, valid, trees) == (335923,93643,3238)
    assert brute((1,0,1)) == Counter({0:2, 1:9, 2:8})
    assert add(*packed((0,1,1), 0)) == (13,)
    assert add(*packed((1,0,1), 0)) == (19,)
    print("255 cue words. Candidate histories, accepted histories, binary presentations:", paths, valid, trees)
    print("order     0 1 2 3 4 5 6")
    for k in (1,2,4):
        print("k =", k, " ".join(str(4*(d+1) if factorial(d) % (2**k) else 0) for d in range(7)))
    print("n cue    bits(f0,f1,f2) residues modulo 256    bits(den(f2/f0))")
    for n in (16,64,256,1024):
        for name, x in (("0", [0]*n), ("1", [1]*n), ("01", [0,1]*(n//2))):
            counts = add(*packed(x,2))
            mods = tuple(a % 256 for a in add(*packed(x,2,256)))
            assert mods == tuple(a % 256 for a in counts)
            print(n, name, tuple(v.bit_length() for v in counts), mods,
                  F(counts[2], counts[0]).denominator.bit_length())


def packed_bits(mat):
    """Encode all coefficients modulo two as a single binary vector."""
    return sum((v & 1) << i for i, v in enumerate(a for t in mat for a in t))


def pivot_add(basis, value):
    while value:
        pivot = value.bit_length()-1
        if pivot not in basis:
            basis[pivot] = value
            return
        value ^= basis[pivot]


def depth_ranks(d):
    """Reachability on distinct parity matrices. Keep only shortest presentations."""
    unit = (1,)+(0,)*d
    zero = (0,)*(d+1)
    start = unit, zero, zero, unit
    front = {start}
    seen = set()
    by_length = []
    out = []
    bases = [{}, {}, {}, {}]
    for length in range(2*d+3):
        seen.update(front)
        by_length.append(tuple(front))
        for a, b, c, e in front:
            pivot_add(bases[0], packed_bits((a,c)))
            pivot_add(bases[1], packed_bits((add(a,c),add(b,e))))
            pivot_add(bases[2], packed_bits((a,b,c,e)))
        for left in range(length+1):
            for P, S in product(by_length[left], by_length[length-left]):
                cols = P[0], P[2]
                rows = add(S[0],S[2]), add(S[1],S[3])
                dual = tuple(times(row, col)[::-1] for row in rows for col in cols)
                pivot_add(bases[3], packed_bits(dual))
        out.append(tuple(map(len,bases)))
        front = {tuple(tuple(v & 1 for v in cell) for cell in matmul(leaf(x,d), M))
                 for M, x in product(front, range(2))} - seen
    return out


def ranks():
    print("d   ranks at 2d, 2d+1, 2d+2 in order of columns, rows, fragments, contexts")
    for d in range(13):
        log = depth_ranks(d)
        u = 2*(d+1)
        assert log[-1] == (u,u,2*u,2*u)
        assert log[-2] == (u,u,2*u-1,2*u-1)
        assert log[-3][:2] == (u-1,u-1)
        print(d, *log[-3:])


def capped(q):
    """All candidates within the gap bound for the 2 x 2 example."""
    assert q % 2 and q >= 3
    entries = {F(2*d+s, d) for d in range(1,q+1,2) if q*q <= 8*d*d for s in (-1,1)}
    losses = []
    for a,b,c in product(entries, repeat=3):
        d = b*c/a
        if d in entries:
            losses.append((F(3)-a)**2+(F(1)-b)**2+(F(1)-c)**2+(F(3)-d)**2)
    return len(entries), len(losses), min(losses)-4


def matrix():
    print("odd denominator cap, entries, feasible rank-one products in box, excess")
    for q in (3,5,7,9,11,15,21,31):
        hits, feasible, gap = capped(q)
        assert F(2,q*q) <= gap <= F(4,q*q)
        print(q, hits, feasible, gap)
    for a,b in product(range(-8,9),repeat=2):
        if not (a%2 or b%2):
            continue
        vals = [F(2*c, a*a+b*b) for c in (a*a, a*b, b*b)]
        assert all(x.denominator%2 for x in vals)
        assert all((v.numerator % 2) == (a*b % 2) for v in vals)


def loss_certificate():
    print("s  q   squared loss, all residues checked")
    for s, q in product((3,4,5), (1,3,9,33)):
        x, y = F(q-1,q), F(1,q)
        actual = F(0)
        for tup in product(range(3),repeat=s):
            target = (4,3,3)[tup[0]] if len(set(tup)) == 1 else 0
            value = (4*x, F(0), 3*y)[tup[0]]
            for i in tup[1:]:
                value *= (x, F(0), y)[i]
            if tup == (1,)*s:
                value += 3
            assert value.denominator % 2 and (value-target).numerator % 2 == 0
            actual += (value-target)**2
        gram = 25 - 32*x**s - 18*y**s + (16*x*x+9*y*y)*(x*x+y*y)**(s-1)
        assert actual == gram > 9
        print(s,q,actual)


def cycle(s, steps, length):
    """Enumerate all contractions by traversing incident pairs, including the seam."""
    triangles = [(x,t) for x in range(1,length+1) for t in steps]
    pairs = [{} for _ in range(s)]
    for label,(x,t) in enumerate(triangles):
        path = [x+i*t for i in range(s)]
        for i,d in enumerate(pairs):
            key = path[i-1],path[i]
            assert key not in d
            d[key] = label
    assignments = []
    def walk(path,labels):
        i = len(path)
        if i == s:
            seam = pairs[0].get((path[-1],path[0]))
            if seam is not None:
                assignments.append((tuple(path),tuple(labels+[seam])))
            return
        for t in steps:
            nxt = path[-1]+t
            label = pairs[i].get((path[-1],nxt))
            if label is not None:
                walk(path+[nxt],labels+[label])
    for x in range(1,length+1):
        walk([x],[])
    assert sum(len(set(labels)) == 1 for _,labels in assignments) == len(triangles)
    return [path for path,labels in assignments if len(set(labels))>1]


def cycles():
    for s in range(3,8):
        assert not cycle(s, (1,3), 10)
        bad = cycle(s,(1,2,3),10)
        assert len(bad) == (16,42,100,200,320)[s-3]
        if s == 4:
            assert (5,6,8,11) in bad
        print("cycle",s,"mixed assignments for steps 1,2,3:", len(bad))


def count_layers(n,k,A,B):
    """Budget A/B on absolute squared loss."""
    visible = sum(comb(n,t) for t in range(min(n+1,k)))
    if A == 0:
        return (1<<n)
    layer = 1
    skipped = mass = 0
    for t in range(n+1):
        w = 4**t
        if A <= B*(mass+layer*w):
            skipped += (A-B*mass-1)//(B*w)
            return max(visible, (1<<n)-skipped)
        mass += layer*w
        skipped += layer
        layer = layer*(n-t)//(t+1)
    return visible


def layers():
    cases = 0
    for n in range(9):
        smallest = sorted(4**i.bit_count() for i in range(1<<n))
        mass = [0]
        for w in smallest:
            mass.append(mass[-1]+w)
        for k in range(1,n+3):
            v = sum(i.bit_count()<k for i in range(1<<n))
            for total,e in product(mass,(-1,0,1)):
                A = max(0,2*total+e)
                got = count_layers(n,k,A,2)
                feasible = next(r for r in range(v,(1<<n)+1)
                                if r == (1<<n) or 2*mass[(1<<n)-r] < A)
                assert got == feasible
                cases += 1
    assert cases == 13986
    print("integer layer tests:",cases)
    print("n k   counts for squared relative tolerances 1/n, 2^(-n/8), 2^(-n/2)")
    for n in (8,16,24,32,40,48,64):
        for k in (1,n//4,n//2):
            print(n,k,*(count_layers(n,k,5**n,B) for B in (n,2**(n//8),2**(n//2))))


def uniform():
    print("q   peak depth, peak error floors at scale 10^8, tail upper floor at scale 10^8")
    for q in (65,129,257,1025):
        scale = F(q+2,3*q)
        assert scale.numerator * pow(scale.denominator,-1,16) % 16 == 1
        errors = {}
        last,cur = 1,3
        for n in range(1,257):
            assert cur == sum(add(*packed([0]*n,0)))
            errors[n] = cur*(scale**n-F(1,3**n))
            if n <= 7:
                vals = [sum(add(*packed(x,0))) for x in product(range(2), repeat=n)]
                assert max(vals) == cur
            last,cur = cur,2*(cur+last)
        peak = max(errors,key=errors.get)
        tail = 257*F(2,q)*(F(8,9)*(1+F(2,q))**2)**128
        assert tail < errors[peak]
        assert F(258,257)**2 * F(8,9)*(1+F(2,q))**2 < 1
        print(q,peak,int(10**8*errors[peak]), int(10**8*tail))



def several_primes():
    """Exact joint residue tests, plus independent type and word counts."""
    for s,q in product(range(3,6), (1,7,31,121)):
        loss = F(0)
        for tup in product(range(2),repeat=s):
            value = F(2,q) if tup[0] == 0 else F(3)
            for bit in tup[1:]:
                value *= F(4,q) if bit == 0 else 1+F(2,q)
            target = (2+int(tup[0])) if len(set(tup)) == 1 else 0
            assert (value-target).numerator % 6 == 0
            loss += (value-target)**2
        assert loss > 4
    print("Two prime tests: n k2 k3 visible2 visible3 union rank at 1/10 squared tolerance")
    for n in (1,2,3,4,5,6,8,16,32):
        k2, k3 = max(1,n//4), max(1,n//6)
        b2 = b3 = union = total = 0
        by_square = Counter()
        for i in range(n+1):
            for j in range(n-i+1):
                count = comb(n,i)*comb(n-i,j)
                weight = 4**i * 9**j
                by_square[weight] += count
                total += count*weight
                b2 += count*(i<k2)
                b3 += count*(j<k3)
                union += count*(i<k2 or j<k3)
        assert total == 14**n
        assert b2 == sum(comb(n,i)*2**(n-i) for i in range(k2))
        assert b3 == sum(comb(n,j)*2**(n-j) for j in range(k3))
        if n <= 8:
            direct = Counter()
            for x in product((1,2,3), repeat=n):
                direct[4**x.count(2)*9**x.count(3)] += 1
            assert direct == by_square
        remaining = total
        keep = 0
        for weight in sorted(by_square, reverse=True):
            if remaining*10 < total:
                break
            hits = min(by_square[weight], (10*remaining-total)//(10*weight)+1)
            keep += hits
            remaining -= hits*weight
        assert 10*remaining < total
        print(n,k2,k3,b2,b3,union,max(b2,b3,keep))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with Python assertions enabled")
    grammar()
    ranks()
    matrix()
    loss_certificate()
    cycles()
    layers()
    uniform()
    several_primes()
    print("All Paper IX appendix checks passed.")
