"""Shared arithmetic for the OEIS A000166 (derangement) research project.

All functions are exact (Python big integers) and dependency-free except
the standard library.  Kept intentionally small so every experiment is
reproducible with plain `python3 scripts/<name>.py`.

Definitions
-----------
D_n  : derangement numbers, D_0 = 1, D_n = n*D_{n-1} + (-1)^n.
K(p) : left factorial, sum_{r=0}^{p-1} r!   (OEIS A003422).
A "bad prime" p satisfies K(p) == 1 (mod p), equivalently D_{p-1} == 1 (mod p).
For a bad prime, q = (K(p) - 1)/p mod p is the second-order Kurepa quotient
(P4 asserts q != 1 for every p > 3).
"""


def derangements_upto(n):
    """Return [D_0, ..., D_n] as exact integers."""
    D = [1, 0]
    for k in range(2, n + 1):
        D.append(k * D[-1] + (1 if k % 2 == 0 else -1))
    return D


def D_mod(n, m):
    """D_n modulo m, computed in O(n) with no big-integer growth."""
    if n == 0:
        return 1 % m
    x, y = 1 % m, 0 % m  # x = D_0, y = D_1
    for k in range(2, n + 1):
        x, y = y, (k * y + (1 if k % 2 == 0 else -1)) % m
    return y % m


def K_mod(p, m):
    """Left factorial K(p) = sum_{r=0}^{p-1} r! modulo m."""
    f = 1 % m
    total = 1 % m  # r = 0 term
    for r in range(1, p):
        f = f * r % m
        total = (total + f) % m
    return total


def vp(x, p):
    """p-adic valuation of a nonzero integer x."""
    v = 0
    x = abs(x)
    while x and x % p == 0:
        x //= p
        v += 1
    return v


def jacobi(a, n):
    """Jacobi symbol (a/n) for odd positive n; 0 if gcd(a, n) > 1."""
    n = int(n)
    a = int(a) % n
    t = 1
    while a != 0:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                t = -t
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3:
            t = -t
        a %= n
    return t if n == 1 else 0


def is_bad_prime(p):
    """p is bad iff K(p) == 1 (mod p), equivalently D_{p-1} == 1 (mod p)."""
    return K_mod(p, p) == 1 % p


def kurepa_q(p):
    """For a bad prime p, return q = (K(p)-1)/p mod p (P4: q != 1)."""
    if not is_bad_prime(p):
        return None
    Kp2 = K_mod(p, p * p)
    return ((Kp2 - 1) // p) % p


def legendre(a, p):
    """Legendre symbol for odd prime p."""
    return jacobi(a, p)
