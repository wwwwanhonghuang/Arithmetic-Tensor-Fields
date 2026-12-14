"""Exact twelve-step witness for the third paper, using the cubic X³+X+1 modulo two."""
import argparse
import ast
from fractions import Fraction as Q
from math import lcm
from pathlib import Path
import re

def eye(n):
    return [[Q(i == j) for j in range(n)] for i in range(n)]


def mul(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def inverse(a):
    n = len(a)
    aug = [r+u for r, u in zip(a, eye(n))]
    for j in range(n):
        i = next(i for i in range(j,n) if aug[i][j])
        aug[i], aug[j] = aug[j], [x/aug[i][j] for x in aug[i]]
        for i in range(n):
            if i != j:
                aug[i] = [x-aug[i][j]*y for x,y in zip(aug[i],aug[j])]
    return [r[n:] for r in aug]


def example(q, p):
    c = [[0,0,1],[1,0,1],[0,1,0]]
    b = [[Q(p*(i == j) + c[i][j], q) for j in range(3)] for i in range(3)]
    m = [[],[],[]]
    v = [[1],[0],[0]]
    for _ in range(3):
        for row, val in zip(m, v):
            row.append(val[0])
        for _ in range(12):
            v = mul(b, v)
    assert [[x.numerator % 2 for x in row] for row in m] == [[1,1,1],[0,1,1],[0,1,0]]
    ell = mul([[1, Q(1,7), Q(1,49)]], inverse(m))[0]
    alpha = [Q(1,5), Q(2,5), Q(2,5)]
    s = [[alpha[i]*ell[j] + (int(i == j)-int(i == 0) if j else 0)
          for j in range(3)] for i in range(3)]
    f = mul(mul(s,b),inverse(s))
    e = [[Q(1),0,0]] + [[0,u,0] for u in alpha] + [[0,0,u] for u in alpha]
    l = [[int(i == (j+2)//3) for j in range(7)] for i in range(3)]
    w = [Q(sum(row), 3) for row in e]
    z = [w[i]-sum(f[i-1][j]*w[j+1] for j in range(3)) for i in range(1,4)]
    t = [[z[i%3] + (f[i%3][j%3] if i//3 == j//3 else 0) for j in range(-1,6)]
         for i in range(6)]
    return [[1-sum(col) for col in zip(*t)]] + t, e, l


def clear(a):
    d = lcm(*(x.denominator for row in a for x in row))
    assert d%2 and all(sum(col) == 1 for col in zip(*a)) and min(map(min,a)) >= 0
    return d, [[int(x*d) for x in row] for row in a]


def verify_tables(t, e, l, lean, witness):
    for name, a, file in [('t', t, lean), ('e7', e, witness), ('l7', l, witness)]:
        match = re.search(r"def " + name + r" : Table := ⟨(\d+),\s*(\[.*?\])⟩", file.read_text(), re.S)
        assert match is not None
        assert (int(match[1]), ast.literal_eval(match[2])) == clear(a)
    print("Reconstructed tables match the Lean numerators and denominators.")


def validate(q,p,lean=None,witness=None):
    assert q%2 and p%2 == 0 and 7*p**12 < q**12 < 7*(p+2)**12
    t,e,l = example(q,p)
    assert min(map(min,t)) > 0
    for a in (t,e,l):
        clear(a)
    if lean is not None:
        verify_tables(t,e,l,lean,witness)
    y = e
    for j in range(4):
        if j:
            for i in range(12):
                y = mul(t,y)
        k = [[Q(7**j-1+3*(r==c), 3*7**j) for c in range(3)] for r in range(3)]
        assert (mul(l,y) == k) == (j<=2)
        if j == 1:
            assert y != mul(e,k)
    print('Seven-state witness, n=12. Positive, split and odd denominators. Passes at 0, 12 and 24, fails at 36 and full return at 12.')


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--lean', type=Path, help="Path to R7Twelve.lean")
    cli.add_argument('--witness', type=Path, default=Path("lean/ATF/Witness.lean"))
    args = cli.parse_args()
    validate(53,44,args.lean,args.witness)
