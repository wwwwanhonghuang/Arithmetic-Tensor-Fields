"""Small independent checks on the geometric step and the historical rank tables."""
from itertools import combinations, product
from collections import Counter
from pathlib import Path
from runpy import run_path

F = run_path(str(Path(__file__).resolve().parents[1] / '07B' / '7b_rank.py'))
mul, bar, basis, matrix, rank = (F[k] for k in ('MUL','CONJ','BASIS','matrix','rank'))


def trace_table(d):
    # Basis 1,w in the first d-1 slots and 1,w^2 in the last.
    code = []
    for bits in product(range(2), repeat=d):
        z = 1
        for b in bits[:-1]:
            z = mul[z][1+b]
        z = mul[z][1+2*bits[-1]]
        trace = z ^ bar[z]
        assert trace == int((sum(bits[:-1])-bits[-1]) % 3 != 0)
        code.append(str(trace))
    return ''.join(code)


def twisted_example():
    # A diagonal basis plus two points over each pair of coordinates.
    v = list(basis)
    for x,y in combinations(basis,2):
        for c in (1,2):
            v.append(tuple(i ^ mul[c][j] for i,j in zip(x,y)))
    return rank(matrix(x,x) for x in v), rank(matrix(x,tuple(bar[t] for t in x)) for x in v)


def planes():
    pts = sorted({F['normalized'](p) for p in product(range(4),repeat=3) if any(p)})
    lines = [frozenset(i for i,(x,y,z) in enumerate(pts)
                       if not (mul[x][a] ^ mul[y][b] ^ mul[z][c])) for a,b,c in pts]
    assert len(pts)==len(lines)==len(set(lines))==21
    assert all(len(line)==5 for line in lines)
    assert all(sum(x in l for l in lines)==5 for x in range(21))
    assert all(sum(i in l and j in l for l in lines)==1 for i,j in combinations(range(21),2))
    # Keep only subsets not containing an entire collinear triple.
    through = {i: [line for line in lines if i in line] for i in range(21)}
    counts = Counter()
    def extend(a, i):
        counts[len(a)] += 1
        for j in range(i,21):
            if all(len(a & l) < 2 for l in through[j]):
                extend(a | {j},j+1)
    extend(set(),0)
    assert max(counts)==6
    return sorted(counts.items())


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    assert trace_table(3)=='01101011' and trace_table(4)=='0110101110111101'
    print('Bremner and Stavrou Tables 3 and 5:', trace_table(3), trace_table(4))
    assert twisted_example()==(6,9)
    print('Ordinary and twisted dimensions of the nine-product witness:', twisted_example())
    print('PG(2,4) arc counts by size:', planes())
    print('Auxiliary dimension sharpness only. No unrestricted upper certificate at 39.')
