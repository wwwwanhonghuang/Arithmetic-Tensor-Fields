"""Independent finite controls on Paper I's appendices and Paper IV.

Run with python3, without optimization.  No project tables or programs are read.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, lcm, prod


def transpose(rows):
    return [list(row) for row in zip(*rows)]


def multiply(a, b):
    cols = transpose(b)
    return [[sum(x*y for x, y in zip(row, col)) for col in cols] for row in a]


def tensor(a, b):
    return [[x*y for x in row for y in col] for row in a for col in b]


def rref(matrix, p):
    """Eliminate over the field, recording pivot columns and a right kernel."""
    a = [[x % p for x in row] for row in matrix]
    pivots = []
    for j in range(len(a[0])):
        k = len(pivots)
        i = next((i for i in range(k, len(a)) if a[i][j]), None)
        if i is None:
            continue
        a[k], a[i] = a[i], a[k]
        inv = pow(a[k][j], -1, p)
        a[k] = [inv*x % p for x in a[k]]
        for i in range(len(a)):
            if i != k and a[i][j]:
                t = a[i][j]
                a[i] = [(x-t*y) % p for x, y in zip(a[i], a[k])]
        pivots.append(j)
    basis = []
    for j in range(len(a[0])):
        if j not in pivots:
            x = [0]*len(a[0])
            x[j] = 1
            for i, col in enumerate(pivots):
                x[col] = -a[i][j] % p
            basis.append(x)
    return len(pivots), basis


def matsmith(matrix, p, k):
    """Truncated elementary exponents by integer row elimination mod p^k."""
    m = p**k
    a = [[F(x).numerator * pow(F(x).denominator, -1, m) % m for x in row]
         for row in matrix]
    exps = []
    for e in range(k):
        while a and a[0]:
            pivot = next(((i, j) for i, row in enumerate(a)
                          for j, x in enumerate(row) if x % p), None)
            if pivot is None:
                a = [[x//p for x in row] for row in a]
                m //= p
                break
            i, j = pivot
            row = a.pop(i)
            inv = pow(row[j], -1, m)
            a = [[(x-r[j]*inv*y) % m for h, (x, y) in enumerate(zip(r, row)) if h != j]
                 for r in a]
            exps.append(e)
    return exps


def detectors():
    for p in (2, 3, 5, 7):
        v, d = p*p, p*(p+1)//2
        points = list(product(range(p), repeat=2))
        H = [[int((x if d == p else (y-d*x) % p) == b) for x, y in points]
             for d in range(p+1) for b in range(p)]
        assert multiply(transpose(H), H) == [
            [1+p*(i == j) for i in range(v)] for j in range(v)]
        rank, ker = rref(H, p)
        assert rank == d
        assert all(x % p == 0 for row in multiply(ker, transpose(ker)) for x in row)
        assert matsmith(H, p, 3) == [0]*d+[1]*(v-d)
        if p != 3:
            continue
        H2 = tensor(H, H)
        assert matsmith(H2, 3, 3) == [0]*36+[1]*36+[2]*9
        # Impose the two families of slot-sum equations on the full kernel.
        rows = [[int(i == j) for i in range(v)] for j in range(v)]
        one = [[1]*v]
        _, N = rref(H2+tensor(rows, one)+tensor(one, rows), 3)
        assert len(N) == 39
        G = multiply(N, transpose(N))
        assert rref(G, 3)[0] == 8  # Stronger than the sufficient bound 30.
        assert all(x % 3 == 0 for row in multiply(tensor(ker, ker), transpose(N)) for x in row)
    for n, real, modular in (
        (1, 7, [6, 9, 9]), (2, 46, [36, 72, 81]), (3, 298, [216, 540, 702]),
        (4, 2194, [1296, 3888, 5832]), (8, 8016706, [1679616, 8398080, 20155392])
    ):
        energies = Counter({1: 1})
        digits = Counter({0: 1})
        for _ in range(n):
            a, b = Counter(), Counter()
            for e, t in energies.items():
                a[e*12] += t
                a[e*3] += 8*t
            for j, t in digits.items():
                b[j] += 6*t
                b[j+1] += 3*t
            energies, digits = a, b
        assert [sum(t for j, t in digits.items() if j < k) for k in (1,2,3)] == modular
        left, width = 3*36**n//4, 0
        for e in sorted(energies, reverse=True):
            take = min(energies[e], left//e+1)
            width += take
            left -= take*e
            if left < 0:
                break
        assert width == real
    print("I affine: four primes, all five width rows, ternary two-slot N dimension 39, Gram rank 8.")


def gauge():
    labels = list(product(range(3), repeat=4))
    cuts = [(i,) for i in range(4)]+list(combinations(range(4), 2))[:3]
    def w(t, x):
        return (1-t)/3+t*(x % 3 == 0)
    for p, t, s, scale, expected in (
        (2,F(1,7),F(1,7),1,[[0]*3]*4+[[0]*9]*3),
        (3,F(1,7),F(1,7),1,[[0]*3]*4+[[0]*9]*3),
        (7,F(1,7),F(1,7),49,[[0,0,0]]*2+[[0,0,1]]*2+[[0]*4+[1]*4+[2]]*3),
        (2,F(2,7),F(8,21),1,[[0,1,1]]*3+[[0,3,3]]+[[0,1,1,3,3,4,4,4,4]]*3),
        (2,F(0),F(8,21),1,[[0,3,3]]*2+[[0],[0,3,3]]+[[0,3,3]]*3)
    ):
        vals = {z:scale*w(t,u-x-y)*w(s,v-x+y) for z in labels for x,y,u,v in [z]}
        for cut, exps in zip(cuts,expected):
            def key(z):
                return tuple(z[i] for i in cut)+tuple(z[i] for i in range(4) if i not in cut)
            flat = [vals[z] for z in sorted(labels, key=key)]
            step = 3**(4-len(cut))
            mat = [flat[j:j+step] for j in range(0,81,step)]
            assert matsmith(mat,p,6) == exps, (p,t,s,cut,matsmith(mat,p,6))
            if p != 3:
                assert matsmith([[x/9 for x in row] for row in mat],p,6) == exps
            if cut == (0,1) and t == F(1,7) and scale == 1:
                assert all(sum(row) == 1 for row in mat+transpose(mat))
                assert [row.index(F(9,49)) for row in mat] == [0,5,7,4,6,2,8,1,3]
    print("I gauge: seven cuts, five parameter and prime choices, raw and unit-normalized profiles.")


def counts():
    expected = {1:(2,3,1,1),2:(3,6,1,3),3:(4,10,4,10),4:(5,15,5,31),
                6:(7,28,28,234),8:(9,45,157,1887),16:(17,153,118717,10382591)}
    for n, want in expected.items():
        # Multinomial classes, independent of the coefficient recurrence.
        totals = Counter()
        for b in range(n+1):
            for c in range(n+1-b):
                totals[2*b+5*c] += comb(n,b)*comb(n-b,c)
        assert tuple(sum(t for j,t in totals.items() if j<k) for k in [3,6,n,2*n]) == want
        D, L = 0, 0
        for k in range(1,5*n+2):
            D += totals[k-1]
            L += D
            assert L == sum(max(k-j,0)*t for j,t in totals.items())
    print("I repeated interfaces: multinomial counts and class lengths through 16 copies.")


def overlapping_masks():
    # Non-split group extension Z/4 -> Z/2, unlike independent binary labels.
    # Three tested sites share parity. A fourth, untested site stores the sum mod 4.
    labels = list(product(range(4),repeat=3))
    code = [x+(sum(x)%4,) for x in labels if len({a%2 for a in x}) == 1]
    assert len(code) == 16
    # Keep all labels except one at each tested site.
    masks = [set(range(4))-{i} for i in range(3)]
    states = list(product(code, repeat=2))
    source = [w for w in states if all(row[i] in masks[i] for row in w for i in range(3))]
    bits = list(product(range(2),repeat=2))
    kept = Counter()
    for w in source:
        for d, a, b, c in product(bits,repeat=4):
            shifts = (a,b,c)
            # Each shift is a codeword, including its component at the untested site.
            out = tuple(tuple((row[i]+d[h]+2*shifts[i][h])%4 for i in range(3))
                        + ((row[3]+3*d[h]+2*sum(j[h] for j in shifts))%4,)
                        for h,row in enumerate(w))
            for i in range(3):
                y = [row[i] for row in out]
                first = next(t for t in bits if sum((y[h]-t[h])%2 for h in (0,1))==1)
                if first != d:
                    break
                internal = next(t for t in bits if
                                all((y[h]-d[h]-2*t[h])%4 in masks[i] for h in (0,1)))
                if internal != shifts[i]:
                    break
            else:
                kept[out] += 1
    assert kept == Counter(states)
    print("I masks: three tested sites, nonsplit class quotient and all 256 outputs exactly once.")


def identity(n):
    return [[int(i == j) for i in range(n)] for j in range(n)]


def transition(w, p):
    # w includes the distinguished label. Recover every column by stationarity.
    n = len(p)
    assert len(w) == n+1 and sum(w) == 1 and w[0] == F(1,3)
    assert prod(p) == F(1,7)
    assert all(x > 0 and x.denominator % 2 for x in w+p)
    assert all(x.numerator % 2 for x in p)
    zero = w[:]
    for i, factor in enumerate(p):
        moved = w[i+1]*factor
        zero[(i+1)%n+1] -= moved
        zero[0] += moved
    columns = [zero]
    for i, factor in enumerate(p):
        col = zero[:]
        col[0] -= factor
        col[(i+1)%n+1] += factor
        columns.append(col)
    T = transpose(columns)
    assert all(sum(col) == 1 for col in columns)
    assert multiply(T,transpose([w])) == transpose([w])
    return T


def split(w, p, r, c, u):
    n = len(p)
    denom = sum(u**h for h in range(r))
    group = [0]+[1+i//r for i in range(n*r)]
    L = [[int(a == b) for b in group] for a in range(n+1)]
    E = [[x*(u**((j-1)%r)/denom if j else 1) for x in row]
         for j, row in enumerate(transpose(L))]
    new_w = [row[0] for row in multiply(E,transpose([w]))]
    new_p = [c if j+1<r else f/c**(r-1) for f in p for j in range(r)]
    return new_w, new_p, E, L


def verify_link(w, p, r, c, u, positive=True):
    fine_w, fine_p, E, L = split(w,p,r,c,u)
    T, U = transition(w,p), transition(fine_w,fine_p)
    assert (min(map(min,U)) > 0) == positive
    assert multiply(L,E) == identity(len(w))
    # Repeatedly apply the full transition. Integer scaling avoids fraction growth.
    d = lcm(*(x.denominator for row in U for x in row))
    assert d%2
    matrix = [[int(x*d) for x in row] for row in U]
    V = matrix
    for _ in range(r-1):
        V = multiply(matrix,V)
    V = [[F(x,d**r) for x in row] for row in V]
    assert multiply(V,E) == multiply(E,T)
    assert multiply(L,V) == multiply(T,L)
    return fine_w, fine_p, E, L


def windows():
    # Enumerate actual trees, including all combinations of reachable siblings.
    # No assumption that the state and effect modules are diagonal.
    def unary(x):
        return 0, 2*x[0], 2*x[1]

    def binary(x, y):
        return x[1]*y[1], x[2]*y[2], 0

    def dot(v, w):
        return sum(a*b for a,b in zip(v,w))

    states = {(1,0,0), (0,8,0), (0,0,64)}
    readouts = {(1,0,0), (0,64,0), (0,0,1024)}
    for expected in ([0,3,6], [0,1,4], [0,1,2], [0,1,2]):
        assert matsmith(sorted(states),2,20) == expected
        states = states | {unary(x) for x in states} | {binary(x,y) for x,y in product(states,repeat=2)}
    effects = readouts
    for exp, paired in zip(([0,6,10],[0,1,8],[0,1,3],[0,1,3]),
                           ([0,7,12],[0,2,10],[0,2,5],[0,2,5])):
        assert matsmith(sorted(effects),2,20) == exp
        pair = [[dot(e,x) for x in sorted(states)] for e in sorted(effects)]
        assert matsmith(pair,2,20) == paired
        effects = (effects | {tuple(dot(e, unary(v)) for v in identity(3)) for e in effects}
                   | {tuple(dot(e, binary(v,y)) for v in identity(3)) for e,y in product(effects,states)})
    print("I closure: four sweeps of actual preparations, contexts and paired windows.")


def quotient_allowance():
    # Compare the sharp loss against direct tests on congruence classes.
    def val(x, p):
        if x == 0:
            return float('inf')
        j = 0
        while x % p == 0:
            x //= p
            j += 1
        return j
    for p in (2,3,5):
        for family in (
            [(p**h * (3 + p**h), p**h) for h in range(1,7)],
            [(q*p**h, p**h) for h in range(1,7) for q in (0,1)],
            [(q*z,z) for q in range(8) for z in range(1,30)]
        ):
            loss = 0
            for (a,z), (b,w) in combinations(family,2):
                if a*w == b*z:
                    continue
                t = min(val(a-b,p),val(z-w,p))
                u = val(a*w-b*z,p)-val(z,p)-val(w,p)
                loss = max(loss,t-u)
            for g in range(loss+1):
                consistent = True
                for k in range(1,9):
                    out = {}
                    for a,z in family:
                        key = (a % p**(k+g),z % p**(k+g))
                        v = (a//z) % p**k
                        consistent &= out.setdefault(key,v)==v
                assert consistent == (g >= loss)
    print("I normalization: pairwise valuation allowance versus direct finite congruence tests.")


def branch():
    w0 = [F(1,3)]*3
    p0 = [F(1,3),F(3,7)]
    T = transition(w0,p0)
    assert [[63*x for x in row] for row in T] == [[37,16,10],[12,12,39],[14,35,14]]
    assert multiply(T,T) == [[F(2+int(i==j),7) for i in range(3)] for j in range(3)]
    for c, z in ((F(5,7),F(118,2835)),(F(7,9),F(-134,11907))):
        w,p,_,_ = verify_link(w0,p0,2,c,F(4,5),c == F(5,7))
        assert min(transition(w,p)[0]) == z
    for N, beta, delta, x in ((6,F(15,17),F(8,9),F(1,3)),
                              (10,F(909,1001),F(1000,1001),F(379,1001))):
        divisors = [i for i in range(1,N+1) if N%i == 0]
        levels = {1:(w0,[x,1/(7*x)])}
        links = {}
        for D in divisors:
            c,u = beta**(N//D), delta**(N//D)
            for M in divisors:
                if D%M or D <= M:
                    continue
                w,p,E,L = verify_link(*levels[M],D//M,c,u)
                assert levels.setdefault(D,(w,p)) == (w,p)
                links[M,D] = E,L
                if M > 1:
                    E0, L0 = links[1,M]
                    assert links[1,D] == (multiply(E,E0), multiply(L0,L))
        if N == 6:
            y = transpose(links[1,6][0])[1][1:7]
            assert [269297*x for x in y] == [59049,52488,46656,41472,36864,32768]
    print("IV branches: all route products through 12 and 20, including both decoders and a negative control.")


def chain():
    w,p = [F(1,3)]*3, [F(1,3),F(3,7)]
    for r, target_c, target_u, vc, rc in (
        (3,F(7,9),F(10,9),'0.0124902','0.0376558'),
        (2,F(73,81),F(76,81),'0.00190378','0.00102608'),
        (5,F(6427,6561),F(6454,6561),'0.0000390367','0.00000302598')
    ):
        a, b = max(p), transition(w,p)[0][0]
        c = next(F(j,3**m) for m in range(2,10) for j in range(1,3**m,2)
                 if a < F(j,3**m)**r < b)
        assert c == target_c
        for k in range(1,14):
            u = c + F(1,3**k)
            x,y,_,_ = split(w,p,r,c,u)
            A = transition(x,y)
            if min(map(min,A)) > 0:
                break
        assert u == target_u
        w,p,_,_ = verify_link(w,p,r,c,u)
        for observed, shown in [(min(map(min,A[1:])),vc), (min(A[0]),rc)]:
            assert abs(observed-F(shown)) < F(1,2*10**len(shown.split('.')[1]))
        n = len(p)
        assert max(w[1:]) <= F(7,n)
        assert all(A[j][j] < w[j] for j in range(1,n+1))
        assert (1-A[0][0])*n < 2
    print("IV chain: first successful odd numerators and split perturbations, exact column identities through 60.")


def denominators():
    # Scan each feasible integer column directly. Permuting the designated
    # diagonal gives the other columns, which have independent choices.
    total = 0
    outside = set()
    for Q in (7,49):
        a = (Q-1)//3
        for k in range(1,7):
            M = 2**k
            minima = {}
            for q in range(1,Q+1,2):
                allowed = []
                for x in range(q+1):
                    for y in range(q+1-x):
                        z = q-x-y
                        delta = Q*x-q*a, Q*y-q*a, Q*z-q*(a+1)
                        if any(t%M for t in delta):
                            continue
                        tv = F(sum(map(abs,delta)),2*q*Q)
                        if tv <= F(2,3*Q):
                            allowed.append((tv,x,y))
                        if Q == 7 and M == 2 and tv <= F(8,35):
                            outside.add((q,tv,x,y))
                            assert q >= 5
                            if q == 5:
                                assert (x,y) == (2,2)
                if (q-Q)%(3*M) == 0 and 2*q >= Q:
                    b = (q-1)//3
                    assert allowed == [(F(2*(Q-q),3*q*Q),b,b)]
                    minima[q] = allowed[0][0]
                else:
                    assert not allowed
                total += 1
            if Q == 49:
                assert min(minima) == (25 if k <= 3 else 49)
    assert min(outside) == (5,F(8,35),2,2)
    print(f"IV effective tables: all integer columns for {total} target, depth and denominator triples.")


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Assertions must be enabled.")
    quotient_allowance()
    windows()
    detectors()
    gauge()
    counts()
    overlapping_masks()
    branch()
    chain()
    denominators()
