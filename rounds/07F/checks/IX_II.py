#!/usr/bin/env python3
"""Independent finite control tests for IX and II. Run with Python 3.10+."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, gcd, prod


def residue(u, m):
    assert u.denominator % 2
    return u.numerator * pow(u.denominator, -1, m) % m


def sampling_cutoff():
    """Pool the all-equal cases, then find a one-sided decision cutoff on each row."""
    for m, reference in [(305,66648730),(306,66674403)]:
        t, u = [1], [1]
        count_t = count_u = 0
        for r in range(m+1):
            # r non-all-equal samples. On i of them all three symbols are distinct.
            # T/U for fixed r decreases with i by 324/342 = 18/19.
            l = m-r
            odds = 342**r * 387**l
            base = 343**m
            last = -1
            while last < r and odds > base:
                last += 1
                if last < r:
                    assert odds % 19 == 0
                    odds = odds//19*18
            assert odds != base
            count_t += comb(m,r) * 43**l * sum(t[:last+1])
            count_u += comb(m,r) * sum(u[:last+1])
            assert sum(t) == 300**r and sum(u) == 8**r
            t = [228*a + 72*b for a,b in zip(t+[0],[0]+t)]
            u = [6*a + 2*b for a,b in zip(u+[0],[0]+u)]
        success = (1 + F(count_t,343**m) - F(count_u,9**m))/2
        assert reference < 10**8 * success < reference+1
        assert (success > F(2,3)) == (m == 306)
    print("II. Independent likelihood cutoffs bracket 2/3 between sample sizes 305 and 306.")


def boxes():
    """Pack each of the two residue digits into a 27-bit word."""
    triples = list(product(range(3), repeat=3))
    rows = [v for v in product(range(4), repeat=3) if sum(v) % 4 == 1]

    def bits(values, digit):
        return sum(((val >> digit) & 1) << i for i, val in enumerate(values))

    # Directly sum the three integer numerators of the one-step law 3T.
    target = [
        (3 * sum(prod(2 + (c == x) for x in obs) for c in range(3))) % 4
        for obs in triples
    ]
    assert target == [{1: 1, 2: 2, 3: 0}[len(set(t))] for t in triples]
    for same, reference in [(False, (8, 14)), (True, (9, 15))]:
        factors = ((v, v, v) for v in rows) if same else product(rows, repeat=3)
        tables = [[a[i]*b[j]*c[l] % 4 for i,j,l in triples] for a,b,c in factors]
        parity = {bits(row, 0) for row in tables}
        assert len(parity) == (4 if same else 64)
        result = []
        for a in [1, 3]:
            best = 27
            # A weight of two toggles precisely the high digit on its parity box.
            changes = parity if a == 1 else {0}
            for table in tables:
                remainder = [(t - a*u) % 4 for t,u in zip(target, table)]
                low, high = (bits(remainder, digit) for digit in range(2))
                best = min(best, min((low | (high ^ box)).bit_count() for box in changes))
            result.append(best)
        assert tuple(result) == reference
    print("II. Modulo four, scaled odd weights 1 and 3 give minima 8,14. Identical arms give 9,15.")


def entropy_floor():
    """Check the equality laws against every ordered output cell."""
    cells = 0
    for n, k, L in [(1,1,1),(1,3,2),(2,1,1),(2,2,2),(2,4,2)]:
        N, m, t = 3**n, 2**k, 7**L
        assert t % m == 1
        q = 1 + m * ((2*n * (27*t**3)**n)//m + 1)
        H = N + m
        numerators = (H-N+1,) + (1,)*(N-1)
        assert sum(numerators) == H
        assert all(F(w, H).denominator <= H for w in numerators)
        assert all((w*N-H) % m == 0 for w in numerators)
        # Exact entropy on the common grid can be compared by integer products.
        # These are the compositions with N active labels and denominator H.
        if H <= 13:
            best = prod(w**w for w in numerators)
            for dividers in combinations(range(1,H), N-1):
                marks = (0,) + dividers + (H,)
                assert prod((b-a)**(b-a) for a,b in zip(marks,marks[1:])) <= best
        centers = list(product(range(3), repeat=n))
        target_den, candidate_den = N*(3*t)**(3*n), H*(3*q)**(3*n)
        total = target = error = baseline = 0
        for row in product(range(3), repeat=3*n):
            cells += 1
            # Each matching trit contributes q+2 to the numerator, else q-1.
            hits = [sum(x == y for x,y in zip(row, center*3)) for center in centers]
            def numerator(base, weights):
                return sum(w*(base+2)**h*(base-1)**(3*n-h) for w,h in zip(weights,hits))
            a = numerator(q, numerators)
            b = numerator(t, [1]*N)
            total += a
            target += b
            diff = b*candidate_den-a*target_den
            assert diff % m == 0
            assert diff*(b*27**n-target_den) > 0
            baseline += abs(b*27**n-target_den)
            error += abs(diff)
        assert total == candidate_den and target == target_den
        assert error*27**n < baseline*candidate_den
    print("II. Five entropy witnesses pass all", cells, "cell comparisons with strict endpoint improvement.")


def binary_query():
    """Enumerate the two-message partitions, optimizing each site in each cell."""
    masks = range(16)
    for normalized, expected in [(False,(128,32,24)), (True,(1920,588,418))]:
        weights = []
        for x in masks:
            count = x.bit_count()
            scale = 120//(4+2*count) if normalized else 1
            row = [scale*(1+2*((x >> i) & 1)) for i in range(4)]
            weights.append(row)
        z = sum(sum(row) for row in weights)
        # Store w0-w1 for each site. The absolute value selects the better decision.
        signs = [[w*(1-2*((x >> i) & 1)) for i,w in enumerate(row)]
                 for x,row in enumerate(weights)]
        full = list(map(sum, zip(*signs)))
        null = (z-sum(map(abs,full)))//2
        # Name the side with mask zero the first cell. Walk the other masks in Gray order.
        partial = [0]*4
        current = best = 0
        for j in range(1<<15):
            next_mask = j ^ (j>>1)
            if j:
                change = current ^ next_mask
                key = change.bit_length()
                direction = 1 if change & next_mask else -1
                for i,w in enumerate(signs[key]):
                    partial[i] += direction*w
            current = next_mask
            best = max(best,sum(abs(u)+abs(v-u) for u,v in zip(partial,full)))
        assert (z-best) % 2 == 0
        assert (z,null,(z-best)//2) == expected
        def cost(x,y):
            return sum(w for i,w in enumerate(weights[x]) if ((x^y) >> i) & 1)
        assert sum(min(cost(x,3),cost(x,15)) for x in masks) == (z-best)//2
    even = [x for x in masks if not x.bit_count()%2]
    for x in even:
        # The sampled histories of this one forest realize every binary answer mask.
        choices = [((0,1,1) if (x>>i) & 1 else (0,0,1)) for i in range(4)]
        support = {sum(v << i for i,v in enumerate(h)) for h in product(*choices)}
        assert support == set(masks)
    def cost2(book):
        return sum(min((x^y).bit_count() for y in book) for x in even)
    assert min(map(cost2,combinations(masks,2))) == 8
    assert min(map(cost2,combinations(even,2))) == 12
    print("IX. 65,536 partitions, losses (0,1 bits) = (1/4,3/16) and (49/160,209/960).")
    print("IX. Even-mask restriction changes the one-bit minimum from 8/32 to 12/32.")


def optimal_multiplier(r):
    """Smallest reduced denominator by enumerating odd numerators in (-b,b)."""
    m = 2**r
    for b in range(1, m+2, 2):
        for a in range(-b+2, b, 2):
            if gcd(a,b) == 1 and (a-3*b) % m == 0:
                assert b == (3 if r <= 3 else 1 + 2**(r-2))
                return F(a,b)
    raise AssertionError("missing admissible multiplier")


def height_devices():
    """No asymptotic claims from truncation. Verify rational constructions at finite sizes."""
    choices = {r: optimal_multiplier(r) for r in range(1,13)}
    checked = 0
    for k in range(4,13):
        m = 1 << k
        q = 1 + m * 4096
        alpha = choices[k-1]
        theta = choices[k-3]
        # One implementation has leaf index n=1. The comb recurrence starts at j=0.
        count = [F(3,q), F(q+8,q)]
        for n in range(1,129):
            if n > 2:
                count.append(count[-2] + F(24,q)*theta**(n-3))
            z = count[n-1]
            assert residue(z,m) == pow(3,n,m)
            assert abs(z-int(n%2 == 0)) < F(1,16)
            # The geometric correction is also evaluated as a sum of differences.
            if n == 1:
                u = F(3)
            else:
                u += 2*alpha**(n-1)
            assert u == 1 + 2*(alpha**n-1)/(alpha-1)
            for target in (0,1):
                score = ((q-1)*target+u)/q
                assert abs(score-target) < F(1,16)
                assert residue(score,m) == pow(3,n,m)
                # If alpha has odd denominator b, the leading term retains b^(n-1).
                assert score.denominator % alpha.denominator**(n-1) == 0
                checked += 1
    print("IX. Reduced multiplier minima checked through r=12. Structural scores checked:",checked)


def coupled_siblings():
    """Exercise both directions of the sibling argument, and a finite-horizon near miss.

    States are (unit, depth sign, correction). A_v is diag(1,-1,a).
    Each one-way coupling is nonzero on some right sibling. Turning on both
    makes a two-sibling operation induce a nonidentity map on the persistent plane.
    """
    tested = 0
    for k in range(4,9):
        m = 1 << k
        q = 1+4096*m
        small = F(m,q)
        a = optimal_multiplier(k)
        v = (F(1),F(1),F(1))
        for upward,downward in ((small,0),(0,small),(small,small)):
            def fork(x,y):
                c,s,t = x
                d,_,u = y
                return c*d, -s*d+upward*t*(u-d), a*t*u+downward*c*(u-d)
            def score(x):
                c,s,t = x
                return ((q-1)*(c+s)/2+3*t)/q
            def project(x):
                return x[0],x[1],F(0)
            levels = {1:[(v,1)]}
            for n in range(2,8):
                levels[n] = [(fork(x,y),1-h)
                             for i in range(1,n)
                             for x,h in levels[i] for y,_ in levels[n-i]]
            assert [len(rows) for rows in levels.values()] == [1,1,2,5,14,42,132]
            for n,rows in levels.items():
                for x,h in rows:
                    tested += 1
                    assert fork(x,v) == (x[0],-x[1],a*x[2])
                    s = score(x)
                    assert abs(s-h) < F(1,16)
                    assert residue(s,m) == pow(3,n,m)
            y = fork(v,v)
            projected = project(fork(fork(project(v),y),y))
            shear = upward*downward*(a-1)**2
            assert projected == (F(1),1+shear,F(0))
            if not downward:
                # Case one. The two siblings change only the input from the decaying line.
                x = v
                for j in range(12):
                    delta = score(fork(x,y))-score(fork(x,v))
                    if not j:
                        start = delta
                    assert delta == start*a**j
                    assert residue(delta,m) == 18*pow(3,j,m) % m
                    x = fork(x,v)
            elif not upward:
                # Case two. The opposite comb has its own scalar, generally different from a.
                x = y
                for j in range(12):
                    z = fork(v,x)
                    delta = score(z)-score(x)
                    if not j:
                        start = delta
                    assert delta == start*(a+downward)**j
                    assert residue(delta,m) == 18*pow(3,j,m) % m
                    x = z
            else:
                # All compact tests passed. Repeated projected contexts would violate
                # uniformity, since the exact projected sign grows by shear at each step.
                assert shear > 0
                repeats = 1//shear + 1
                assert score((F(1),1+repeats*shear,F(0))) > 1 + F(1,16)
    print("IX. Both directions of the sibling coupling and mixed finite-horizon control:",tested,"trees.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable exact assertions.")
    sampling_cutoff()
    boxes()
    entropy_floor()
    binary_query()
    height_devices()
    coupled_siblings()
