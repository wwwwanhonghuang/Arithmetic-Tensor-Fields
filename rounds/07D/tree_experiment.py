"""Exact synthetic interpreter contrast for Paper IX. Python 3.10+, no dependencies.

By default prints the reproducible report. --csv PATH also writes counts stratified
by the split, final number of leaves, embedding depth and total tree height.
"""
import argparse
import csv
from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import comb

MOD, TOL = 16, Q(1, 16)
AB, BC = "((aa)a)", "(a(aa))"
SPLITS = ("reference", "depth", "size", "both")
METRICS = ("C_full", "S_full", "S_count", "S_local", "S_right", "S_round", "S_damped")


def check(ok, message):
    if not ok:
        raise AssertionError(message)


@lru_cache(None)
def trees(n):
    """All ordered full binary trees with n leaves, each exactly once."""
    if n == 1:
        return ("a",)
    return tuple("(" + t + u + ")" for i in range(1, n)
                 for t in trees(i) for u in trees(n - i))


def inspect(tree):
    depth = n = height = 0
    left = right = None
    for ch in tree:
        if ch == "a":
            if not n:
                left = depth
            right = depth
            height = max(height, depth)
            n += 1
        else:
            depth += 1 if ch == "(" else -1
        check(depth >= 0, tree)
    check(depth == 0 and left is not None, tree)
    return n, height, left, right


def states(tree):
    """Postorder evaluation of three separate devices, vector pairs + common w."""
    stack = []
    for ch in tree:
        if ch == "a":
            stack.append(((0, 1), (1, 0), (1, 0), Q(3, 17)))
        elif ch == ")":
            (c, d), (i, j), (p, q), y = stack.pop()
            (a, b), (e, f), (g, h), x = stack.pop()
            stack.append(((a*c + b*d, a*d + b*c),
                          (f*(i+j), e*(i+j)),
                          ((g+h)*q, (g+h)*p), x*y))
    check(len(stack) == 1, tree)
    return stack.pop()


def residue(u, m):
    check(u.denominator % 2 == 1, "even denominator")
    return (u.numerator * pow(u.denominator, -1, m)) % m


def joint(u, target, histories, m=MOD):
    return abs(u - target) < TOL and residue(u, m) == histories % m


def lift(h, w):
    return (16*h + w)/17


def classify(n, depth):
    return SPLITS[(n > 8)*2 + (depth > 2)]


def main(path):
    # Independent history count by iterating all leaf-colour tuples for each length.
    count = {n: sum(1 for _ in product(range(3), repeat=n)) for n in range(4, 13)}
    results = defaultdict(Counter)
    cells = defaultdict(Counter)
    by_depth = Counter()
    seen = set()
    low = Counter()
    worst = Q(0)
    height_ranges = defaultdict(set)
    for q in range(2, 11):
        contexts = trees(q)
        check(len(set(contexts)) == len(contexts) == comb(2*q-2, q-1)//q, q)
        for ctx in contexts:
            d = ctx.index("a")
            n = q+2
            split = classify(n, d)
            a, b = (ctx.replace("a", bracket, 1) for bracket in (AB, BC))
            ma, mb = inspect(a), inspect(b)
            check(ma[:2] == mb[:2] and ma[0] == n, "unmatched size or height")
            check(ma[2:] == (d+2, mb[3]) and mb[2] == d+1, "unexpected paths")
            check(not ({a, b} & seen) and a != b, "tree reused")
            seen.update((a, b))
            by_depth[n, d] += 1
            height = ma[1]
            height_ranges[split].add(height)
            pair = Counter(pairs=1, trees=2)
            for tree, (_, _, left, right) in ((a, ma), (b, mb)):
                c, s, r, w = states(tree)
                hc, hs, hr = int(n % 2 == 0), int(left % 2 == 0), int(right % 2 == 0)
                check((c, s, r) == tuple((v, 1-v) for v in (hc, hs, hr)), tree)
                f = count[n]
                check(w == Q(f, 17**n), "history mismatch")
                uc, us = lift(c[0], w), lift(s[0], w)
                # The privileged local rule sees the bracket, ignoring its embedding.
                local = int(tree.startswith(AB, tree.index("a")-2))
                check(local == int(tree == a), "incorrect local bracket")
                scores = (uc, us, uc, lift(local, w), lift(r[0], w), Q(round(us)), w)
                for i, (metric, score) in enumerate(zip(METRICS, scores)):
                    target = hc if i == 0 else hs
                    pair[metric] += int(joint(score, target, f))
                    if metric != "S_round":
                        check(residue(score, MOD) == f % MOD, metric)
                for u, h in ((uc, hc), (us, hs)):
                    check(u.denominator == 17**(n+1), "wrong denominator")
                    worst = max(worst, abs(u - h))
                # Explicit width-two controls for the lower precisions.
                short_c = Q(64*c[0] + (1 if c[0] else 3), 65)
                short_s = Q(64*s[0] + 1, 65)
                for k in (1, 2, 3, 4):
                    low["C", k] += int(joint(short_c, hc, f, 2**k))
                    low["S", k] += int(joint(short_s, hs, f, 2**k))
                check(abs(round(us)-hs) == 0 and residue(w, MOD) == f % MOD, tree)
            check(pair["C_full"] == pair["S_full"] == 2, "positive control")
            check(pair["S_count"] == pair["S_right"] == pair["S_damped"] == 1, "pair")
            check(pair["S_local"] == 2*(d % 2 == 0), "local rule")
            check(pair["S_round"] == int(n % 4 == 0), "rounding control")
            results[split].update(pair)
            cells[split, n, d, height].update(pair)

    # The right siblings of the left spine form an ordered forest with n-3 leaves.
    for n in count:
        m = n-3
        for d in range(1, m+1):
            check(by_depth[n, d]*(2*m-d) == d*comb(2*m-d, m), (n, d))
    total = sum((results[split] for split in SPLITS), Counter())
    check(total["trees"] == len(seen) == 2*total["pairs"], "duplicate")
    check(worst <= Q(1, 17) < TOL, "strict error")
    check(all(low["C", k] == len(seen) for k in (1, 2, 3)) and
          low["S", 1] == len(seen) > low["S", 2] and low["C", 4] < len(seen), "low")
    print("Paper IX | ordered full binary trees | 4..12 leaves | modulus 16 | strict error < 1/16")
    print("Each metric counts trees satisfying both tests. Two trees per matched context.")
    print("split pairs trees", *METRICS)
    for key, row in [(s, results[s]) for s in SPLITS] + [("total", total)]:
        print(key, row["pairs"], row["trees"], *(row[m] for m in METRICS))
    print("Full tree heights by split")
    for split in SPLITS:
        print(split, *sorted(height_ranges[split]))
    print("Pair counts by embedding depth (1..9)")
    print(*(sum(by_depth[n, d] for n in count) for d in range(1, 10)))
    print("Width-two fixed constructions, joint successes at k = 1, 2, 3, 4")
    for name in "CS":
        print(name, *(low[name, k] for k in (1, 2, 3, 4)))
    print("Maximum real error over both full devices:", worst)
    print("Maximum denominator bits per full scalar:", (17**13).bit_length())
    print("Distinct (split,n,d,height) cells:", len(cells))
    print("All combinatorial, arithmetic, pairing and baseline checks passed.")
    if path is not None:
        with open(path, "w", encoding="utf8", newline="") as stream:
            writer = csv.writer(stream, lineterminator="\n")
            fields = ("pairs", "trees", *METRICS)
            writer.writerow(("split", "n", "d", "height", *fields))
            for key, cell in sorted(cells.items()):
                writer.writerow((*key, *(cell[f] for f in fields)))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", help="write a cell-level summary to this path")
    main(parser.parse_args().csv)
