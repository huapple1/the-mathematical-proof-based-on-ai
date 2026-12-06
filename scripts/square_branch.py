"""Apply the general near-divisor test to even indices n > 4."""

import argparse
import json
from functools import cache
from math import gcd, isqrt, prod
from pathlib import Path

from bad_primes import primes_upto
from common import is_bad_prime
from p7_near_divisors import possible_offsets, recurrence_block


def factorization(value, primes):
    factors = []
    for prime in primes:
        if prime * prime > value:
            break
        exponent = 0
        while value % prime == 0:
            value //= prime
            exponent += 1
        if exponent:
            factors.append((prime, exponent))
    if value > 1:
        factors.append((value, 1))
    return factors


def scan(limit):
    primes = primes_upto(isqrt(limit))
    bad_prime = cache(is_bad_prime)
    counts = {"even_indices": 0, "n_mod_8_pass": 0, "n_minus_3_pass": 0, "squarefree_support_pass": 0}
    groups = {}
    near_survivors = []
    square_indices = []
    index, normalized = 0, 1

    for n in range(6, limit + 1, 2):
        counts["even_indices"] += 1
        if n % 8 not in (4, 6):
            continue
        counts["n_mod_8_pass"] += 1
        if any(p % 8 not in (1, 3) for p, _ in factorization(n - 3, primes)):
            continue
        counts["n_minus_3_pass"] += 1
        odd_exponent_primes = [p for p, e in factorization(n - 1, primes) if e % 2]
        if not all(bad_prime(p) for p in odd_exponent_primes):
            continue
        counts["squarefree_support_pass"] += 1
        s = prod(odd_exponent_primes)
        v = isqrt((n - 1) // s)
        group = groups.setdefault(s, {"tested": 0, "v_divisible_by_3": 0})
        group["tested"] += 1
        group["v_divisible_by_3"] += v % 3 == 0

        multiplier, constant = recurrence_block(index + 1, n - 2, int)
        normalized = multiplier * normalized + constant
        index = n - 3
        # n - 3 is odd, so D_(n-3) = -F_(n-3).
        quotient, remainder = divmod(-normalized, s)
        if remainder:
            raise ArithmeticError(f"Squarefree support did not imply s | D_(n-3) for n={n}")
        prefactor = n * (n - 2) // 4
        product = prefactor * quotient
        modulus = prefactor * ((n - 4) // gcd(3, n - 4))
        if product % modulus or gcd(modulus, v) != 1:
            raise ArithmeticError(f"Unexpected near-divisor modulus at n={n}")
        root = isqrt(product)
        offsets = possible_offsets(root % modulus, modulus, v)
        if offsets:
            near_survivors.append({"n": n, "s": s, "v": v, "offsets": offsets})
            if any((root - j) * (root - j + v) == product for j in offsets):
                square_indices.append(n)

    return {"limit": limit, "counts": counts, "squarefree_groups": groups,
            "near_survivors": near_survivors, "square_indices": square_indices}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=10000, help="largest index n to test")
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    result = json.dumps(scan(args.limit), indent=2)
    print(result)
    if args.out:
        args.out.write_text(result + "\n", encoding="utf-8")
