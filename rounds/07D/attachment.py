"""Ordered PP queries on a synthetic packed forest. Standard library, no training data."""
from fractions import Fraction as F
from itertools import product
from math import comb


def blocks(mask, n):
    # For cue 0 the three rule identities have attachments N,N,V. For cue 1 N,V,V.
    return tuple((0, int(bool(mask & (1 << i))), 1) for i in range(n))


def enumerate_histories(ports):
    hist = [0] * (len(ports) + 1)
    verb = [0] * len(ports)
    for h in product(*ports):
        hist[sum(h)] += 1
        for i, v in enumerate(h):
            verb[i] += v
    return tuple(hist), tuple(verb)


def forest(ports, modulus=None):
    # A univariate marker counts verb attachments. Each labelled query
    # has its own count, updated when an independent sibling is appended.
    reduce = (lambda a: a) if modulus is None else (lambda a: a % modulus)
    hist, verb, mass = (1,), (), 1
    for port in ports:
        v, a = sum(port), len(port)
        hist = tuple(reduce((a-v)*x + v*y) for x, y in zip(hist+(0,), (0,)+hist))
        verb = tuple(reduce(a*x) for x in verb) + (reduce(mass*v),)
        mass = reduce(mass*a)
    return hist, verb


def syndrome(mask):
    s = 0
    while mask:
        bit = mask & -mask
        s ^= bit.bit_length()
        mask ^= bit
    return s


def coordinate(i):
    return 1 << (i-1)


def compress(x, n):
    s = syndrome(x)
    y = x ^ coordinate(s) if s else x
    return sum(((y >> (pos-1)) & 1) << i for i, pos in enumerate(data(n)))


def data(n):
    return [i for i in range(1, n+1) if i & (i-1)]


def expand(code, n):
    # No access to the original cue mask.
    y = sum(((code >> i) & 1) << (pos-1) for i, pos in enumerate(data(n)))
    r = syndrome(y)
    for j in range(r.bit_length()):
        if (r >> j) & 1:
            y |= coordinate(1 << j)
    return y


def study(r):
    n = 2**r-1
    length, size = n-r, 1 << n
    values = set()
    messages = set()
    loss = [0, 0, 0, 0, 0]
    for x in range(size):
        ports = blocks(x, n)
        hist, verb = forest(ports)
        assert sum(hist) == 3**n
        if n <= 7:
            assert (hist, verb) == enumerate_histories(ports)
        values.add(hist)
        # The expected number of V attachments gives the cue weight exactly.
        w = sum(j*a for j, a in enumerate(hist)) // 3**(n-1) - n
        assert w == x.bit_count()
        assert verb == tuple((1+((x>>i)&1))*3**(n-1) for i in range(n))
        # One residue bit at each port recovers the cue (1 is the low cue).
        bits = sum((1-(v & 1)) << i for i, v in enumerate(verb))
        if n <= 7 or x % 257 == 0:
            for m in (2, 4, 16):
                assert forest(ports, m) == tuple(tuple(a % m for a in row) for row in (hist,verb))
        code = compress(x, n)
        messages.add(code)
        y = expand(code, n)
        assert 0 <= code < 2**length and syndrome(y) == 0 and (x^y).bit_count() <= 1
        for j, guess in enumerate((0, size-1 if 2*w > n else 0, x % (1<<length), y, bits)):
            loss[j] += (guess ^ x).bit_count()
    assert len(values) == n+1 and len(messages) == 1 << length
    assert loss == [size*n//2, sum(comb(n,w)*min(w,n-w) for w in range(n+1)),
                    r*size//2, size-(1<<length), 0]
    rates = [F(e, n*size) for e in loss]
    assert rates[3] == F(1, n+1)
    return n, length, size, size*n, *rates


def weighted():
    # Exhaust all 64 ordered decoder pairs and minimize over the 8 mask encodings independently.
    tests = 0
    for a in range(21):
        for b in range(21-a):
            weights = a, b, 20-a-b
            dist = [sum(w*((x>>i)&1) for i,w in enumerate(weights)) for x in range(8)]
            cost = min(sum(min(dist[x^u],dist[x^v]) for x in range(8))
                       for u,v in product(range(8),repeat=2))
            assert F(cost,160) == min(F(1,4), F(20-max(weights),40))
            tests += 1
    assert tests == 231
    print("One-bit optimum at length 3 checked on 231 query laws and all 64 ordered decoder pairs.")


def interpretation():
    # Three rule identities, two attachment classes, two relative signs.
    for noun, verb in ((2,1),(1,2)):
        norm = noun*noun+verb*verb
        diag = F(verb**2,norm)
        assert F(verb,3) != diag
        ex = [F(sign*2*noun*verb,norm) for sign in (1,-1)]
        delta = ex[0]-ex[1]
        assert delta == F(8,5)
        assert delta.numerator % 8 == 0 and delta.numerator % 16 != 0
    # Two private choices vs a single shared latent rule on two occurrences.
    a = blocks(1,1)[0]
    assert sum(x*y for x,y in product(a,repeat=2)) == 4
    assert sum(x*x for x in a) == 2


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without optimization.")
    print("ports common-budget masks queries   total aggregate prefix Hamming port-parity")
    for r in (2,3,4):
        print(*study(r))
    weighted()
    interpretation()
    print("Independent enumeration at lengths 3 and 7, all masks and positions.")
    print("Length 15 uses the packed recurrence and direct marginal formula.")
    print("Signed off-diagonal difference 8/5. Independent and shared VV counts 4 and 2.")
