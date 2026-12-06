"""Build a divisibility certificate for a possible square in the five-power family."""

import argparse
import json
from math import isqrt
from pathlib import Path

from bad_primes import primes_upto
from common import D_mod
from p7_five_power_classes import certificate, prime_classes


BASE_REFINEMENT_PRIMES = (37, 73, 113, 127, 313, 337)
MULTIPLIERS = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29)


def nonresidue_classes(prime, power, classes):
    """Find indices at which the normalized derangement is a nonresidue."""
    indices = sorted(((3 * pow(power, j, prime) + 1) % prime, j) for j in classes)
    index, value = 0, 1
    excluded = []
    for target, j in indices:
        for i in range(index + 1, target + 1):
            value = (1 - i * value) % prime
        index = target
        if pow(value, (prime - 1) // 2, prime) == prime - 1:
            excluded.append(j)
    return sorted(excluded)


def refine_divisor(divisor, primes):
    """Find one multiplier for which every nonzero class has a witness."""
    remaining = {r: set(range(1, r)) for r in MULTIPLIERS}
    witnesses = {r: [] for r in MULTIPLIERS}

    for prime in primes:
        power = pow(25, divisor, prime)
        if power <= 1:
            continue
        for multiplier in MULTIPLIERS:
            if pow(power, multiplier, prime) != 1:
                continue
            excluded = nonresidue_classes(prime, power, remaining[multiplier])
            if excluded:
                witnesses[multiplier].append({"prime": prime, "excluded": excluded})
                remaining[multiplier].difference_update(excluded)
            if not remaining[multiplier]:
                return {"divisor": divisor, "multiplier": multiplier, "witnesses": witnesses[multiplier]}
            break  # A nontrivial power cannot have two distinct prime orders.
    return None


def refinement_certificate(prime_limit):
    base = certificate()
    period = base["period"]
    remaining = set(base["remaining"])
    base_refinement = []
    for prime in BASE_REFINEMENT_PRIMES:
        row = prime_classes(prime)
        if period % row["period"]:
            raise ArithmeticError(f"The period for {prime} does not divide {period}")
        excluded = [k for k in sorted(remaining) if k % row["period"] in row["excluded"]]
        base_refinement.append({"prime": prime, "period": row["period"], "excluded": excluded})
        remaining.difference_update(excluded)
    if remaining != {0}:
        raise ArithmeticError("The base refinement must leave exactly the zero class")

    primes = [p for p in primes_upto(prime_limit) if p > 2 and p != 5]
    divisor = period
    refinements = []
    while step := refine_divisor(divisor, primes):
        refinements.append(step)
        divisor *= step["multiplier"]
    return {
        "base_period": period,
        "base_refinement": base_refinement,
        "prime_limit_for_lifts": prime_limit,
        "searched_multipliers": MULTIPLIERS,
        "refinements": refinements,
        "necessary_divisor": divisor,
    }


def verify_witnesses(witnesses, step, period, remaining):
    for row in witnesses:
        prime = row["prime"]
        if prime < 3 or any(prime % i == 0 for i in range(2, isqrt(prime) + 1)):
            raise ValueError(f"Invalid witness prime: {prime}")
        if pow(25, step * period, prime) != 1:
            raise ValueError(f"Wrong period for witness prime {prime}")
        excluded = set(row["excluded"])
        if not excluded or not excluded <= remaining:
            raise ValueError(f"Unexpected classes for witness prime {prime}")
        for j in excluded:
            index = (3 * pow(25, step * j, prime) + 1) % prime
            value = (-1) ** index * D_mod(index, prime) % prime
            if pow(value, (prime - 1) // 2, prime) != prime - 1:
                raise ValueError(f"Class {j} has no nonresidue at prime {prime}")
        remaining.difference_update(excluded)


def verify_refinement(data):
    base = certificate()
    divisor = base["period"]
    remaining = set(base["remaining"])
    if divisor != data["base_period"]:
        raise ValueError("Wrong base period")
    verify_witnesses(data["base_refinement"], 1, divisor, remaining)
    if remaining != {0}:
        raise ValueError("An unexpected base class remains")
    for row in data["refinements"]:
        multiplier = row["multiplier"]
        if row["divisor"] != divisor or multiplier <= 1:
            raise ValueError("Broken divisibility chain")
        remaining = set(range(1, multiplier))
        verify_witnesses(row["witnesses"], divisor, multiplier, remaining)
        if remaining:
            raise ValueError(f"Uncovered classes modulo {divisor * multiplier}")
        divisor *= multiplier
    if divisor != data["necessary_divisor"]:
        raise ValueError("The reported divisor does not match the chain")
    return divisor


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prime-limit", type=int, default=1000000)
    parser.add_argument("--out", type=Path)
    parser.add_argument("--verify", type=Path, help="check an existing certificate without searching")
    args = parser.parse_args()
    if args.verify:
        divisor = verify_refinement(json.loads(args.verify.read_text(encoding="utf-8")))
        print(f"Verified necessary divisor: {divisor}")
    else:
        result = json.dumps(refinement_certificate(args.prime_limit), indent=2)
        print(result)
        if args.out:
            args.out.write_text(result + "\n", encoding="utf-8")
