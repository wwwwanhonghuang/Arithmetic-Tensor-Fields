"""Exact finite checks of the pulse constructions. No inference at infinite depth."""
from fractions import Fraction as F
from math import gcd


def residue(x, m):
    return x.numerator * pow(x.denominator, -1, m) % m


def sharp(k):
    # Directly find the first odd b admitting reduced |a| < b and a/b = 2 mod 2^k.
    m = 2**k
    for b in range(1, m + 2, 2):
        hits = [a for a in range(1-b,b) if (a-2*b)%m == 0 and gcd(a,b)==1]
        if hits:
            assert 2*b-m in hits
            assert 3*b > m >= 3*(b-2)
            return F(2*b-m,b)
    raise AssertionError(k)


def check(k, period, alpha):
    m, eps = 1<<k, F(1,16)
    Q = 1 + m * (1 + int(2/eps)//m)
    assert Q > 2/eps and Q % m == 1 and eps <= F(1,period)
    b = alpha.denominator
    largest = [0,0]
    for n in range(129):
        target = int(n%period == 0)
        base = F(Q-1,Q)*target
        # A one-coordinate exponential, or a length-k nilpotent shift.
        a = base + alpha**n/Q
        # The second denominator must be large enough even for the final transient.
        R = 1 + m * 32
        c = F(R-1,R)*target + (F(2**n,R) if n < k else 0)
        for i,u in enumerate((a,c)):
            assert abs(u-target) < eps and residue(u,m)==pow(2,n,m)
            largest[i] = max(largest[i],u.denominator.bit_length())
        assert a.denominator % b**n == 0 and (Q*b**n)%a.denominator == 0
        assert R%c.denominator == 0
        if n >= k:
            assert c == F(R-1,R)*int((n+period)%period == 0)
    return largest


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit("Enable assertions")
    print('k   a/b   widths at L=3   max denominator bits at L=3 through n=128')
    for k in range(1,11):
        ratio = sharp(k)
        for L in (1,2,3,5,8,16):
            sizes = check(k,L,ratio)
            if L == 3:
                print(k,ratio,L+1,L+k,*sizes)
    print('7740 pairs checked. Output denominators differ from stored parameter costs.')
