"""Count the individual cut budgets in the strengthened four-corner example."""
from itertools import combinations, product


def check_boundary():
    sites = (0, 1, 2, 3)  # clockwise
    words = tuple(product(range(3), repeat=3))
    n = len(words)
    k = n-1
    code = [(x, y, tuple((a+b) % 3 for a, b in zip(x, y)),
             tuple((a-b) % 3 for a, b in zip(x, y))) for x in words for y in words]
    rows = [item for item in code if item[0] != words[-1]]
    assert len(rows) == k*n
    for a, b in combinations(sites, 2):
        assert len({(word[a], word[b]) for word in code}) == n*n
    # The horizontal and vertical matchings and the two single diagonals.
    edges = [((0, 1), (2, 3)), ((0, 3), (1, 2)), ((0, 2),), ((1, 3),)]
    counts = []
    for m in (4, 3, 2):
        count = 0
        for remaining in combinations(sites, m):
            for bits in product([False, True], repeat=m-1):
                first = {remaining[0]} | {v for v, keep in zip(remaining[1:], bits) if keep}
                second = set(remaining)-first
                if not second:
                    continue
                # A maximum set of disjoint wires crossing the surviving cut.
                power = max(sum(bool(first.intersection(edge) and second.intersection(edge))
                                for edge in graph) for graph in edges)
                assert power == min(len(first), len(second))
                count += 1
        counts.append(count)
    assert counts == [7, 12, 6]
    # Strict separation by rational exponents. Left <79 and right >96.
    assert n == 27 and 1/2 < (3/4)**2 and n**3 < 12**4 and 2*n+2*12+1 == 79
    assert 7**2 < 2*5**2 and n**7 > 100**5 and 100*k > 96*n
    print("I: 7 original and 18 contracted cut budgets pass separately. Spectral sides <79 and >96.")


if __name__ == '__main__':
    check_boundary()
