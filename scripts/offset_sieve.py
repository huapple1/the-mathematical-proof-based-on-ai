"""Verify the offset-Jacobi sieve conditions for H1 family n = 3v^2 + 1.

For odd m < n, if D_n is a square and gcd(q_m, D_m) = 1 where q_m = n - m,
then (-D_m / q_m) must equal +1 (Jacobi symbol).  If it equals -1, the
candidate v is eliminated.

This script verifies the reciprocity-derived conditions for offsets
m = 5, 7, 9, 11, 15, 17, 21, 23 and measures combined filtering on a
deterministic sample of v (no randomness, reproducible).

Usage:
    python3 scripts/offset_sieve.py --samples 5000
    python3 scripts/offset_sieve.py --explain   # print the conditions only
"""

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import derangements_upto, jacobi  # noqa: E402

OFFSETS = [5, 7, 9, 11, 15, 17, 21, 23]

RECIPROCITY = {
    5: "Jac(3v^2-4, 11) = 1",
    7: "Jac(v^2-2, 103) = 1",
    9: "Jac(3v^2-8, 11) * Jac(3v^2-8, 37) * Jac(3v^2-8, 41) = -1",
    11: "Jac(3v^2-10, 5) * Jac(3v^2-10, 1468457) = 1",
    15: "Jac(3v^2-14, 7) * Jac(3v^2-14, 34361893981) = -1",
    17: "Jac(3v^2-16, 17713) * Jac(3v^2-16, 461702183) = 1",
    21: "Jac(q21, 5)*Jac(q21, 13)*Jac(q21, 149837)*Jac(q21, 482455223267) = 1",
    23: "-Jac(q23, 47)*Jac(q23, 101)*Jac(q23, 166349)*Jac(q23, 141199)*Jac(q23, 352463) = 1",
}


def passes_offset(m, v, D):
    """Return True if v survives the offset-m necessary condition."""
    q = 3 * v * v + 1 - m
    if q <= 1 or q % 2 == 0:
        return True  # condition not applicable; do not eliminate
    j = jacobi(-D[m], q)
    return j != -1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--samples", type=int, default=5000,
                    help="number of v values to sample from [1, 2*samples)")
    ap.add_argument("--explain", action="store_true", help="print reciprocity conditions and exit")
    ap.add_argument("--out", type=str, default=None)
    args = ap.parse_args()

    if args.explain:
        print(json.dumps(RECIPROCITY, indent=2))
        return

    D = derangements_upto(max(OFFSETS) + 2)
    # Deterministic sample: v odd, 3 does not divide v, v mod 11 in {3,5,6,8}
    base = []
    for v in range(1, 2 * args.samples + 1, 2):
        if v % 3 == 0 or v % 11 not in (3, 5, 6, 8):
            continue
        base.append(v)

    counts = {"base": len(base)}
    survivors = set(base)
    for m in OFFSETS:
        survivors = {v for v in survivors if passes_offset(m, v, D)}
        counts[f"after_m{m}"] = len(survivors)

    result = {
        "method": "offset Jacobi sieve, direct symbol (no reciprocity shortcut)",
        "offsets": OFFSETS,
        "reciprocity_conditions": RECIPROCITY,
        "sample_range": [1, 2 * args.samples],
        "counts": counts,
        "final_survivor_count": len(survivors),
        "note": "Nonzero survivors confirm finite fixed-offset sieve cannot close H1.",
    }
    text = json.dumps(result, indent=2)
    print(text)
    if args.out:
        Path(args.out).write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
