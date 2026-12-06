"""Report all admissible primes and uncovered classes within a finite search bound."""

import argparse
import json
from math import gcd, isqrt
from pathlib import Path

from bad_primes import primes_upto
from p7_exponent_refinement import compact_primes, is_prime, nonresidue_classes, write_certificate


def scan(seed, period, prime_limit):
    if seed < 1 or not is_prime(period) or prime_limit < 2:
        raise ValueError("Expected a positive seed, prime period, and prime limit of at least 2")
    remaining = set(range(1, period))
    admissible = []
    # If 25**seed has prime order q, then q divides (p - 1) / 2.
    stride = 2 * period
    for candidate in range(stride + 1, prime_limit + 1, stride):
        power = pow(25, seed, candidate)
        if power <= 1 or pow(power, period, candidate) != 1 or not is_prime(candidate):
            continue
        admissible.append(candidate)
        remaining.difference_update(nonresidue_classes(candidate, power, remaining))
    return {
        "seed": seed,
        "period": period,
        "prime_limit": prime_limit,
        "admissible_primes": admissible,
        "remaining_nonzero": sorted(remaining),
    }


def group_orders(result):
    seed, period = result["seed"], result["period"]
    if seed % period == 0:
        raise ValueError("Grouping by d requires a prime period that does not divide the seed")
    small_divisors = {d for d in range(1, isqrt(seed) + 1) if seed % d == 0}
    divisors = sorted(small_divisors | {seed // d for d in small_divisors})
    groups = {d: [] for d in divisors}
    for prime in result["admissible_primes"]:
        d = next(d for d in divisors if pow(25, d * period, prime) == 1)
        groups[d].append(prime)

    classes = range(1, period)
    masks = {}
    for d, primes in groups.items():
        if primes:
            masks[d] = set().union(*(nonresidue_classes(p, pow(25, seed, p), classes) for p in primes))
    recorded = set()
    rows = []
    for d, mask in masks.items():
        rows.append({"order_factor": d, "primes": groups[d], "excluded_count": len(mask),
                     "newly_excluded": sorted(mask - recorded)})
        recorded.update(mask)
    smallest = None
    for b in divisors:
        combined = set().union(*(mask for d, mask in masks.items() if b % d == 0))
        if len(combined) == period - 1:
            smallest = b
            break
    return {"groups": rows, "smallest_full_seed": smallest}


def scan_projection(seed, target, cofactor, primes, prime_limit):
    period = cofactor * target
    classes = [j for j in range(1, period) if j % target]
    remaining = set(classes)
    witnesses = []
    first_complete = None
    for prime in primes:
        if gcd((prime - 1) // 2, period) == 1:
            continue
        power = pow(25, seed, prime)
        if power <= 1 or pow(power, period, prime) != 1:
            continue
        excluded = nonresidue_classes(prime, power, remaining)
        if excluded:
            witnesses.append({"prime": prime})
            remaining.difference_update(excluded)
        if not remaining:
            first_complete = prime
            break
    if first_complete is not None:
        used = compact_primes(seed, period, witnesses, classes)
    else:
        used = [row["prime"] for row in witnesses]
    return {"period": period, "prime_limit": prime_limit, "first_complete_at_prime": first_complete,
            "witness_primes": used, "remaining_target_classes": sorted(remaining)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=93)
    parser.add_argument("--periods", type=int, nargs="+", default=(53, 59, 61, 67))
    parser.add_argument("--prime-limit", type=int, default=10_000_000)
    parser.add_argument("--also", type=int, nargs=3, action="append", default=[],
                        metavar=("SEED", "PERIOD", "LIMIT"))
    parser.add_argument("--by-order", action="store_true", help="group witnesses by exact order of 25")
    parser.add_argument("--compare-cofactors", type=int, nargs="+", default=[], metavar="H",
                        help="compare exclusion of classes not divisible by q at periods H*q")
    parser.add_argument("--compare-prime-limit", type=int, default=2_000_000)
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    cases = [(args.seed, period, args.prime_limit) for period in args.periods]
    cases.extend(tuple(case) for case in args.also)
    if any(h < 1 for h in args.compare_cofactors) or args.compare_prime_limit < 2:
        parser.error("Expected positive comparison cofactors and a comparison prime limit of at least 2")
    try:
        results = [scan(*case) for case in cases]
        primes = primes_upto(args.compare_prime_limit) if args.compare_cofactors else []
        for row in results:
            if args.by_order:
                row.update(group_orders(row))
            if args.compare_cofactors:
                row["projection_comparison"] = [scan_projection(row["seed"], row["period"], h, primes,
                                                                  args.compare_prime_limit)
                                                for h in args.compare_cofactors]
    except ValueError as error:
        parser.error(str(error))
    result = json.dumps(results, indent=2)
    if args.out:
        write_certificate(args.out, result)
    print(result)
