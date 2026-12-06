"""Compute congruence classes of k excluding D_(3*25^k + 1) from squares."""

import argparse
import json
from math import gcd, lcm

from common import D_mod, derangements_upto


PRIMES = (7, 17, 19, 29, 43)


def prime_classes(prime):
    squared_residues = {x * x % prime for x in range(prime)}
    power, k = 1, 0
    excluded = []
    while True:
        index = (3 * power + 1) % prime
        # F_n = (-1)^n D_n is periodic; the target index n is even.
        residue = (-1) ** index * D_mod(index, prime) % prime
        if residue not in squared_residues:
            excluded.append(k)
        k += 1
        power = 25 * power % prime
        if power == 1:
            return {"prime": prime, "period": k, "excluded": excluded}


def certificate():
    rows = [prime_classes(prime) for prime in PRIMES]
    period = lcm(*(row["period"] for row in rows))
    remaining = [k for k in range(period)
                 if all(k % row["period"] not in row["excluded"] for row in rows)]
    return {"prime_classes": rows, "period": period,
            "excluded_count": period - len(remaining), "remaining": remaining}


def offset_scan():
    """Find cofactor divisors with prime factors absent from the original M."""
    derangements = derangements_upto(22)
    hits = []
    for c in range(2, 25):
        for k in range(1, 21):
            squared = 25 ** k
            q = 3 * squared - c
            factor = gcd(derangements[c - 2], q) // gcd(c - 3, q)
            modulus = (3 * squared + 1) * (3 * squared - 1) * (squared - 1) // 4
            while (shared := gcd(factor, modulus)) > 1:
                factor //= shared
            if factor > 1:
                hits.append({"c": c, "k": k, "factor": factor})
    return hits


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--offsets", action="store_true", help="scan for new factors of the cofactor")
    args = parser.parse_args()
    print(json.dumps(offset_scan() if args.offsets else certificate(), indent=2))
