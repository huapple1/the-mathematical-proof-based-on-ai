"""Report all admissible primes and uncovered classes within a finite search bound."""

import argparse
import json
from pathlib import Path

from p7_exponent_refinement import is_prime, nonresidue_classes, write_certificate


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


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=93)
    parser.add_argument("--periods", type=int, nargs="+", default=(53, 59, 61, 67))
    parser.add_argument("--prime-limit", type=int, default=10_000_000)
    parser.add_argument("--also", type=int, nargs=3, action="append", default=[],
                        metavar=("SEED", "PERIOD", "LIMIT"))
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    cases = [(args.seed, period, args.prime_limit) for period in args.periods]
    cases.extend(tuple(case) for case in args.also)
    try:
        results = [scan(*case) for case in cases]
    except ValueError as error:
        parser.error(str(error))
    result = json.dumps(results, indent=2)
    if args.out:
        write_certificate(args.out, result)
    print(result)
