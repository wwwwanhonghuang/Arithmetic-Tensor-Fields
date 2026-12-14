"""Exact controls for the three-detector manuscript. Standard library, no float comparisons."""
from itertools import product
from math import comb, prod


def optimal_numerator(n):
    # Uniform and target pattern masses are (2,6,1)/9 and (72,228,43)/343.
    powers = {a: [a**j for j in range(n+1)] for a in (2, 6, 72, 228, 43)}
    den_u, den_t = 9**n, 343**n
    score = 0
    for i in range(n+1):
        count = comb(n, i)
        for j in range(n-i+1):
            k = n-i-j
            tu = den_t * powers[2][i] * powers[6][j]
            tt = den_u * powers[72][i] * powers[228][j] * powers[43][k]
            score += count * max(tu, tt)
            count = count * k // (j+1)
    return score, 2 * den_u * den_t


def nonreturning():
    # At n=L=1 and M=4, 3T modulo four has the three values below.
    tri = list(product(range(3), repeat=3))
    target = [sum(prod(1 if x == c else 2 for x in v) for c in range(3)) % 4 for v in tri]
    if any(t != {1: 1, 2: 2, 3: 0}[len(set(v))] for v, t in zip(tri, target)):
        raise ArithmeticError("incorrect cell classification")
    vectors = [v for v in product(range(4), repeat=3) if sum(v) % 4 == 1]
    factors = [tuple(x*y*z % 4 for x, y, z in product(a, b, c))
               for a, b, c in product(vectors, repeat=3)]
    # The two scaled weights must sum to 3. Up to swapping, one is 3 or 1.
    best = []
    for odd in (3, 1):
        even_terms = {tuple((3-odd)*x % 4 for x in f) for f in factors}
        distance = 27
        for f in factors:
            wanted = tuple((t-odd*x) % 4 for t, x in zip(target, f))
            distance = min(distance, min(sum(x != y for x, y in zip(wanted, g)) for g in even_terms))
        best.append(distance)
    return best


def main():
    for n, digits in ((305, 66648730), (306, 66674403)):
        a, b = optimal_numerator(n)
        if a * 10**8 // b != digits or (3*a >= 2*b) != (n == 306):
            raise ArithmeticError("incorrect optimal testing threshold")
    print("II: at one step, optimal equal-prior success first reaches 2/3 at 306 triples.")
    if nonreturning() != [14, 8]:
        raise ArithmeticError("incorrect nonreturning control")
    print("II: n=L=1 modulo four, two shared labels need at least eight changed cells.")


if __name__ == "__main__":
    main()
