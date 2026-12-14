"""Independent finite checks for the four mathematical appendices of Paper V.

Use Python 3.10+. No imports from other project code. The two coefficient
calculations share only the labels, the observable sector and the formal
variable. All channel checks are in exact rational or residue arithmetic.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, permutations, product
from math import factorial, prod

MODES = tuple((x, y, (-x-y) % 3) for x, y in product(range(3), repeat=2))
REPS = ((0, 0, 0), (0, 1, 2), (1, 1, 1))
EDGES = tuple(combinations(range(4), 2))
ZERO = REPS[0]
T = F(1, 49)


def wt(xs):
    return sum(x != 0 for x in xs)


def nu(q):
    if not q:
        return float("inf")
    k, d = q.numerator, q.denominator
    return (k & -k).bit_length() - (d & -d).bit_length()


def value(poly):
    return sum(c*T**j for j,c in poly.items())


def rows(a, b, c):
    return tuple(tuple(x % 3 for x in t) for t in (
        (a, b, -a-b), (-a, c, a-c), (-b, -c, b+c), (a+b, c-a, -b-c)))


def cycle_data(perms):
    # Index a positive vertex at u by its integer. The negative
    # vertex v has positive neighbour perms[i][v] in colour i.
    n = len(perms[0])
    ids, cycles = {}, []
    for i,j in EDGES:
        nxt = dict(zip(perms[i], perms[j]))
        for u in range(n):
            if (i,j,u) in ids:
                continue
            visited = []
            while (i,j,u) not in ids:
                ids[i,j,u] = len(cycles)
                visited.append(u)
                u = nxt[u]
            cycles.append((i,j,tuple(visited)))
    mat = []
    for u in range(n):
        for i in range(4):
            row = [0]*len(cycles)
            for j in range(4):
                if i != j:
                    row[ids[min(i,j), max(i,j), u]] = 1 if i<j else -1
            mat.append(row)
    boundary = [ids[0,j,0] for j in range(1,4)]
    return cycles, mat, boundary


def fiber(perms):
    cycles, mat, boundary = cycle_data(perms)
    d = len(cycles)
    # Three formal right-hand sides, one per external component.
    mat = [r+[0,0,0] for r in mat]
    for t,b in enumerate(boundary):
        row = [0]*(d+3)
        row[b] = row[d+t] = 1
        mat.append(row)
    piv = []
    for j in range(d):
        i = len(piv)
        pos = next((q for q in range(i,len(mat)) if mat[q][j] % 3), None)
        if pos is None:
            continue
        mat[i], mat[pos] = mat[pos], mat[i]
        unit = mat[i][j]
        mat[i] = [unit*x % 3 for x in mat[i]]
        for l,row in enumerate(mat):
            if l != i and row[j] % 3:
                mat[l] = [(x-row[j]*y) % 3 for x,y in zip(row,mat[i])]
        piv.append(j)
    assert all(r[-1] % 3 == r[-2] % 3 == r[-3] % 3 for r in mat[len(piv):])
    free = [j for j in range(d) if j not in piv]
    directions = []
    for c in product(range(3),repeat=len(free)):
        x = [0]*d
        for j,t in zip(free,c):
            x[j] = t
        for j,r in zip(piv,mat):
            x[j] = -sum(t*r[a] for a,t in zip(free,c)) % 3
        directions.append(x)

    def at(k):
        assert k in MODES
        part = [0]*d
        for j,r in zip(piv,mat):
            part[j] = sum(a*b for a,b in zip(r[d:], k)) % 3
        for v in directions:
            y = tuple((a+b)%3 for a,b in zip(part,v))
            yield y, sum(len(face[2]) for a,face in zip(y,cycles) if a)

    return cycles, len(free), at


def transitive(perms):
    orbit = {0}
    for _ in range(len(perms[0])):
        orbit |= {s[i] for s in perms for i in orbit}
    return len(orbit) == len(perms[0])


def rooted(n):
    # Simultaneous relabelling fixing the root, choose minimal triple.
    p = tuple(permutations(range(n)))
    rels = [s for s in p if s[0] == 0]
    reindex = {}
    for s in rels:
        inv = [s.index(i) for i in range(n)]
        for a in p:
            reindex[s,a] = tuple(s[a[i]] for i in inv)
    for triple in product(p, repeat=3):
        if not transitive(triple):
            continue
        orbit = {tuple(reindex[r,a] for a in triple) for r in rels}
        assert len(orbit) == factorial(n-1)
        if triple == min(orbit):
            yield (p[0],) + triple


def diagrams(n):
    hist = Counter()
    lam = {k:Counter() for k in REPS}
    for ps in rooted(n):
        cycles, b, at = fiber(ps)
        hist[len(cycles)-3, b] += 1
        for k in REPS:
            lam[k].update(j for _,j in at(k))
    assert len({sum(a.values()) for a in lam.values()}) == 1
    return hist, lam


def occupations(n):
    # Build a list of monomials by direct constraint enumeration.
    # Each monomial has one slot j in [9i,9i+8] for each colour i.
    terms = []
    for labels in product(range(3),repeat=6):
        m = [[0]*4 for _ in range(4)]
        for (i,j),v in zip(EDGES,labels):
            m[i][j], m[j][i] = v, (-v)%3
        if all(sum(row)%3 == 0 for row in m):
            terms.append(tuple(9*i+MODES.index(tuple(row[:i]+row[i+1:]))
                               for i,row in enumerate(m)))
    assert len(terms) == len(set(terms)) == 27
    # Accumulate holomorphic multiplicities by multiset.
    coeff = Counter()
    fac = [factorial(i) for i in range(n+1)]
    for multiset in combinations_with_replacement(terms,n):
        slots = tuple(sorted(k for term in multiset for k in term))
        coeff[slots] += fac[n] // prod(fac[q] for q in Counter(multiset).values())
    assert sum(coeff.values()) == 27**n
    unmarked, marked = Counter(), {k:Counter() for k in REPS}
    for slots, multiplicity in coeff.items():
        occ = Counter(slots)
        d = sum(wt(MODES[v % 9]) for v in slots)
        assert d % 2 == 0
        c = multiplicity**2 * prod(fac[q] for q in occ.values())
        unmarked[d//2] += c
        for k in REPS:
            marked[k][d//2] += c*(1+occ[MODES.index(k)])
    for poly in [unmarked, *marked.values()]:
        for deg,c in poly.items():
            poly[deg] = F(c, fac[n]**2)
    return len(coeff), unmarked, marked


def coefficients():
    vacuum, conn = [], []
    for n in range(5):
        count, vac, cur = occupations(n)
        vacuum.append(vac)
        for m in range(n):
            for k in REPS:
                for a,u in conn[m][k].items():
                    for b,v in vacuum[n-m].items():
                        cur[k][a+b] -= u*v
        for k in REPS:
            assert all(j >= 0 and j.denominator == 1 for j in cur[k].values())
            cur[k] = Counter({a:int(x) for a,x in cur[k].items() if x})
        conn.append(cur)
        if n:
            hist, lam = diagrams(n)
            assert lam == cur
            vals = [value(cur[k]) for k in REPS]
            depths = [nu(v/vals[0]-1) for v in vals[1:]]
            obs = count, sum(hist.values()), sum(cur[ZERO].values()), depths
            expected = [(27,1,3,[5,4]),(378,7,45,[9,7]),
                        (3654,97,1035,[5,4]),(27405,2143,30741,[5,4])]
            assert obs == expected[n-1]
            assert sum(3**b*num for (f,b),num in hist.items()) == obs[2]
            assert all(max(v) <= 5*n for v in cur.values())
            print(f"Order {n}: occupations, rooted types, zero assignments, depths =", obs)
            if n == 4:
                assert hist[9,1] == hist[9,2] == 228
    return conn


def quotient_tensor():
    # Every input edge assignment contributes one unit before the four averages.
    counts = Counter()
    for edge in product(range(3),repeat=6):
        data = dict(zip(EDGES,edge))
        key = []
        for i in range(4):
            a,b,c = [data[min(i,j),max(i,j)] for j in range(4) if i != j]
            key.append(((a-c)%3,(b-c)%3))
        counts[tuple(key)] += 1
    assert len(counts) == 243 and set(counts.values()) == {3}
    return counts


def extension_mult(x,y):
    a,b = x
    c,d = y
    return a*c-b*d, a*d+b*c-b*d


def linear_pair(r,x,y):
    # Coefficients of products at 1, omega, omega^2.
    a,b = x
    c,d = y
    return (-b*d, -(a-b)*(c-d), -a*c)[r]


def vertex():
    labels = tuple(product(range(3),repeat=2))
    coeff = [(1,0), (0,1), (-1,-1)]
    counts = quotient_tensor()
    acc = Counter({x:1 for x in product(labels,repeat=4)})
    num = 1
    for a,b,c in product(range(3),repeat=3):
        if (a,b,c) >= ((-a)%3,(-b)%3,(-c)%3):
            continue
        flow = rows(a,b,c)
        active = [i for i,row in enumerate(flow) if row!=ZERO]
        idx = [tuple(coeff[(x*u+y*v)%3] for x,y in labels) for u,v,w in flow]
        table = {}
        for key in product(range(9),repeat=len(active)):
            xyz = [idx[i][j] for i,j in zip(active,key)]
            prod0 = (1,0)
            for xy in xyz:
                prod0 = extension_mult(prod0,xy)
            if len(xyz) == 3:
                x,y,z = xyz
                powers = [extension_mult(a,z) for a in coeff]
                val = sum(linear_pair(r,x,y)*(2*t-u)
                          for r,(t,u) in enumerate(powers))
            else:
                x,y,z,w = xyz
                x = extension_mult((2,1),x)
                val = sum(coeff[(r+s)%3][0]*linear_pair(r,x,y)*linear_pair(s,z,w)
                          for r,s in product(range(3),repeat=2) if (r+s)%3 != 1)
            assert val == 2*prod0[0]-prod0[1]
            table[key] = val
        num += 3 if len(active) == 3 else 6
        for key in product(range(9),repeat=4):
            acc[tuple(labels[j] for j in key)] += table[tuple(key[i] for i in active)]
    assert num == 67
    assert all(acc[p] == 9*counts[p] for p in acc)
    assert len(acc) == 9**4
    print("Vertex: 243 support entries. Integer 67-term certificate matched all 6,561 labels.")


def line_six():
    ps = (tuple(range(6)), (3,2,1,0,5,4), (0,3,4,2,1,5), (4,2,1,5,0,3))
    cy,d,at = fiber(ps)
    assert transitive(ps) and d == 3 and len(cy) == 17
    chosen = [i for i,c in enumerate(cy) if c[0] == 0 and 5 in c[2]]
    vals = {}
    for k in MODES:
        terms = Counter()
        for y,j in at(k):
            line = tuple(y[i] for i in chosen)
            terms[j,wt(line)] += 1
        direct = Counter()
        u,v,_ = k
        for a,j,x in product(range(3), repeat=3):
            b,d1,y = (u+v-j)%3, (-j-v)%3, (x+v-j)%3
            arrays = [rows(*r) for r in zip((u,a,a,u,b,b),(v,j,j,j,j,d1),(x,y,x,x,y,y))]
            for i in range(6):
                four = tuple(arrays[p[i]][c] for c,p in enumerate(ps))
                assert four == rows(four[0][0],four[0][1],four[1][1])
            length = sum(wt(r) for t in arrays for r in t)
            direct[length//2,wt(arrays[5][0])] += 1
        assert direct == terms
        out = Counter()
        for (j,r),m in terms.items():
            out[r] += m*T**j
        assert set(out) == ({0,3} if u==v else {2})
        vals[k] = out
    def residue(q):
        return q.numerator * pow(q.denominator,-1,128) % 128
    data = [residue(vals[k][r]) for k in [ZERO,REPS[2]] for r in (0,3)]
    assert data == [73,50,25,18]
    for m in range(2,66):
        y = F(1,7**(m-1))
        h = nu(y-1)
        before = {k:sum(tab.values()) for k,tab in vals.items()}
        after = {k:sum(v*y**j for j,v in tab.items()) for k,tab in vals.items()}
        raw = min(nu(after[k]-before[k]) for k in MODES)
        norm = min(nu(after[k]/after[ZERO]-before[k]/before[ZERO]) for k in MODES)
        assert raw == h+1 and norm == (2*h if h < 5 else 11 if h == 5 else h+5)
    print("Order six: 17 closed-up faces, fiber dimension 3. A,B,A',B' modulo 128:", data)
    print("Two independent parametrizations and 64 raw and normalized precision checks agree.")
H = tuple(product(range(3),repeat=2))


def add(a,b):
    return ((a[0]+b[0])%3, (a[1]+b[1])%3)


def scale(m,b):
    return ((m*b[0])%3,(m*b[1])%3)


def dot(a,b):
    return (a[0]*b[0]+a[1]*b[1])%3


def convolution(p,q):
    r = Counter()
    for a,f in p.items():
        for b,g in q.items():
            r[add(a,b)] += f*g
    return r


def uniform(k):
    return Counter({x:F(1,len(k)) for x in k})


def distance(p,q):
    return sum(abs(p[x]-q[x]) for x in H)


def positions():
    p = Counter()
    for x in product(range(3),repeat=3):
        p[(x[0]-x[2])%3,(x[1]-x[2])%3] += F(3**(3-wt(x))*2**wt(x),343)
    assert sorted(p.values()) == [F(i,343) for i in [36]*2+[38]*6+[43]]
    return p


def channels():
    lines = {frozenset(scale(c,v) for c in range(3)) for v in H[1:]}
    subs = [frozenset(H[:1]),*sorted(lines,key=lambda s:sorted(s)),frozenset(H)]
    devices = []
    for sub in subs:
        cover = set()
        for x in H:
            if x in cover:
                continue
            coset = {add(x,t) for t in sub}
            cover |= coset
            devices.append((sub,x,uniform(coset)))
    assert len(devices) == 22
    assert sum(x in sub for sub,x,_ in devices) == 6
    p = positions()
    p_m = Counter(p)
    laws = [q for sub,x,q in devices]
    alpha = F(4,5)
    q_base = Counter({b:(1-alpha)/9 for b in H})
    q_base[1,1] += alpha
    q_m = q_base
    for m in range(1,14):
        u,v = F(1,7**(2*m)),F(1,7**(3*m))
        for a in H:
            expect = [1+6*u+2*v, 1-v, 1-3*u+2*v][len(set((*a,0)))-1]/9
            assert p_m[a] == expect
            if a != H[0]:
                assert p_m[a] < p_m[H[0]]
        assert distance(p_m,p) == 2*(p[H[0]]-p_m[H[0]])
        assert distance(q_m, uniform(H)) == F(16,9)*alpha**m
        if m > 1:
            assert min(nu(q_m[a]-q_base[a]) for a in H) == 2
        for law,(sub,x,q) in zip(laws,devices):
            assert law == uniform({add(scale(m,x),t) for t in sub})
            retained = Counter()
            for label,freq in q.items():
                retained[scale(m,label)] += freq
            assert distance(law,retained) == (0 if m%3 else 2*(1-F(1,len(sub))))
        for a,b in combinations(laws,2):
            assert distance(a,b) == 2*(1-F(len(set(a)&set(b)),max(len(a),len(b))))
        p_m = convolution(p_m,p)
        q_m = convolution(q_m,q_base)
        laws = [convolution(law,d[2]) for law,d in zip(laws,devices)]
    print("Channels: 22 cosets, all 231 pairs at each depth 1 to 13.",
          "Position, reset and coherence checks passed.")


def orientations():
    # Compute each event by actual convolution after relabelling one segment.
    matrices = [(a,b,c,d) for a,b,c,d in product(range(3),repeat=4) if (a*d-b*c)%3]
    reps = [(1,0),(0,1),(1,2),(1,1)]
    columns = positions()
    models = {}
    for a,b,c,d in matrices:
        pm = Counter({((a*x+b*y)%3,(c*x+d*y)%3):f for (x,y),f in columns.items()})
        freq = [1-3*sum(f for y,f in pm.items() if dot(v,y)==1) for v in reps]
        k = freq.index(F(1,343))
        assert freq == [F(1,343 if i==k else 49) for i in range(4)]
        if k in models:
            assert pm == models[k]
        models[k] = pm
    assert len(matrices) == 48 and len(models)==4
    cache = {(0,0,0,0):Counter({(0,0):1})}
    expected = {4:[1,8,32,35,35],6:[1,8,54,84,84],8:[1,8,63,162,165],
                12:[1,8,64,350,455],16:[1,8,64,477,966]}
    for q in range(1,17):
        current = {}
        for t,pm in cache.items():
            for k in range(4):
                u = tuple(j+int(i==k) for i,j in enumerate(t))
                if u not in current:
                    current[u] = convolution(pm,models[k])
        cache = current
        # The closest pair of counts and the full-law chi-square estimate.
        m, s = q // 2, (q - 1) // 2
        delta = F(2, 7**(2*q + s + 1))
        P = cache[m, q-m, 0, 0]
        Q = cache[s, q-s, 0, 0] if q%2 == 0 else cache[m+1, m, 0, 0]
        assert min(Q.values()) >= F(5, 49)
        assert max(abs(sum(P[y]-Q[y] for y in H if dot(v,y)==1))
                   for v in reps) == delta
        assert sum((P[y]-Q[y])**2/Q[y] for y in H) <= F(196, 5)*delta**2
        if q not in expected:
            continue
        data = {}
        for n,pm in cache.items():
            obs = tuple(1-3*sum(f for y,f in pm.items() if dot(v,y)==1) for v in reps)
            assert obs == tuple(F(1,7**(2*q+j)) for j in n)
            data[n] = tuple(x.numerator*pow(x.denominator,-1,128)%128 for x in obs)
        for k in range(1,8):
            period = 1 if k==1 else 2**max(1,k-3)
            readouts,classes = {},{}
            for n,obs in data.items():
                key = tuple(j%period for j in n)
                val = tuple(t%(2**k) for t in obs)
                assert readouts.setdefault(key,val)==val
                assert classes.setdefault(val,key)==key
            assert len(classes) == expected[q][0 if k==1 else max(1,k-3)]
    print("Frames: 48 label maps, four frequency lines and exact event counts at five lengths.")


def simultaneous():
    tests = 0
    for ps in rooted(2):
        cy,d,at = fiber(ps)
        # Actual lines ordered by the adjacent positive vertex, plus output.
        slots = []
        for u in range(2):
            for color in range(4):
                slots.append([i for i,(a,b,cyc) in enumerate(cy)
                              if color in (a,b) and u in cyc])
        slots.append(slots[0])
        assert all(len(s)==3 for s in slots)
        all_modes = {k:list(at(k)) for k in MODES}
        allvals = {k:sum(F(1,7**(2*j)) for y,j in terms) for k,terms in all_modes.items()}
        for i,j in combinations(range(9),2):
            for left,right in [(2,2),(2,3),(3,5),(3,3)]:
                h = min(nu(7**(m-1)-1) for m in (left,right))
                anchors = Counter()
                for row,m in [(slots[i],left),(slots[j],right)]:
                    if nu(7**(m-1)-1)!=h:
                        continue
                    for f in row:
                        if all(y[f]==0 for y,t in all_modes[ZERO]):
                            kernel=tuple(k for k,v in all_modes.items() if v[0][0][f]==0)
                            assert len(kernel)==3
                            anchors[kernel]+=1
                visible = any(v%2 for v in anchors.values())
                new = {}
                for k,values in all_modes.items():
                    new[k] = sum(F(1,7**(2*t+(left-1)*wt(y[f] for f in slots[i])+
                                            (right-1)*wt(y[f] for f in slots[j])))
                                 for y,t in values)
                raw = min(nu(new[k]-allvals[k]) for k in MODES)
                norm = min(nu(new[k]/new[ZERO]-allvals[k]/allvals[ZERO]) for k in MODES)
                assert min(raw,norm)>=h and (raw==h)==(norm==h)==visible
                if (i,j,left,right)==(0,8,2,2):
                    assert raw==norm==4
                tests+=1
    assert tests == 1008
    print("Simultaneous moves: 1,008 two-line tests of the first-digit criterion.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    vertex()
    coefficients()
    line_six()
    channels()
    orientations()
    simultaneous()
