"""Positive cyclic refinements with fixed past levels. All acceptance tests are exact."""
from fractions import Fraction as F
from check_refinement import matrix, mul, power, identity, transition, validate, K


def deficit(w, p):
    return sum(x * (1-y) for x, y in zip(w[1:], p))


def allowed(w, p):
    n = len(p)
    return (0 < min(p) and max(p) + deficit(w, p) < 1 and
            all(w[1+(i+1) % n] > w[i+1]*p[i] for i in range(n)))


def transition_for(w, p):
    assert allowed(w, p) and len(w) == len(p)+1
    assert all(x.denominator % 2 for x in w+p)
    n = len(p)
    a = matrix([[p[j] if i == (j+1) % n else 0 for j in range(n)] for i in range(n)])
    return transition(a, w)


def choose_scale(w, p, r):
    # Search odd fractions between the two r-th roots.
    a, b = max(p), 1-deficit(w, p)
    assert 0 < a < b < 1
    q = 17
    while True:
        lo, hi = 0, (q+1)//2
        while hi > lo+1:
            mid = (lo+hi)//2
            if F(2*mid+1, q)**r <= a:
                lo = mid
            else:
                hi = mid
        y = F(2*lo+1, q)
        if y**r <= a:
            y += F(2, q)
        if a < y**r < b:
            return y
        q = q*2+1


def extend(w, p, r):
    c = choose_scale(w, p, r)
    n = len(p)
    p2 = [f for y in p for f in [c]*(r-1) + [y/c**(r-1)]]
    q = 17
    while True:
        # Even numerator, odd denominator. Strictly above c.
        u = F(2*(1+(q*c)//2), q)
        a = [u**j for j in range(r)]
        theta = [x/sum(a) for x in a]
        w2 = [w[0]] + [x*t for x in w[1:] for t in theta]
        if u < 1 and allowed(w2, p2):
            break
        q = q*2+1
    e = matrix([[1]+[0]*n] + [[0]+[theta[i % r]*(j == i//r) for j in range(n)]
                                for i in range(n*r)])
    l = matrix([[int(i == (j+r-1)//r) for j in range(n*r+1)] for i in range(n+1)])
    validate(e)
    validate(l)
    return w2, p2, e, l


def main():
    w, p = [F(1, 3)]*3, [F(1, 3), F(3, 7)]
    t = transition_for(w, p)
    enc = dec = identity(3)
    assert power(t, 2) == K
    levels = [(2, w, enc)]
    for r in [2, 3, 2]:
        w, p, e, l = extend(w, p, r)
        s = transition_for(w, p)
        assert mul(l, e) == identity(len(t))
        a = power(s, r)
        assert mul(a, e) == mul(e, t)
        assert mul(l, a) == mul(t, l)
        enc, dec = mul(e, enc), mul(dec, l)
        b = power(s, len(p))
        assert mul(b, enc) == mul(enc, K) and mul(dec, b) == mul(K, dec)
        assert mul(dec, enc) == identity(3)
        # Column norm lower bound, with the root removed by powering.
        norm = 2 * (1-min(s[j][j] for j in range(len(s))))
        assert 1 < norm <= 2 and (norm-1)**len(p) >= F(1, 7)
        print(f"Fixed past, resolution {len(p)}, {len(s)} states: both maps, positivity and norm passed.")
        n = len(p)
        # log 7 < 2. The looser rational bound avoids logarithmic rounding.
        delta = deficit(w, p)
        assert n*delta < 2 and n*max(w[1:]) <= 7
        levels = [(m, mass, mul(e, old)) for m, mass, old in levels]
        for m, mass, emb in levels:
            pushed = mul(s, emb)
            for j in range(m+1):
                dist = sum(abs(y[j]-x[j]) for x, y in zip(emb, pushed))
                if not j:
                    assert dist == 2*delta
                    continue
                segment = [i for i, row in enumerate(emb) if row[j]]
                assert segment == list(range((j-1)*(n//m)+1, j*(n//m)+1))
                assert all(emb[i][j] == w[i]/mass[j] for i in segment)
                overlap = sum(min(x[j], y[j]) for x, y in zip(emb, pushed))
                guarantee = sum(w[i]*p[i-1] for i in segment[:-1])/mass[j]
                assert overlap >= guarantee
                assert dist <= 2*(delta+F(7, n))/mass[j]
            for offset in (n//m, n//2, n-n//m):
                after = mul(power(s, offset), emb)
                for j in range(1, m+1):
                    stay = sum(y[j] for x, y in zip(emb, after) if x[j])
                    assert stay <= mass[j]
        levels.append((n, w, identity(n+1)))
        t = s


if __name__ == "__main__":
    main()
