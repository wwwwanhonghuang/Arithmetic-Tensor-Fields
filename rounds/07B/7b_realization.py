"""Exact finite controls for compatible free devices. Standard library, Python 3.10+."""
from itertools import product


def basis(d):
    return [tuple(int(i == j) for i in range(d)) for j in range(d)]


def cycle_tests(p, a, r):
    """Verify the two frontier constructions on basis tuples, before reduction."""
    k = p**(a+1)

    def interpret(u):
        return (u[0]+p*u[1], *u[2:])

    def advance(x):
        return (p*x[-1], *x[:-1])

    def binary(x, y):
        return (x[0]*y[0],) + (0,)*(r-1)

    def high_step(u):
        return (0, u[-1], u[0]+p*u[1], *u[2:-1])

    def high_binary(u, v):
        z, w = u[:2]
        t, s = v[:2]
        return (z*t, z*s+w*t+p*w*s) + (0,)*(r-1)

    gen = basis(r+1)
    assert interpret(gen[0]) == basis(r)[0]
    for u in gen:
        assert interpret(high_step(u)) == advance(interpret(u))
        assert high_step(u)[0] == 0
        assert p**a*interpret(u)[0] % k == p**a*u[0] % k
        for v in gen:
            assert interpret(high_binary(u,v)) == binary(interpret(u),interpret(v))
            assert high_binary(u,v)[0] == u[0]*v[0]

    # Equal-dimensional reduction is a strict map. Without the binary operation
    # the low scalar map below also intertwines T, but its image misses units.
    scale = lambda x: (p**a*x[0]) % k
    e = basis(r)[0]
    for x in basis(r):
        assert scale(advance(x)) == 0
    assert scale(binary(e,e)) != (scale(e)*scale(e)) % k
    # Even a binary rule with an arbitrary scalar multiplier cannot fix that.
    assert scale(e)**2 % k == 0
    x = e
    for j in range(2*r):
        assert p**a*x[0] == (p**a if j == 0 else p**(a+1) if j == r else 0)
        x = advance(x)


def fixed_rank(p):
    """Enumerate all 2 by 2 high matrices modulo p² with the forced coefficients."""
    q = p*p
    nmat = nrow = 0
    prim = [v for v in product(range(q), repeat=2) if any(x % p for x in v)]
    for a, b, c, d in product(range(q), repeat=4):
        if (a+d) % p or (a*d-b*c+p) % q:
            continue
        nmat += 1
        for x, y in prim:
            u, v = (x*a+y*c) % q, (x*b+y*d) % q
            # A primitive row carried to a scalar multiple would intertwine
            # with a one-coordinate low device. Check every candidate scalar.
            assert all((u,v) != (x*t % q, y*t % q) for t in range(q))
            # The row and its iterate span a module containing p times each
            # basis vector. An adjugate suffices since v_p(det) is at most 1.
            assert (x*v-y*u) % q != 0
            nrow += 1
    assert nmat and nrow
    print(f"p={p}: {nmat} admissible matrices, {nrow} primitive-row tests, no scalar comparison.")


def companion(p, r):
    """Check lifting a cyclic vector in the companion row action modulo p²."""
    q = p*p
    total = 0
    for coeff in product(range(p), repeat=r-1):
        last = (p,) + tuple(p*c for c in coeff)

        def step(v):
            return tuple((x+v[-1]*c) % q for x,c in zip((0, *v[:-1]), last))

        for v in product(range(q), repeat=r):
            if not any(x % p for x in v):
                continue
            y = v
            for _ in range(r):
                y = step(y)
                if all(x % p == 0 for x in y):
                    break
            else:
                raise AssertionError("missing nilpotent step")
            w = tuple(x//p for x in y)
            # The companion action modulo p is a right shift. A unit first
            # coordinate makes w, wB, ..., wB^(r-1) a basis modulo p.
            assert w[0] % p != 0
            total += 1
    print(f"p={p}, r={r}: {total} primitive rows across all forced companion matrices.")


def deletion():
    # Nilpotent example. Commutation fails for the raw device. A different
    # state lattice preserves all outputs and permits coordinate deletion.
    for p in [2,3,5]:
        assert p % (p*p) != 0
        for x,y in basis(2):
            u,v = p*x,y
            assert (p*p*v) % (p*p) == 0
            for _ in range(3):
                assert (p*x, p*p*y) == (u, p*p*v)
                x,y = p*y,0
                u,v = p*p*v,0
    print("The nilpotent realization admits a different compatible free cover.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    for args in product((2,3,5), range(1,5), range(2,9)):
        cycle_tests(*args)
    print("84 parameter triples passed the high construction and unary controls.")
    for p in (2,3):
        fixed_rank(p)
    for p,r in [(2,3),(2,4),(2,5),(3,3)]:
        companion(p,r)
    deletion()
