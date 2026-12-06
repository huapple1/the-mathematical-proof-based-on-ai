"""Build a divisibility certificate for a possible square in the five-power family."""

import argparse
import json
from math import gcd, isqrt, lcm
from os import fdopen
from pathlib import Path
from tempfile import mkstemp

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


def refine_divisor(divisor, primes, multipliers=MULTIPLIERS):
    """Find one multiplier for which every nonzero class has a witness."""
    remaining = {r: set(range(1, r)) for r in multipliers}
    witnesses = {r: [] for r in multipliers}

    for prime in primes:
        power = pow(25, divisor, prime)
        if power <= 1:
            continue
        for multiplier in multipliers:
            if pow(power, multiplier, prime) != 1:
                continue
            excluded = nonresidue_classes(prime, power, remaining[multiplier])
            if excluded:
                witnesses[multiplier].append({"prime": prime, "excluded": excluded})
                remaining[multiplier].difference_update(excluded)
            if not remaining[multiplier]:
                return {"divisor": divisor, "multiplier": multiplier, "witnesses": witnesses[multiplier]}
    return None


def refinement_certificate(prime_limit, multipliers=MULTIPLIERS):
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
    while step := refine_divisor(divisor, primes, multipliers):
        refinements.append(step)
        divisor *= step["multiplier"]
    return {
        "base_period": period,
        "base_refinement": base_refinement,
        "prime_limit_for_lifts": prime_limit,
        "searched_multipliers": multipliers,
        "refinements": refinements,
        "necessary_divisor": divisor,
    }


def is_prime(value):
    return value >= 2 and all(value % i for i in range(2, isqrt(value) + 1))


def witness_power(prime, step, period):
    if prime == 2 or not is_prime(prime):
        raise ValueError(f"Invalid witness prime: {prime}")
    power = pow(25, step, prime)
    if pow(power, period, prime) != 1:
        raise ValueError(f"Wrong period for witness prime {prime}")
    return power


def verify_witnesses(witnesses, step, period, remaining):
    for row in witnesses:
        prime = row["prime"]
        power = witness_power(prime, step, period)
        excluded = set(row["excluded"])
        if not excluded or not excluded <= remaining:
            raise ValueError(f"Unexpected classes for witness prime {prime}")
        for j in excluded:
            index = (3 * pow(power, j, prime) + 1) % prime
            value = (-1) ** index * D_mod(index, prime) % prime
            if pow(value, (prime - 1) // 2, prime) != prime - 1:
                raise ValueError(f"Class {j} has no nonresidue at prime {prime}")
        remaining.difference_update(excluded)


def verify_compact_cover(cover):
    seed, period, primes = cover["seed"], cover["period"], cover["primes"]
    if seed < 1 or period < 2 or not primes or len(set(primes)) != len(primes):
        raise ValueError("Invalid compact cover parameters")
    remaining = set(range(1, period))
    for prime in primes:
        power = witness_power(prime, seed, period)
        remaining.difference_update(nonresidue_classes(prime, power, remaining))
    return seed * gcd(period, *remaining)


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
        if "cover" in row:
            cover = row["cover"]
            forced_divisor = verify_compact_cover(cover)
            if divisor % cover["seed"] or lcm(divisor, forced_divisor) != divisor * multiplier:
                raise ValueError(f"Compact cover does not imply multiplier {multiplier} at {divisor}")
        else:
            remaining = set(range(1, multiplier))
            verify_witnesses(row["witnesses"], divisor, multiplier, remaining)
            if remaining:
                raise ValueError(f"Uncovered classes modulo {divisor * multiplier}")
        divisor *= multiplier
    if divisor != data["necessary_divisor"]:
        raise ValueError("The reported divisor does not match the chain")
    return divisor


def compact_primes(seed, period, witnesses, classes=None):
    if classes is None:
        classes = range(1, period)
    exclusions = {p: set(nonresidue_classes(p, pow(25, seed, p), classes))
                  for p in (row["prime"] for row in witnesses)}
    for prime in reversed(list(exclusions)):
        others = set().union(*(hits for p, hits in exclusions.items() if p != prime))
        if len(others) == len(classes):
            del exclusions[prime]
    return list(exclusions)


def extend_certificate(data, prime_limit, multipliers, seed=None):
    divisor = verify_refinement(data)
    premise = divisor if seed is None else seed
    if premise < 1 or divisor % premise:
        raise ValueError("The seed must be a positive divisor of the current necessary divisor")
    eligible = tuple(r for r in multipliers if divisor % (premise * r))
    primes = (p for p in primes_upto(prime_limit) if p > 2 and p != 5)
    step = refine_divisor(premise, primes, eligible)
    if step is None:
        raise ValueError(f"No strengthening cover up to prime {prime_limit} for periods {multipliers}")
    if seed is not None:
        period = step["multiplier"]
        cover = {"seed": seed, "period": period, "primes": compact_primes(seed, period, step["witnesses"])}
        step = {"divisor": divisor, "multiplier": lcm(divisor, seed * period) // divisor, "cover": cover}
    step["search"] = {"prime_limit": prime_limit, "multipliers": multipliers}
    return {**data, "refinements": [*data["refinements"], step],
            "necessary_divisor": divisor * step["multiplier"]}


def write_certificate(path, result):
    descriptor, temporary = mkstemp(dir=path.parent)
    temporary = Path(temporary)
    try:
        with fdopen(descriptor, "w", encoding="utf-8") as stream:
            stream.write(result + "\n")
        temporary.replace(path)
    finally:
        temporary.unlink(missing_ok=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prime-limit", type=int, default=1000000)
    parser.add_argument("--multipliers", type=int, nargs="+", default=MULTIPLIERS,
                        help="distinct integer multipliers greater than 1 to search")
    parser.add_argument("--out", type=Path)
    parser.add_argument("--seed", type=int, help="search for a reusable cover at a divisor of the current premise")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--verify", type=Path, help="check an existing certificate without searching")
    mode.add_argument("--extend", type=Path, help="verify a certificate and append one complete cover")
    args = parser.parse_args()
    if args.seed is not None and not args.extend:
        parser.error("--seed requires --extend")
    if args.verify:
        divisor = verify_refinement(json.loads(args.verify.read_text(encoding="utf-8")))
        print(f"Verified necessary divisor: {divisor}")
    else:
        if len(set(args.multipliers)) != len(args.multipliers) or min(args.multipliers) <= 1:
            parser.error("--multipliers must contain distinct integers greater than 1")
        if args.extend:
            try:
                data = extend_certificate(json.loads(args.extend.read_text(encoding="utf-8")),
                                          args.prime_limit, args.multipliers, args.seed)
            except ValueError as error:
                parser.exit(1, f"{error}\n")
        else:
            data = refinement_certificate(args.prime_limit, args.multipliers)
        result = json.dumps(data, indent=2)
        print(result)
        if args.out:
            write_certificate(args.out, result)
