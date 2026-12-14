"""Exact independent window and residue tests for the open and closed transfer problem."""
from fractions import Fraction as F
from itertools import product


def consistent(rows, p, k):
    """Solve an augmented linear system modulo p^k. Only unit pivots are inverted."""
    mod = p**k
    data = [[v % mod for v in r] for r in rows]
    while data and mod > 1:
        ij = next(((i, j) for i, r in enumerate(data)
                   for j, a in enumerate(r[:-1]) if a % p), None)
        if ij is None:
            if any(r[-1] % p for r in data):
                return False
            data = [[x//p for x in r] for r in data]
            mod //= p
        else:
            i, j = ij
            pivot = data.pop(i)
            t = pow(pivot[j], -1, mod)
            pivot = [(a*t) % mod for a in pivot]
            for r in data:
                b = r[j]
                if b:
                    r[:] = [(x-b*y) % mod for x, y in zip(r, pivot)]
    return True


def feasible(f, z, D, d, p, k):
    if d == 0:
        return not any(x % (p**k) for x in f[:D]+z[1:D+1])
    rows = [[f[j-i] for i in range(1, d+1)] + [-f[j]] for j in range(d, d+D)] if f else []
    for j in range(1, d+D+1):
        rows.append([(z[j-i] if j > i else j if i == j else 0)
                     for i in range(1, d+1)] + [-z[j]])
    return consistent(rows, p, k)


def residue(x, m):
    return (x.numerator*pow(x.denominator, -1, m)) % m


def source(p, N, K):
    q, s = p**K, F(1, 1+p)
    D = 1+q*N
    delta = F(1, 1+101*q)
    # Build the stochastic matrix from individual edges, then use dense integer powers.
    P = [[F(0) for _ in range(D)] for _ in range(D)]
    P[0][0] = F(1)
    for block, j in product(range(q), range(N)):
        u = 1+N*block+j
        v = 1+N*block+(j+1) % N
        P[v][u] = s if block == q-1 else F(1)
        P[0][u] = 1-P[v][u]
    den = D*(1+p)*delta.denominator
    A = [[den*(delta*x+(1-delta)/D) for x in r] for r in P]
    assert all(v.denominator == 1 and v > 0 for r in A for v in r)
    assert all(sum(c) == den for c in zip(*A)) and den % p
    A = [tuple(map(int, r)) for r in A]
    M = [[int(i == j) for j in range(D)] for i in range(D)]
    trace = [F(0)]
    for j in range(1, 2*D+1):
        cols = list(zip(*M))
        M = [[sum(x*y for x, y in zip(r, c)) for c in cols] for r in A]
        t = F(sum(M[i][i] for i in range(D)), den**j)
        assert t == 1 + delta**j * N * (j % N == 0) * (q-1+s**j)
        assert abs(t-1) <= N*q*delta
        trace.append(t)
    return D, trace


def brute():
    # For binary two-state sources enumerate all preparations, effects and transitions.
    def runs(size):
        for bits in product(range(2), repeat=size*size+2*size):
            t = [bits[i*size:(i+1)*size] for i in range(size)]
            v, u = bits[size*size:size*size+size], bits[size*size+size:]
            def apply(x):
                return [sum(a*b for a, b in zip(r, x)) % 2 for r in t]
            cols = [[int(i == j) for i in range(size)] for j in range(size)]
            f, z = [], [0]
            for j in range(5):
                f.append(sum(x*y for x,y in zip(u, v)) % 2)
                v = apply(v)
                cols = [apply(x) for x in cols]
                z.append(sum(cols[i][i] for i in range(size)) % 2)
            yield tuple(f), tuple(z)
    prev = set()
    for d in range(3):
        prev.update(runs(d))
        for f,z in runs(2):
            assert feasible(f,z,2,d,2,1) == ((f,z) in prev)
    print("Closure. Linear test agrees with all 256 binary two-state sources at dimensions 0, 1, 2.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    brute()
    for p,N,K in [(2,3,3),(3,2,2),(2,1,3),(5,1,2)]:
        D, trace = source(p,N,K)
        minimum, loop = [], []
        for k in range(1,K+2):
            f, z = [1]*(2*D+1), [residue(t,p**k) for t in trace]
            # Feasibility is monotone by padding with a zero state since z_0 is omitted.
            lo, hi = 0, D
            while lo < hi:
                d = (lo+hi)//2
                if feasible(f,z,D,d,p,k):
                    hi = d
                else:
                    lo = d+1
            assert feasible(f,z,D,lo,p,k) and not feasible(f,z,D,lo-1,p,k)
            assert lo == (1 if k == 1 else 1+N*p**min(k,K))
            minimum.append(lo)
            r = 1 if k==1 else (1+(N-1)*p**k if k<=K else D)
            assert feasible([],z,D,r,p,k) and not feasible([],z,D,r-1,p,k)
            loop.append(r)
        print(f"Closure. p={p}, N={N}, K={K}, joint {minimum}, loops {loop}.")
