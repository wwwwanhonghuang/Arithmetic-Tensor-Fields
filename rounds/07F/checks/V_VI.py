"""Independent finite challenges to Papers V and VI. No project imports or data."""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
from math import factorial, prod

X = list(product(range(3), repeat=3))
MODES = [x for x in X if sum(x) % 3 == 0]
REPS = ((0, 0, 0), (0, 1, 2), (1, 1, 1))
Z = F(1, 7)


def wt(x):
    return sum(i != 0 for i in x)


def nu(x):
    def v(y):
        return (y & -y).bit_length() - 1
    return v(x.numerator) - v(x.denominator) if x else float("inf")


def residue(x, modulus):
    return (x.numerator * pow(x.denominator, -1, modulus)) % modulus


def h(m):
    return 1 if m % 2 == 0 else 3 + nu(m - 1)


def local_tables():
    # Make every allowed four-row vertex directly from its six opposite-slot tests.
    pairs = list((i, j) for i in range(4) for j in range(i+1, 4))
    rows = {x: [] for x in MODES}
    for v in product(MODES, repeat=4):
        if all((v[i][j-1] + v[j][i]) % 3 == 0 for i, j in pairs):
            rows[v[0]].append(v)
    assert {len(r) for r in rows.values()} == {3}
    return rows


def order(n, rows):
    """Match positive and negative vertex tables independently at fixed color zero.

    For each assignment find every allowed permutation per color, then retain
    connected matchings. The n! choices originally available for closing color
    zero are gone. Fixing the cut leaves (n-1)! simultaneous relabelings.
    """
    perms = list(permutations(range(n)))
    by_class = {}
    for p in product(perms, repeat=3):
        comp = {0}
        for _ in range(n):
            comp.update({q[j] for j in comp for q in p})
        if len(comp) < n:
            continue
        # At n=3 a torus link has no coinciding partners of two positive colors.
        torus = n == 3 and all(len({q[j] for q in p}) == 3 for j in range(n))
        melon = n == 2 and sum(q[0] for q in p) % 2
        by_class[p] = 'torus' if torus else 'melon' if melon else 'other'
    weights = Counter(by_class.values())
    assert len(by_class) == [0, 1, 7, 97][n] * factorial(n-1)
    if n == 3:
        assert weights['torus'] == 2*6
    if n == 2:
        assert weights['melon'] == 4
    result = {}
    for k in REPS:
        hist = {key: Counter() for key in weights}
        for internal in product(MODES, repeat=n-1):
            choices = list(product(*(rows[q] for q in (k,)+internal)))
            for a in choices:
                exponent = wt(k) + sum(wt(r) for vertex in a for r in vertex)
                for b in choices:
                    matches = []
                    for c in (1, 2, 3):
                        compatible = [perm for perm in perms
                                      if all(a[j][c] == b[perm[j]][c] for j in range(n))]
                        if not compatible:
                            break
                        matches.append(compatible)
                    else:
                        for p in product(*matches):
                            if p in by_class:
                                hist[by_class[p]][exponent] += 1
        for poly in hist.values():
            for j, count in poly.items():
                assert j % 2 == wt(k) % 2 and count % factorial(n-1) == 0
                poly[j] //= factorial(n-1)
        assert sum(sum(d.values()) for d in hist.values()) == [0, 3, 45, 1035][n]
        result[k] = hist
    return result


def spectra(tables, keep, z=Z):
    return [sum(count * z**j for key, poly in tables[k].items() if keep(key)
                for j, count in poly.items()) for k in REPS]


def normalized(v):
    return [x/v[0] for x in v]


def precision(a, b):
    return min(nu(x-y) for x, y in zip(a, b))


def field():
    rows = local_tables()
    data = [order(n, rows) for n in (1, 2, 3)]
    # Compare whole polynomials before any substitution or reduction.
    order2 = [
        {0:7,6:10,12:16,14:6,16:6},
        {8:1,14:8,16:7,18:12,20:6,22:11},
        {19:6,21:6,23:33}]
    melonic = [
        {0:4,6:10,12:10,14:6,16:6},
        {8:1,14:5,16:7,18:9,20:6,22:8},
        {19:6,21:6,23:24}]
    degrees = (0,3,6,7,8,9,10,11,12,13,14,15)
    order3 = [
        (97,126,132,30,30,236,114,150,48,72,0,0),
        (0,7,22,7,5,118,95,156,169,159,100,197),
        (0,0,0,0,6,0,0,51,48,189,150,591)]
    torus = [{0:6,18:12},{20:6,26:6,32:6},{33:18}]
    for i,k in enumerate(REPS):
        assert data[1][k]['melon']==melonic[i]
        assert sum(data[1][k].values(),Counter())==order2[i]
        assert data[2][k]['torus']==torus[i]
        assert sum(data[2][k].values(),Counter())=={
            2*d+wt(k):a for d,a in zip(degrees,order3[i]) if a}
    bare = [F(1), Z**2, Z**3]
    full = [spectra(table, lambda _: True) for table in data]
    assert full[0] == [1+2*Z**6, Z**8+Z**10+Z**12, 3*Z**13]
    assert full[0][1]**3 > full[0][2]**2 * full[0][0]  # non-embeddable
    assert [precision(normalized(q), bare) for q in full] == [4, 7, 4]
    for z in [F(odd, 13) for odd in range(-29, 30, 2)]:
        test = spectra(data[0], lambda _: True, z)
        ideal = [F(1), z**2, z**3]
        assert precision(test, [3*x for x in ideal]) == nu(z*z-1)
        assert precision(normalized(test), ideal) == nu(z*z-1)
    melon = spectra(data[1], lambda key: key == 'melon')
    assert nu(melon[0]) == 2 and precision(normalized(melon), bare) == 3
    ordinary = spectra(data[2], lambda key: key != 'torus')
    assert [residue(x/Z**wt(k), 256) for x, k in zip(full[2], REPS)] == [107, 75, 59]
    assert [residue(x/Z**wt(k), 256) for x, k in zip(ordinary, REPS)] == [153, 185, 201]
    assert precision(normalized(ordinary), normalized(full[2])) == 6
    assert precision(normalized(ordinary), bare) == 4
    products = ([x**3 for x in bare],
                [x**2*y for x, y in zip(bare, normalized(full[0]))],
                normalized(full[1]))
    # Character sums at raw displacement 001 are 1, 0, -1.
    assert [(bare[2]-q[2])/27 for q in products] == [
        F(13072, 121060821), F(1230870204448, 11399088963393957),
        F(6895711684036480, 63861185905863525753)]
    assert [precision(q, bare) for q in products] == [4, 5, 7]
    print('V/VI: direct local table matching through order three, truncations and list witnesses')


def raw_paths():
    # Use integer counting paths until the last division. No diagonalization.
    n = [[sum(prod(2+((yi-xi-g) % 3 == 0) for xi, yi in zip(x, y))
              for g in range(3)) for x in X] for y in X]
    assert all(sum(col) == 1029 for col in zip(*n))
    v = [1]+[0]*26
    law = {}
    for m in range(1, 130):
        v = [sum(a*b for a, b in zip(row, v)) for row in n]
        assert sum(v) == 1029**m
        A, B, D = tuple(F(v[X.index(x)], 1029**m) for x in ((0,0,0),(0,0,1),(0,1,2)))
        assert [v.count(v[X.index(x)]) for x in ((0,0,0),(0,0,1),(0,1,2))] == [3,18,6]
        law[m] = A, B, D
        assert nu(A/(2*(A+B))) == -1
        if m == 1:
            a, b, d = law[m]
            continue
        assert (nu(A-a), nu(B-b), nu(D-d)) == (h(m)+1, h(m), h(m)+1+m%2)
        assert nu(B/(2*(A+B))-b/(2*(a+b))) == h(m)-1
    for d in range(1, 17):
        for m in range(2, 130//d):
            assert precision(law[m*d], law[d]) == nu(7**(d*(m-1))-1)
    # A hidden duration mixes whole matrices. Both one-step laws coincide.
    w1 = [F(x,17200) for x in (0,393,0,16807)]
    w2 = [F(x,17200) for x in (1,0,17199,0)]
    def mixture(w, j):
        return [sum(p*law[m*j][i] for m,p in enumerate(w,1)) for i in range(3)]
    assert mixture(w1,1) == mixture(w2,1)
    def signal(w, j):
        # f2 is one on three all-equal and six exactly-two-equal outcomes.
        a, b, _ = mixture(w, j)
        return (3*(3*a+6*b)-1)/2
    assert signal(w1,2)-signal(w2,2) == F(-1728,85025049949)
    assert signal(w1,1)**2 == signal(w2,1)**2 == F(1,10659117049)
    print('V/VI: 129 raw powers, retained intervals, conditioning and hidden durations')


def clock():
    # Build one joint step from four independent ternary increments, then count paths.
    step = Counter()
    for a,b,d,e in product(range(3),repeat=4):
        step[(a-d)%3,(b-d)%3,(1+a+b+d+e)%3] += prod(2+(j==0) for j in (a,b,d,e))
    assert sum(step.values()) == 7**4
    v = {(0,0,0): 1}
    for m in range(1, 98):
        new = Counter()
        for x,f in v.items():
            for y,g in step.items():
                new[tuple((a+b)%3 for a,b in zip(x,y))] += f*g
        v = new
        if m % 6 == 1:
            laws = [[v[a,b,c] for a,b in product(range(3), repeat=2)] for c in range(3)]
            q = [[F(x,sum(row)) for x in row] for row in laws]
            assert nu(q[0][0]) == nu(q[2][0]) == -4
            assert all(nu(x)>=0 for x in q[1])
            if m == 1:
                ref = q[1]
            else:
                assert precision(q[1], ref) == h(m)+2
    print('V: direct four-increment clock, all three phases at lengths 1, 7, ..., 97')


def duration_inverse():
    # Exact row reduction of the moment matrix. No Lagrange formula.
    for n in range(2, 14):
        m = [[F(1,49**(i*j)) for j in range(1,n+1)]
             + [F(i == j) for j in range(n)] for i in range(n)]
        for i in range(n):
            m[i] = [x/m[i][i] for x in m[i]]
            for j in range(n):
                if j != i:
                    m[j] = [x-m[j][i]*a for x,a in zip(m[j],m[i])]
        inv = [row[n:] for row in m]
        for i, row in enumerate(inv):
            g = 4*(n-1)+nu(factorial(i)*factorial(n-1-i))
            assert min(map(nu,row)) == nu(row[-1]) == -g
        if n <= 6:
            val = max(sum(map(abs,row)) for row in inv)
            target = [51.04,1.2511e5,1.4731e10,8.4921e16,2.3988e25][n-2]
            assert float(format(float(val), '.4g' if n == 2 else '.5g')) == target
    print('V methods: inverse row valuation costs through 13 durations and displayed real norms')


def lower_tail(p, n, k):
    # Sum the first k binomial cells with a common integer denominator.
    a, b = p.numerator, p.denominator - p.numerator
    term = b**n
    total = term
    for j in range(1, k):
        term, rem = divmod(term*(n-j+1)*a,j*b)
        assert rem == 0
        total += term
    return F(total, p.denominator**n)


def decisions():
    assert abs(1-lower_tail(F(1,3),8192,2814)-F(2631881,10**8)) < F(1,2*10**8)
    assert abs(lower_tail(F(35,99),8192,2814)-F(2784567,10**8)) < F(1,2*10**8)
    x = sum(F((3*(b==1)-1)**2*9*343, (81*33)**2*p)
            for p in [43]+[38]*6+[36]*2 for b in range(3) for _ in range(3))
    assert x == F(1193983,648600777)
    assert (1+x)**376 < 2 < (1+x)**377
    assert (1+x)**100-1 < (4*F(113,1000))**2
    print('V: exact binomial tails and chi-square bounds for two phase laws')


def weyl():
    # Hide two Fourier pairs in the omitted horizontal plane. Compute all
    # returns by composition of 81-label probability laws, with no transform.
    labels = list(product(range(3), repeat=4))
    ix = {w: i for i, w in enumerate(labels)}
    sub = [[ix[tuple((a-b)%3 for a,b in zip(w,v))] for v in labels] for w in labels]
    bits = 24
    mod = 1 << bits
    def conv(a, b):
        return [sum(y*b[i] for y,i in zip(a,row)) % mod for row in sub]
    def trace(t):
        return 3*(t%3 == 0)-1
    def record(mu):
        # For v=M u the displacement relative to this plane is b-Ma.
        reply = []
        for s,t in product(range(3), repeat=2):
            row = Counter()
            for mass,(a,b,c,d) in zip(mu, labels):
                key = ((a,b) if (s,t)==(0,0) else
                       ((c-s*a-t*b)%3, (d-t*a+s*b)%3))
                row[key] += mass
            reply.append(row)
        return reply
    base = [F(43 if a==b==0 else (36 if a+b==3 else 38), 343*9)
            for a,b,_,_ in labels]
    baseline = record(base)
    depths = (2,3,4,5,7,9,13,25,49,1572865)
    count = 0
    for T,B,C in product((1,3), (1,2,3), (1,2,5,9,None)):
        q = 65537
        y = (1 << C) if C is not None else 0
        mu = []
        for p,(_,_,c,d) in zip(base,labels):
            j = (T==3)-c
            x = (trace(j)+2*trace(j+1),5*trace(j),trace(j))[B-1]
            mu.append(p+F(x+y*trace(-d),81*q))
        assert min(mu)>0 and sum(mu)==1
        assert record(mu)==baseline
        law = [residue(a,mod) for a in mu]
        powers = [law]
        while 1 << len(powers) <= max(depths):
            powers.append(conv(powers[-1],powers[-1]))
        for m in depths:
            a = [1]+[0]*80
            for j,power in enumerate(powers):
                if (m>>j)&1:
                    a = conv(a,power)
            expected = (0 if (m-1)%T else
                        1 if m%2==0 else
                        min(C if C else bits,B+nu(m-1)))
            assert expected < bits and precision(a,law) == expected
            count += 1
    print(f'V: {count} direct Weyl returns, nine common commuting-basis records per law')


def inserted_lines():
    # Backtrack over positive vertex tables. A partial negative vertex is retained
    # only if its known rows extend to at least one of the 27 legal tables.
    local = local_tables()
    vertices = sum(local.values(), [])
    legal = {tuple(r if keep else None for r,keep in zip(v,mask))
             for v in vertices for mask in product((0,1),repeat=4)}
    def assignments(perms):
        n = len(perms[0])
        # Negative index i receives row c from the listed positive index.
        sources = list(zip(range(n), *perms))
        partial = [None]*n
        def go(j):
            if j == n:
                k = partial[0][0]
                yield k, wt(k)+sum(wt(x) for v in partial for x in v), partial[-1]
                return
            for v in vertices:
                partial[j] = v
                if all(tuple(partial[i][c] if partial[i] else None
                             for c,i in enumerate(row)) in legal
                       for row in sources if j in row):
                    yield from go(j+1)
                partial[j] = None
        return list(go(0))

    modulus = 1 << 24
    z = pow(7,-1,modulus)
    def table(rows, line, m):
        a = Counter()
        for k,degree,v in rows:
            a[k] += pow(z, degree+(m-1)*wt(v[line]), modulus)
        return [a[k] % modulus for k in MODES]
    def val(a, b):
        assert a[0]%2 and b[0]%2
        return min(nu((x*b[0]-y*a[0]) % modulus) for x,y in zip(a,b))

    group = list(permutations((0,1)))
    graphs = [assignments(perms) for perms in product(group,repeat=3)
              if any(p[0] for p in perms)]
    assert sorted(map(len,graphs)) == [27]*3+[81]*4
    old = [sum(col)%modulus for col in zip(*(table(g,0,1) for g in graphs))]
    for m in (4,7,17):
        families = [[table(g,i,m) for i in range(4)] for g in graphs]
        census = Counter()
        for choice in product(*families):
            new = [sum(col)%modulus for col in zip(*choice)]
            census[val(new,old)-h(m)] += 1
        assert census == {0:14336, 1:1568 if m%2 else 1616, 2:480 if m%2 else 432}
    six = assignments(((3,2,1,0,5,4), (0,3,4,2,1,5), (4,2,1,5,0,3)))
    assert Counter(k for k,_,_ in six) == {k:27 for k in MODES}
    assert Counter(v[0] for k,_,v in six if k==(0,0,0)) == {(j,j,j):9 for j in range(3)}
    old = table(six,0,1)
    for m in (2,3,4,5,7,9,13,17,33,65,129,257):
        new = table(six,0,m)
        assert precision(old,new) == h(m)+1
        expected = 2*h(m) if h(m)<5 else 11 if h(m)==5 else h(m)+5
        assert val(new,old) == expected
    print('V: 49,152 direct placements and an exceptional sixth-order line at 12 depths')


def signed_roots():
    # Sort positions (a,b) by level a+b, then by a. Contrasts in each
    # triple have coordinates x_1-mean and x_2-mean.
    H = [(a,(level-a)%3) for level in range(3) for a in range(3)]
    def coordinates(v):
        r = sum(v)/3
        return r,v[1]-r,v[2]-r
    def triple(r,a,b):
        return [r-a-b,r+a,r+b]
    def shift(v, m, factor):
        return [v[i-1] if i%m else factor*v[i+m-1] for i in range(len(v))]
    def step(v,m):
        means = []
        inner = []
        for i in (0,3,6):
            r,a,b = coordinates(v[i:i+3])
            means.append(r)
            inner.extend((a,b))
        outer,a,b = coordinates(means)
        inner = shift(inner,m,Z**2)
        if m%2:
            a,b = a*Z**(3//m),b*Z**(3//m)
        else:
            a,b = shift([a,b],2,Z**(6//m))
        result = []
        for j,r in enumerate(triple(outer,a,b)):
            result.extend(triple(r,inner[2*j],inner[2*j+1]))
        return result

    def target(x,y):
        a,b = [(u-v)%3 for u,v in zip(y,x)]
        return F(sum((2+(q==a))*(2+(q==b))*(2+(q==0)) for q in range(3)),343)
    signs = []
    for m in (1,2,3,6):
        negative = False
        for j,x in enumerate(H):
            v = [F(i==j) for i in range(9)]
            for _ in range(m):
                v = step(v,m)
                negative |= min(v)<0
                assert sum(v)==1 and all(a.denominator%2 for a in v)
            assert v == [target(x,y) for y in H]
        if negative:
            signs.append(m)
    assert signs == [2,3,6]
    print('V: exact linear roots m=1,2,3,6. Negative entries encountered at',signs)


def boundary_incidence():
    # Five disks on an oriented one-vertex presentation. Interior holonomies
    # s,t are averaged. Direct weights avoid the Fourier solution.
    rims = [[(u+s, v-s, t+u+v, t-u, t) for s,t in product(range(3),repeat=2)]
            for u,v in product(range(3),repeat=2)]
    def law(a):
        scale = [7**x for x in a]
        return [F(sum(prod(d-1+3*(r%3==0) for d,r in zip(scale,row))
                      for row in rows),9*prod(scale)) for rows in rims]
    def unit_mass(f):
        assert min(f)>0 and nu(sum(f))==0
        return [x/sum(f) for x in f]
    original = law((2,)*5)
    seen = Counter()
    for delta in product((-1,0,1,2),repeat=5):
        # L consists of entries (X,X,P,Q,-P-Q), and the exposed character
        # is (X+P-Q,X+P). Exactly the fourth coordinate is zero on H.
        costs = [nu(7**abs(d)-1) for d in (delta[0]+delta[1], *delta[2:])]
        depth = min(costs)
        moved = law([2+d for d in delta])
        raw = precision(moved,original)
        conditional = precision(unit_mass(moved),unit_mass(original))
        if depth == float('inf'):
            assert original==moved
            seen['exact'] += 1
        elif costs[2]==depth:
            assert raw == conditional == depth
            seen['visible'] += 1
        else:
            assert min(raw, conditional)>depth
            seen['masked'] += 1
    assert all(seen[key]>0 for key in ('exact','visible','masked'))
    print('V: 1,024 direct face comparisons',dict(seen))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions are required')
    field()
    raw_paths()
    clock()
    duration_inverse()
    decisions()
    weyl()
    inserted_lines()
    signed_roots()
    boundary_incidence()
