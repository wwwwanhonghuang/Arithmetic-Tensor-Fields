"""Exact binary ranks of the individual conjugate-flow trace tensors.
Checks only the two local trace tables. Ranks of sums need not add.
"""
from itertools import combinations, product


def encode(values):
    return sum(int(bit) << i for i, bit in enumerate(values))


def trace_rank(d):
    indices = list(product((0, 1), repeat=d))
    # Basis 1, w of F4 with w^2+w+1=0. Tr(1)=0, Tr(w)=Tr(w^2)=1.
    target = encode(sum(t) % 3 != 0 for t in indices)
    nonzero = [(1, 0), (0, 1), (1, 1)]
    pure = {encode(all(v[i] for v, i in zip(vectors, t)) for t in indices)
            for vectors in product(nonzero, repeat=d)}
    assert len(pure) == 3**d
    balls = [{0}]
    for radius in range(1, 4):
        balls.append(balls[-1] | {x ^ y for x in balls[-1] for y in pure})
    costs = [r for r in range(7) if any((target ^ x) in balls[(r+1)//2]
                                        for x in balls[r//2])]
    return min(costs), [len(b) for b in balls]


def flows():
    # The six momenta in edge order 01, 02, 03, 12, 13, 23.
    edges = list(combinations(range(4), 2))
    seen = set()
    answer = {0: 0, 3: 0, 4: 0}
    for a, b, c in product(range(3), repeat=3):
        f = tuple(x % 3 for x in (a, b, -a-b, c, a-c, b+c))
        if f in seen:
            continue
        seen.update((f, tuple(-x % 3 for x in f)))
        answer[len({i for edge, x in zip(edges, f) if x for i in edge})] += 1
    assert len(seen) == 27
    return answer


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    costs = {0: 1}
    for d in [3, 4]:
        costs[d], sizes = trace_rank(d)
        print(f"V. Trace on {d} factors: ball sizes {sizes}, binary rank {costs[d]}.")
    counts = flows()
    assert counts == {0: 1, 3: 4, 4: 9} and costs == {0: 1, 3: 3, 4: 6}
    total = sum(costs[k]*counts[k] for k in counts)
    assert total == 67
    print(f"V. Conjugate pairs priced separately: {total} products for one vertex.")
