"""Verify the private-prime criterion (Lemma P3-C) on small range-1 candidates.

For each candidate D_n in range one, strip small prime factors p <= --limit and
check that the remaining cofactor is coprime to every other candidate's cofactor.
A private prime then witnesses Kummer linear independence (Lemma P3-C in
research/oeis-a000166/P3_EXISTENCE.md).

This is COMP evidence only: the cofactors are not fully factored, so gcd == 1
between cofactors is strong evidence for disjoint large prime supports, not a
proof that each cofactor has a prime dividing only that candidate.

Usage:
    python scripts/p3_private_primes.py --ell 13 --limit 20000
    python scripts/p3_private_primes.py --ells 5,7,11,13 --out ../data/p3_private_primes.json
"""

import argparse
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import derangements_upto  # noqa: E402
from odd_exponent_witness import candidates  # noqa: E402


def strip_small(n, limit):
    """Remove all prime factors <= limit; return the cofactor."""
    x = n
    d = 2
    while d <= limit and d * d <= x:
        while x % d == 0:
            x //= d
        d += 1 if d == 2 else 2
    return x


def check_ell(ell, limit):
    cands = candidates(ell)
    D = derangements_upto(max(n for _, _, n in cands) + 2)
    vals = [D[n] for _, _, n in cands]
    cofactors = [strip_small(v, limit) for v in vals]

    rows = []
    for i, (a, b, n) in enumerate(cands):
        r = cofactors[i]
        g = 0
        for j in range(len(cofactors)):
            if i != j:
                g = math.gcd(g, r, cofactors[j])
        rows.append({
            "a": a, "b": b, "n": n,
            "cofactor_bits": r.bit_length(),
            "gcd_with_others": g,
            "private_cofactor": (r > 1 and g == 1),
        })

    nontrivial = [r for r in rows if r["cofactor_bits"] > 1]
    private = [r for r in nontrivial if r["private_cofactor"]]
    return {
        "ell": ell,
        "candidate_count": len(cands),
        "strip_limit": limit,
        "nontrivial_cofactors": len(nontrivial),
        "private_cofactors": len(private),
        "all_nontrivial_private": len(private) == len(nontrivial),
        "exception_n": [r["n"] for r in rows if not r["private_cofactor"]],
        "rows": rows,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ell", type=int, default=None)
    ap.add_argument("--ells", type=str, default=None)
    ap.add_argument("--limit", type=int, default=20000)
    ap.add_argument("--out", type=str, default=None)
    args = ap.parse_args()

    if args.ells:
        ells = [int(x) for x in args.ells.split(",")]
    elif args.ell:
        ells = [args.ell]
    else:
        ells = [5, 7, 11, 13]

    results = [check_ell(ell, args.limit) for ell in ells]
    for r in results:
        print(f"ell={r['ell']:2d} candidates={r['candidate_count']:3d} "
              f"nontrivial={r['nontrivial_cofactors']:3d} "
              f"private={r['private_cofactors']:3d} "
              f"all_private={r['all_nontrivial_private']} "
              f"exceptions={r['exception_n']}")

    text = json.dumps({"results": results}, indent=2)
    if args.out:
        Path(args.out).write_text(text + "\n", encoding="utf-8")
        print(f"written: {args.out}")


if __name__ == "__main__":
    main()
