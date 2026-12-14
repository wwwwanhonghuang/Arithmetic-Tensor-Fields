"""Independent finite checks for the colored GFT and wire refinement note.

Run with Python 3.10+ and the standard library, with assertions enabled.
"""
from fractions import Fraction as Q
from itertools import permutations, product, combinations
from math import factorial, comb
from collections import Counter

G = range(3)
TRIPLES = list(product(G, repeat=3))
ZERO = (0, 0, 0)
MOMENTA = [k for k in TRIPLES if sum(k) % 3 == 0]
PAIR = list(combinations(range(4), 2))
TEST = [ZERO, (0, 1, 2), (1, 1, 1)]


def mod(a, modulus):
    return a.numerator * pow(a.denominator, -1, modulus) % modulus


def kernel(x, y, m=1):
    # Three independent K^m kernels and a common translation average.
    u = 7**m
    diag, other = u + 2, u - 1
    total = 0
    for h in G:
        term = 1
        for i in G:
            term *= diag if (y[i]-x[i]-h) % 3 == 0 else other
        total += term
    return Q(total, 3*(3*u)**3)


def direct_first_order():
    # Work with integer numerators in the original 27-component label basis.
    den = 3*7**3
    c = {}
    for x, y in product(TRIPLES, repeat=2):
        a = den*kernel(x, y)
        assert a.denominator == 1
        c[x, y] = a.numerator
    # (01,02,03) on each vertex are A and B, (12,13,23) are u and v.
    # First amputate the two external lines. Translation invariance lets
    # us tabulate the middle kernel at A=0 and B=d.
    s = {}
    for d in TRIPLES:
        s[d] = sum(c[(0, a, b), (d[0], e, f)]
                   * c[(0, a, r), (d[1], e, t)]
                   * c[(0, b, r), (d[2], f, t)]
                   for a, b, r, e, f, t in product(G, repeat=6))
    return {y: Q(sum(c[ZERO, A]*c[B, y]*s[tuple((b-a) % 3 for a, b in zip(A, B))]
                     for A, B in product(TRIPLES, repeat=2)), den**5)
            for y in TRIPLES}


def graphs(n):
    # Vertex zero on each side meets one fixed external leg. Color 0 is
    # the identity on the remaining vertices. Simultaneous permutations
    # of 1..n-1 account for the remaining (n-1)! copies per rooted graph.
    identity = tuple(range(n))
    for p in product(permutations(identity), repeat=3):
        reached = {0}
        while True:
            extended = reached | {pi[v] for v in reached for pi in p}
            if reached == extended:
                break
            reached = extended
        if len(reached) == n:
            yield (identity,) + p


def spectrum(p, k):
    # Follow each two-color strand. In the (0,j) pair the cycle through
    # white vertex 0 is opened and has two external lines in place of one.
    n = len(p[0])
    lines = [(i, w) for i in range(4) for w in range(n)]
    opened = Counter()
    power, loops = 0, []
    for i, j in PAIR:
        unseen = set(range(n))
        while unseen:
            v = min(unseen)
            component = Counter()
            while v in unseen:
                unseen.remove(v)
                component[i, v] += 1
                v = p[j].index(p[i][v])
                component[j, v] -= 1
            if i == 0 and (0, 0) in component:
                for edge, sign in component.items():
                    opened[edge] += sign*k[j-1]
                if k[j-1]:
                    power += len(component)+1
            else:
                loops.append(component)
    # Color 0 at vertex 0 stands for the two external lines.
    # Both already have total momentum zero by the choice of k.
    hist = Counter()
    for states in product(G, repeat=len(loops)):
        if all((opened[e]+sum(s*c[e] for s, c in zip(states, loops))) % 3 == 0
               for e in lines):
            hist[power+sum(len(c) for s, c in zip(states, loops) if s)] += 1
    assert sum(hist.values()) > 0
    return hist


def eigenvalue(hist):
    return sum(Q(count, 7**power) for power, count in hist.items())


def connected(n):
    total = {k: Counter() for k in TEST}
    for p in graphs(n):
        for k in TEST:
            total[k].update(spectrum(p, k))
    multiplicity = factorial(n-1)
    for hist in total.values():
        for length in hist:
            assert hist[length] % multiplicity == 0
            hist[length] //= multiplicity
    return total


def v2(a):
    return (abs(a) & -abs(a)).bit_length()-1


def check_refinement():
    for m in range(2, 41):
        # Direct matrix composition for a full column. The other columns
        # are translates by the three independent label shifts.
        actual = []
        for y in TRIPLES:
            value = sum(kernel(ZERO,z,m-1)*kernel(z,y) for z in TRIPLES)
            assert value == kernel(ZERO,y,m)
            delta = value-kernel(ZERO,y)
            if delta:
                assert delta.denominator % 2 == 1
                actual.append(v2(delta.numerator))
        assert min(actual) == (1 if m % 2 == 0 else 3+v2(m-1))
    y = (0,0,1)
    witness = kernel(ZERO,y,3)-kernel(ZERO,y)
    assert witness == Q(13072,121060821) and mod(witness,32) == 16
    print("triple subdivision, (001,000) defect:", witness, "mod 32:", mod(witness,32))


def main():
    direct = direct_first_order()
    a = [1]
    for n in range(1, 26):
        a.append((n+1)*factorial(n)**2 -
                 sum(a[k]*factorial(n-k)**2 for k in range(n)))
        assert a[-1] % 2 == 1
        if n <= 4:
            assert sum(1 for _ in graphs(n)) == a[n]*factorial(n-1)
    print("connected counts n=0..4:", a[:5])
    print("melonic counts n=0..4:", [comb(4*n,n)//(3*n+1) for n in range(5)])
    for n in (1, 2):
        table = connected(n)
        eig = {k:eigenvalue(h) for k,h in table.items()}
        constant = eig[ZERO]
        for k in TEST:
            print("order", n, "momenta", k, "powers:", dict(sorted(table[k].items())),
                  "eigenvalue:", eig[k])
            assert mod(eig[k]*7**sum(x!=0 for x in k),16) == mod(constant,16)
        assert mod(constant, 2) == 1
        if n == 1:
            assert constant == 1 + Q(2,7**6)
            normalized = eig[(1,1,1)] / constant
            assert mod(normalized-Q(1,7**3),32) == 16
            assert any(mod(direct[y]/constant-kernel(ZERO,y),32) for y in TRIPLES)
            for length in range(1, 20):
                for orders in range(length+1):
                    diff = normalized**orders * Q(1, 7**(3*(length-orders))) - Q(1,7**3)
                    assert (mod(diff, 16) == 0) == (length % 2 == 1)
                assert mod(Q(1,7**(3*(length-1)))*(normalized-Q(1,7**3)),32) == 16
            print("Normalized order one differs at bit 5. Products through length 19 checked.")
            for y in TRIPLES:
                # Pair k and -k and use 2*Re(exp(2*pi*i/3)) = -1.
                value = Q(0)
                for k in MOMENTA:
                    rep = TEST[0 if k == ZERO else (1 if 0 in k else 2)]
                    phase = 1 if sum(i*j for i,j in zip(k,y)) % 3 == 0 else Q(-1,2)
                    value += phase*eig[rep]
                assert value/27 == direct[y]
                assert mod(direct[y]-3*kernel(ZERO,y),16) == 0
            print("first order, (000,000):", direct[ZERO])
        print("mod 16 scalar:", mod(constant,16))
    assert sum(spectrum(p,ZERO).total() for p in graphs(2)
               if sum(pi[0] for pi in p[1:]) in (1,3)) == 36
    assert sum(spectrum(p,ZERO).total() for p in graphs(2)
               if sum(pi[0] for pi in p[1:]) == 2) == 9
    check_refinement()


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions to run the checks")
    main()
