"""Round 7D. Two specified memoryless random Weyl channels on two qutrits.

All probabilities, spectral coordinates and binomial risks are exact fractions.
The decimals printed for risks are rounded only at presentation. The depth checks
are finite controls. The all-depth deduction uses convolution and characters.
"""
from fractions import Fraction as F
from itertools import product
from math import inf, lcm

H = tuple(product(range(3), repeat=2))
V = tuple(product(range(3), repeat=4))
ZERO = (0, 0, 0, 0)
TARGET = (1, 0, 0, 0)
NEG = (2, 0, 0, 0)
Q = 33


def sub(w, z):
    return tuple((a - b) % 3 for a, b in zip(w, z))


def bracket(w, z):
    a, b, c, d = w
    u, v, x, y = z
    return (c*u + d*v - a*x - b*y) % 3


def spectral(mu, z):
    # Coefficients of 1 and omega. The third root is -1-omega.
    sums = [F(0), F(0), F(0)]
    for w in V:
        sums[bracket(w, z)] += mu[w]
    return sums[0] - sums[2], sums[1] - sums[2]


def convolve(mu, nu):
    return {w: sum(mu[v] * nu[sub(w, v)] for v in V) for w in V}


def level(x):
    assert x.denominator % 2 == 1
    n = abs(x.numerator)
    return (n & -n).bit_length() - 1 if n else inf


def planes():
    groups = [tuple((0, 0, a, b) for a, b in H)]
    for s, t in H:
        groups.append(tuple((a, b, (s*a+t*b) % 3, (t*a-s*b) % 3) for a, b in H))
    assert all(len(set(g)) == 9 and all(bracket(w,z) == 0 for w in g for z in g)
               for g in groups)
    assert all(sum(w in g for g in groups) == 1 for w in V if w != ZERO)
    assert TARGET in groups[1] and NEG in groups[1]
    return groups


def cosets(mu, group):
    # One probability per outcome, ordered by the least representative.
    return tuple(sum(mu[sub(w, z)] for z in group)
                 for w in V if min(sub(w, z) for z in group) == w)


def binomial_below(n, p, threshold):
    """Exact Pr{X < threshold} by recurrence on the integer masses."""
    a, b = p.numerator, p.denominator
    assert 0 < a < b and 1 <= threshold <= n
    term = (b - a) ** n
    total = term
    for j in range(1, threshold):
        term, remainder = divmod(term * (n + 1 - j) * a, j * (b - a))
        assert remainder == 0
        total += term
    return F(total, b ** n)


def modular_precision(law, depth, bits):
    """Direct spectral powering in Z[omega] modulo 2^bits. The output is capped at bits."""
    modulus = 1 << bits

    def reduce(x):
        return x.numerator * pow(x.denominator, -1, modulus) % modulus

    def multiply(x, y):
        a, b = x
        c, d = y
        return ((a*c - b*d) % modulus, (a*d + b*c - b*d) % modulus)

    best = bits
    for z in V:
        mode = tuple(map(reduce, spectral(law, z)))
        acc, base, exponent = (1, 0), mode, depth
        while exponent:
            if exponent % 2:
                acc = multiply(acc, base)
            base = multiply(base, base)
            exponent //= 2
        best = min(best, *(level(x-y) for x,y in zip(acc, mode)))
    return best


def main():
    # The classical position increment is the difference from a shared
    # third independent ternary noise value, each draw of law (3,2,2)/7.
    base = (3, 2, 2)
    p = {a: F(sum(base[t] * base[(a[0]+t) % 3] * base[(a[1]+t) % 3]
                  for t in range(3)), 343) for a in H}
    assert sorted(343*x for x in p.values()) == [36]*2 + [38]*6 + [43]
    mu = {w: p[w[:2]] / 9 for w in V}
    nu = {w: mu[w] + F(3*(w[2] == 1) - 1, 81*Q) for w in V}
    for law in mu, nu:
        assert sum(law.values()) == 1 and min(law.values()) > 0
        assert all(x.denominator % 2 == 1 for x in law.values())
        assert {a: sum(law[a+b] for b in H) for a in H} == p
    print("Two positive normalized 81-label laws, odd denominators, same position marginal.")
    for z in V:
        a, b = spectral(mu, z)
        u, v = z[2:]
        k = sum(x != 0 for x in (u, v, (-u-v) % 3))
        assert (a, b) == (F(1, 7**k) if z[:2] == (0, 0) else F(0), 0)
        delta = {TARGET: (0, F(1,Q)), NEG: (-F(1,Q), -F(1,Q))}.get(z, (0,0))
        assert spectral(nu, z) == (a+delta[0], b+delta[1])
    print("Exactly two conjugate Fourier labels change by omega/33 and omega^2/33.")
    settings = planes()
    a, b = mu, nu
    for depth in range(1, 5):
        equal = []
        for plane in settings:
            left, right = cosets(a, plane), cosets(b, plane)
            assert len(left) == len(right) == 9 and sum(left) == sum(right) == 1
            equal.append(left == right)
        assert equal == [True, False] + [True]*8
        if depth == 3:
            precision = [min(level(current[w] - start[w]) for w in V)
                         for current, start in ((a, mu), (b, nu))]
            assert precision == [4, 0]
        if depth < 4:
            a, b = convolve(a, mu), convolve(b, nu)
    print("Depths 1 to 4 agree on nine of ten planes. Tripling precisions are 4 and 0 bits.")
    # A third law uses a real hidden coefficient 4/Q and has finite ceiling 2.
    finite = {w: mu[w] + F(4*(3*(w[2] == 0) - 1), 81*Q) for w in V}
    assert min(finite.values()) > 0 and sum(finite.values()) == 1
    assert {a: sum(finite[a+b] for b in H) for a in H} == p
    assert spectral(finite, TARGET) == (F(4,Q), 0)
    laws = (mu, nu, finite)
    D = lcm(*(x.denominator for law in laws for x in law.values()))
    L = D.bit_length() - 1
    depths = (2, 7, 1+3*(2**max(1,L)))
    triples = [tuple(modular_precision(law, m, L+4) for m in depths) for law in laws]
    assert D == 916839 and L == 19 and depths[-1] == 1572865
    assert triples == [(1, 4, 22), (0, 4, 22), (1, 2, 2)]
    print(f"Common denominator {D}. Precisions at depths {depths} are {triples}.")
    r, s = (sum(law[w] for w in V if w[2] == 1) for law in (mu, nu))
    distance = sum(abs(mu[w]-nu[w]) for w in V)
    assert (r, s) == (F(1,3), F(35,99)) and distance == 2*(s-r) == F(4,99)
    assert F(1,2)+distance/4 == F(101,198)
    print("Omitted-plane event probabilities 1/3 and 35/99. Label L1 distance 4/99.")
    print("Best equal-prior single-use success 101/198.")
    chi2 = sum((nu[w]-mu[w])**2 / mu[w] for w in V)
    assert chi2 == F(1193983, 648600777)
    assert (1+chi2)**376 < 2 <= (1+chi2)**377
    assert (1+chi2)**100 - 1 < (4*F(113,1000))**2
    print("Chi-square divergence 1193983/648600777. At 100 calls optimal success is below 0.613.")
    print("The chi-square bound rules out 75 percent success through 376 calls.")
    n = 8192
    threshold = int(n*(r+s)/2)+1
    assert threshold == 2814
    fp = 1 - binomial_below(n, r, threshold)
    fn = binomial_below(n, s, threshold)
    assert F(26318,10**6) < fp < F(26319,10**6)
    assert F(27845,10**6) < fn < F(27846,10**6)
    print(f"8192 fresh trials, threshold 2814. False positive {float(fp):.8f}, false negative {float(fn):.8f}.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    main()
