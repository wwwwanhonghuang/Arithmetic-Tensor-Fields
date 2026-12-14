"""Finite and structural checks for P00. Run with Python 3.10+ from any directory."""
from __future__ import annotations

from collections import Counter
from csv import DictReader
from fractions import Fraction as Q
from graphlib import TopologicalSorter
from itertools import product
from math import gcd
from pathlib import Path
from random import Random
import re

ROOT = Path(__file__).resolve().parent
LEAN = ROOT.parents[1] / 'lean'


def require(cond, message):
    if not cond:
        raise AssertionError(message)


def rows(filename):
    with (ROOT / filename).open(encoding='utf-8-sig', newline='') as f:
        xs = list(DictReader(f))
    require(all(None not in row and None not in row.values() for row in xs), filename)
    return xs


def audit():
    studies = rows('Papers.csv')
    names = [row['paper'] for row in studies]
    require(names == 'I II III IV V VI VII VIII IX'.split(), 'paper order')
    notation = rows('Notation.csv')
    require(len(set(x['symbol'] for x in notation)) == len(notation), 'notation clash')
    docs = rows('Dependencies.csv')
    by_id = {x['id']: x for x in docs}
    require(len(by_id) == len(docs), 'duplicate task')
    deps = {k: set(v['requires'].split()) for k, v in by_id.items()}
    kinds = {'definition', 'lean-checked', 'external', 'formal-obligation', 'model-obligation', 'conditional'}
    for key, item in by_id.items():
        require(item['status'] in kinds and deps[key] <= set(by_id), key)
        require(set(item['papers'].split()) <= set(names), 'scope ' + key)
    ancestors = {}
    for key in TopologicalSorter(deps).static_order():
        ancestors[key] = set(deps[key])
        for req in deps[key]:
            ancestors[key].update(ancestors[req])
        if by_id[key]['status'] == 'lean-checked':
            require(all(by_id[t]['status'] in ('definition', 'lean-checked') for t in ancestors[key]),
                    'unproven dependency ' + key)
        if by_id[key]['status'] not in ('conditional','external'):
            require(not any(by_id[t]['status'] == 'external' for t in ancestors[key]), 'unmarked external dependency')
    require(all(any(paper in item['papers'].split() and item['status'] == 'model-obligation'
                    for item in docs) for paper in names), 'missing model audit')
    sources = '\n'.join((LEAN / f).read_text() for f in ['P00.lean','P00Tests.lean','Boundary.lean'])
    require(not re.search(r'\b(sorry|admit|axiom|unsafe|native_decide)\b', sources), 'proof audit')
    tests = set(re.findall(r'^theorem (\w+)\b', (LEAN / 'P00Tests.lean').read_text(), re.M))
    prints = set(re.findall(r'^#print axioms (\w+)$', (LEAN / 'P00Tests.lean').read_text(), re.M))
    require(tests == prints and '#print axioms ATF.P00.natLaws' in sources, 'missing axiom inspection')
    for name in ['GluingLaw','FullReturn','DecodedReturn','Split','SameObservation']:
        require('def ' + name + ' ' in sources, 'signature ' + name)
    print(f'Registers: {len(studies)} papers, {len(notation)} notation rows, {len(docs)} dependency records, acyclic.')
    print(f'Lean inventory: {len(tests)+1} P00 declarations selected for axiom inspection.')
    print('Status totals:', sorted(Counter(x['status'] for x in docs).items()))


def mat(m, n, entry):
    return tuple(tuple(entry(i, j) for j in range(n)) for i in range(m))


def ident(n):
    return mat(n,n,lambda i,j: int(i==j))


def glue(b, a):
    require(len(b[0]) == len(a), 'matrix shape')
    return mat(len(b),len(a[0]),lambda i,j: sum(b[i][k]*a[k][j] for k in range(len(a))))


def tensor(a, b):
    r,s = len(b),len(b[0])
    return mat(len(a)*r,len(a[0])*s,lambda i,j: a[i//r][j//s]*b[i%r][j%s])


def power(a,n):
    x = ident(len(a))
    for _ in range(n):
        x = glue(a,x)
    return x


def residue(x,m):
    x = Q(x)
    if gcd(x.denominator,m) != 1:
        raise ValueError('denominator is not a unit')
    return x.numerator * pow(x.denominator,-1,m) % m


def red(a,m):
    return tuple(tuple(residue(x,m) for x in row) for row in a)


def tables():
    rng = Random(1401226)
    def sample(m,n):
        return mat(m,n,lambda i,j: Q(rng.randrange(-7,8),rng.choice([1,5,7,11])))
    sizes = (1,2,3)
    for a,b,c,d in product(sizes, repeat=4):
        f,g,h = sample(b,a),sample(c,b),sample(d,c)
        gf = glue(g,f)
        require(glue(ident(b),f)==f==glue(f,ident(a)), 'units')
        require(glue(h,gf)==glue(glue(h,g),f), 'associativity')
        require(glue(tensor(g,h),tensor(f,g)) == tensor(gf,glue(h,g)), 'interchange')
        for m in [2,4,8,3,9]:
            require(red(gf,m) == red(glue(red(g,m),red(f,m)),m), 'residue glue')
            require(red(tensor(f,g),m)==red(tensor(red(f,m),red(g,m)),m), 'residue tensor')
        require(red(red(gf,8),4)==red(gf,4), 'precision')
    print('Finite calculus: 81 dimension profiles with moduli 2, 4, 8, 3 and 9.')
    require(residue(Q(6,2),2)==1, 'simplify exact scalar before reduction')
    try:
        residue(Q(1,2),2)
    except ValueError:
        pass
    else:
        raise AssertionError('nonunit denominator accepted')
    require(residue(2,2)==0 and residue(Q(2,2),2)==1,'normalization order')
    # Scalar products after two independent local summations need not be the glued scalar.
    u,v = ((1,0),),((0,),(1,))
    require(glue(u,v)==((0,),) and sum(u[0])*sum(r[0] for r in v)==1,'lost label')
    print('Normalization and forgotten matching labels: controls passed.')


def test_refinement():
    k = lambda t: mat(3,3,lambda i,j: Q(1,3)+t*(int(i==j)-Q(1,3)))
    for x,y in product([Q(0),Q(1,7),Q(1,3),Q(1)],repeat=2):
        require(glue(k(x),k(y))==k(x*y),'kernel composition')
    encode = mat(4,2,lambda i,j:int(i==2*j))
    decode = mat(2,4,lambda i,j:int(i==j//2))
    swap = mat(4,4,lambda i,j:int(i==(j^1)))
    require(glue(decode,encode)==ident(2),'split fails')
    require(glue(decode,glue(swap,encode))==ident(2) and glue(swap,encode)!=encode,'return')
    require(glue(power(swap,2),encode)==encode,'even return')
    # A different fine permutation agrees once, but its next step changes the visible label.
    shift = mat(4,4,lambda i,j: int(i==(j+1)%4))
    require(glue(decode,glue(shift,encode))==ident(2),'first shift')
    require(glue(decode,glue(power(shift,2),encode))!=ident(2),'second shift')
    print('Refinement: split, decoded and full return distinguished. Two-step reuse checked.')


def test_gauge():
    # Three oriented edges in a triangle, with a single face and its boundary marked.
    labels = range(3)
    field = list(product(labels,repeat=3))
    def mark(a):
        return sum(a)%3
    def weight(a):
        return Q(3 if not mark(a) else 2,7)
    for a,g in product(field,repeat=2):
        b = tuple((a[i]+g[(i+1)%3]-g[i])%3 for i in labels)
        require(mark(a)==mark(b) and weight(a)==weight(b),'gauge transform')
    raw = [sum(weight(a) for a in field if mark(a)==x) for x in labels]
    require(sum(raw)==9 and [residue(x,2) for x in raw]==[1,0,0],'flat sector')
    require([residue(x/sum(raw),2) for x in raw]==[1,0,0],'normalized flat sector')
    # Orbit average on G^3, counting pairing.
    p = mat(27,27,lambda i,j: Q(int(len({(a-b)%3 for a,b in zip(field[i],field[j])})==1),3))
    require(glue(p,p)==p and all(sum(row)==1 for row in p),'projector')
    k = mat(3,3,lambda i,j:Q(2+int(i==j),7))
    k3 = tensor(tensor(k,k),k)
    prop = glue(p,k3)
    require(prop==glue(k3,p) and red(prop,2)==red(p,2),'propagator')
    require(len(set(red(prop,2)))==9,'orbit blocks')
    print('Gauge model: 729 transformations. Orbit projector and 27-state propagator checked.')


def observations():
    rep = {(x,x,x) for x in range(3)}
    alt = {(x,y,(-x-y)%3) for x,y in product(range(3),repeat=2)}
    size = lambda c,u: len({sum(a*b for a,b in zip(z,u))%3 for z in c})
    require(size(rep,(1,-1,0))==1 and size(alt,(1,-1,0))==3, 'extra coordinate')
    for c in (rep,alt):
        for j in range(3):
            a = {z[j] for z in c}
            b = {z[:j]+z[j+1:] for z in c}
            require(len(a)*len(b)==3*len(c),'projection profile')
    parses = [(1,1),(1,-1)]
    require([(bool(a), len(a), sum(a),sum(a)%2) for a in parses]
            ==[(True,2,2,0),(True,2,0,0)], 'readings')
    require('ab' != 'ba' and sorted('ab')==sorted('ba'),'ordering')
    print('Observation: the added coordinate separates both codes. Four grammar readings checked.')


if __name__ == '__main__':
    audit()
    tables()
    test_refinement()
    test_gauge()
    observations()
