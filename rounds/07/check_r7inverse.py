"""Independent finite controls for the sampling bound in VII and projective search in VIII."""
from fractions import Fraction as F
from itertools import product
from math import prod


def require(condition, message):
    if not condition:
        raise ValueError(message)


def star_control():
    # Iterate the unnormalized three-state chain, then contract the center.
    arm = [[1, 0, 0]]
    for _ in range(20):
        arm.append([2 * sum(arm[-1]) + a for a in arm[-1]])
    cells = list(product(range(3), repeat=3))

    def law(lengths):
        den = 3 * 7**sum(lengths)
        return [F(sum(prod(arm[d][(x-h) % 3] for x, d in zip(word, lengths))
                      for h in range(3)), den) for word in cells]

    count = 0
    for k in range(1, 8):
        p = next(i for i in range(1, 17) if pow(7, i, 2**k) == 1)
        for D in range(p+2, 21):
            x = D-p
            b = x//2
            a, c = x-b, b+p
            P, Q = law((a, b, c)), law((a, c, b))
            gap = F(7**p-1, 7**D)
            require(sum(P) == sum(Q) == 1, "mass")
            require(min(Q) >= F(321, 343*27), "minimum cell")
            delta = [a-b for a, b in zip(P, Q)]
            require(all(v.numerator % 2**k == 0 for v in delta), "residue collision")
            require(sum(d*d for d in delta) == 4*gap**2/27, "squared distance")
            require(sum(d*d/v for d, v in zip(delta, Q)) <= F(1372, 321)*gap**2, "Pearson")
            count += 1
    print(f"VII. Exact residue collisions and Pearson bounds for {count} arm swaps.")


def projective(q):
    # Projective points are affine points or directions at infinity.
    # The affine lines are indexed by direction and intercept. Direction q is vertical.
    field = range(q)
    directions = range(q+1)
    if q in (4, 8):
        # GF(2)[X] modulo X^2+X+1 or X^3+X+1.
        def value(d, x, b):
            result = b
            while d:
                if d & 1:
                    result ^= x
                d >>= 1
                x <<= 1
                if x >= q:
                    x ^= q+3
            return result
    else:
        def value(d, x, b):
            return (d*x+b) % q

    def pt(x, y):
        return frozenset({(x, y)})

    def infinity(d):
        return pt(q, d)

    def line(d, b):
        return infinity(d) | frozenset((b, x) if d == q else (x, value(d, x, b))
                                       for x in field)

    U = frozenset((q, d) for d in directions)
    V = U | frozenset(product(field, repeat=2))
    planes = [U] + [line(d, b) for d in directions for b in field]
    for i, first in enumerate(planes):
        for second in planes[:i]:
            require(len(first & second) == 1, "plane incidence")

    def search(probe):
        dim = probe(U)
        if dim == 2:
            return V if probe(pt(0, 0)) else U
        if dim == 0:
            for b in field:
                if probe(line(q, b)):
                    for j in range(q-1):
                        if probe(pt(b, j)):
                            return pt(b, j)
                    return pt(b, q-1)
            return frozenset()
        for d in range(q-2):
            if probe(infinity(d)):
                for b in field:
                    if probe(line(d, b)) == 2:
                        return line(d, b)
                return infinity(d)
        # Three surviving directions. Use a transversal of an excluded direction.
        # For q=2 only the single tested point is needed.
        pending = [q-2, q-1, q]
        for x in range(q-1):
            point = pt(x, 0)
            if probe(point):
                choices = [line(d, b) for d in pending for b in field
                           if point <= line(d, b)]
                require(len(choices) == 3, "three incidences")
                for candidate in choices[:-1]:
                    if probe(candidate) == 2:
                        return candidate
                return choices[-1]
        excluded = {(x, 0) for x in range(q-1)}
        choices = [line(d, b) for d in pending for b in field if not (line(d, b) & excluded)]
        require(len(choices) == 3, "three survivors")
        first, second, third = choices
        i, j, k = pending
        result = probe(first)
        if result == 2:
            return first
        if result == 0:
            return infinity(j) if probe(infinity(j)) else infinity(k)
        return [infinity(i), third, second][probe(second)]

    all_h = [frozenset(), V] + [frozenset({p}) for p in V] + planes
    counts = []
    for H in all_h:
        log = []

        def query(U):
            # Rank is q^(r-d), with d recovered from the cardinality of the intersection.
            r = {1: 1, q+1: 2}[len(U)]
            d = {0: 0, 1: 1, q+1: 2}[len(H & U)]
            rank = q**(r-d)
            log.append(rank)
            return r - {1: 0, q: 1, q*q: 2}[rank]

        require(search(query) == H, f"misidentified H at q={q}")
        counts.append(len(log))
    require(max(counts) == 2*q, "worst depth")
    print(f"VIII. q={q}, all {len(all_h)} codes recovered, maximum depth {max(counts)}.")


if __name__ == "__main__":
    star_control()
    for order in (2, 3, 4, 5, 7, 8, 11, 13):
        projective(order)
