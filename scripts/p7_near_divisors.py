"""Check the square branch using a known divisor of W_+ W_-."""

import argparse
import json
from math import isqrt
from pathlib import Path


def scan(limit):
    index, derangement = 0, 1
    tested = 0
    survivors = []
    first_case = None

    for v in range(5, limit + 1, 2):
        if v % 3 == 0:
            continue
        n = 3 * v * v + 1
        for j in range(index + 1, n - 2):
            derangement = j * derangement + (-1 if j % 2 else 1)
        index = n - 3

        two_ab = n * (n - 2) // 4
        quotient, remainder = divmod(derangement, 3 * (v * v - 1))
        if remainder:
            raise ArithmeticError(f"n - 4 does not divide D_{{n-3}} for v={v}")
        modulus = two_ab * (v * v - 1)
        root_residue = isqrt(modulus * quotient) % modulus

        offsets = []
        for offset in range((v + 1) // 2):
            d_residue = (root_residue - offset) % modulus
            if d_residue * (d_residue + v) % modulus == 0:
                offsets.append(offset)

        row = {
            "v": v,
            "modulus": modulus,
            "floor_sqrt_N_mod_modulus": root_residue,
            "surviving_offsets": offsets,
        }
        if first_case is None:
            first_case = row
        if offsets:
            survivors.append(row)
        tested += 1

    return {
        "limit": limit,
        "tested_v": tested,
        "first_case": first_case,
        "survivor_count": len(survivors),
        "survivors": survivors,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=200, help="largest v to test")
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    result = json.dumps(scan(args.limit), indent=2)
    print(result)
    if args.out:
        args.out.write_text(result + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
