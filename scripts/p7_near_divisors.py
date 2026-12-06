"""Check the square branch using a known divisor of W_+ W_-."""

import argparse
import json
from math import isqrt, prod
from pathlib import Path


EXTRA_PRIME_CLASSES = {11: 1, 13: 12, 37: 16, 41: 31, 53: 38, 103: 7, 109: 80}


def recurrence_block(start, stop, integer):
    """Compose F_j = 1 - j F_{j-1} for start <= j < stop."""
    if stop - start <= 32:
        multiplier, constant = integer(1), integer(0)
        for j in range(start, stop):
            multiplier *= -j
            constant = 1 - j * constant
        return multiplier, constant
    middle = (start + stop) // 2
    left_multiplier, left_constant = recurrence_block(start, middle, integer)
    right_multiplier, right_constant = recurrence_block(middle, stop, integer)
    return right_multiplier * left_multiplier, right_multiplier * left_constant + right_constant


def candidates(limit, five_powers):
    if five_powers:
        v = 5
        while v <= limit:
            yield v
            v *= 5
    else:
        yield from (v for v in range(5, limit + 1, 2) if v % 3)


def extra_factor(v):
    squared = v * v
    power_of_three = 27 if squared % 9 == 7 else 9
    return power_of_three * prod(p for p, residue in EXTRA_PRIME_CLASSES.items() if squared % p == residue)


def possible_offsets(root_residue, modulus, v):
    offsets = []
    for offset in range((v + 1) // 2):
        d_residue = (root_residue - offset) % modulus
        if d_residue * (d_residue + v) % modulus == 0:
            offsets.append(offset)
    return offsets


def scan(limit, *, five_powers=False, expanded_modulus=False, integer=int, square_root=isqrt):
    index, normalized = 0, integer(1)
    tested = 0
    survivors = []
    first_case = None
    cases = []
    base_survivors = []

    for v in candidates(limit, five_powers):
        n = 3 * v * v + 1
        multiplier, constant = recurrence_block(index + 1, n - 2, integer)
        normalized = multiplier * normalized + constant
        index = n - 3

        two_ab = n * (n - 2) // 4
        factor = extra_factor(v) if expanded_modulus else 1
        # The current index n - 3 is odd, so D_(n-3) = -F_(n-3).
        quotient, remainder = divmod(-normalized, 3 * (v * v - 1) * factor)
        if remainder:
            raise ArithmeticError(f"Expected cofactor divisibility fails for v={v}")
        base_modulus = two_ab * (v * v - 1)
        modulus = base_modulus * factor
        root_residue = int(square_root(modulus * quotient) % modulus)

        offsets = possible_offsets(root_residue, modulus, v)
        row = {
            "v": v,
            "modulus": modulus,
            "floor_sqrt_N_mod_modulus": root_residue,
            "surviving_offsets": offsets,
        }
        if expanded_modulus:
            base_offsets = possible_offsets(root_residue, base_modulus, v)
            row["base_surviving_offsets"] = base_offsets
            if base_offsets:
                base_survivors.append(v)
        if five_powers:
            cases.append(row)
        if first_case is None:
            first_case = row
        if offsets:
            survivors.append(row)
        tested += 1

    result = {
        "limit": limit,
        "tested_v": tested,
        "first_case": first_case,
        "survivor_count": len(survivors),
        "survivors": survivors,
    }
    if five_powers:
        result["cases"] = cases
    if expanded_modulus:
        result["base_survivors"] = base_survivors
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=200, help="largest v to test")
    parser.add_argument("--five-powers", action="store_true", help="test v = 5^k only")
    parser.add_argument("--expanded-modulus", action="store_true", help="include the extra known cofactor divisor")
    parser.add_argument("--gmp", action="store_true", help="use the optional gmpy2 library for exact arithmetic")
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    integer, square_root = int, isqrt
    if args.gmp:
        try:
            import gmpy2
        except ImportError:
            parser.error("--gmp requires gmpy2")
        integer, square_root = gmpy2.mpz, gmpy2.isqrt
    data = scan(
        args.limit,
        five_powers=args.five_powers,
        expanded_modulus=args.expanded_modulus,
        integer=integer,
        square_root=square_root,
    )
    result = json.dumps(data, indent=2)
    print(result)
    if args.out:
        args.out.write_text(result + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
