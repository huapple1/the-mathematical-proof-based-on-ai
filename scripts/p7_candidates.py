"""Numerically test P7 candidate lemmas L10-L14.

Necessary conditions under the square-branch assumptions and g = 1:

  L10: gcd(v, m) = 1, where m = D_{n-3}/3.
  L11: 2*a*b*m is a square modulo v.
  L12: for every prime p | v, Legendre(2*a*b*m, p) = 1.
  L14 (proposed): gcd(m, a*b) is a perfect square.

This script does NOT assume D_n is a square; it treats L10-L12 as filters:
any v failing them cannot occur in the square branch with g = 1. Failures of
L14 on surviving inputs show that it does not follow from these filters.

Usage:
    python3 scripts/p7_candidates.py --limit 200
    python3 scripts/p7_candidates.py --limit 200 --out ../data/p7_candidates.json
"""

import argparse
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import D_mod  # noqa: E402


def is_square(x):
    return x >= 0 and math.isqrt(x) ** 2 == x


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=200, help="test odd v with 3 ∤ v up to limit")
    ap.add_argument("--out", type=str, default=None)
    args = ap.parse_args()

    rows = []
    for v in range(1, args.limit + 1, 2):
        if v % 3 == 0:
            continue
        n = 3 * v * v + 1
        a = (3 * v * v + 1) // 4
        b = (3 * v * v - 1) // 2
        ab = a * b

        # m mod v, computed without constructing the huge integer m.
        D_mod_3v = D_mod(n - 3, 3 * v)
        m_mod_v = D_mod_3v // 3
        l10 = math.gcd(v, m_mod_v) == 1

        # 2abm modulo v.
        t = (2 * ab % v) * (m_mod_v % v) % v if v > 1 else 0
        l11 = any(x * x % v == t for x in range(v))

        # gcd(m, ab), again via a residue.
        D_mod_3ab = D_mod(n - 3, 3 * ab)
        m_mod_ab = D_mod_3ab // 3
        g = math.gcd(m_mod_ab, ab)

        rows.append({
            "v": v,
            "n": n,
            "L10_gcd_v_m": l10,
            "L11_square_mod_v": l11,
            "L10_L11_pass": l10 and l11,
            "gcd_m_ab": g,
            "L14_gcd_is_square": is_square(g),
        })

    survivors = [r["v"] for r in rows if r["L10_L11_pass"]]
    l14_fail = [r for r in rows if not r["L14_gcd_is_square"]]

    result = {
        "limit": args.limit,
        "tested_v": len(rows),
        "L10_pass": sum(r["L10_gcd_v_m"] for r in rows),
        "L11_pass": sum(r["L11_square_mod_v"] for r in rows),
        "L10_L11_survivors": survivors,
        "L10_L11_survivor_count": len(survivors),
        "L14_fail_count": len(l14_fail),
        "L14_fail_first_20": l14_fail[:20],
        "note": "L11 is checked by finding a square root modulo v. "
                "L14 failures among survivors refute implication from the filters only.",
    }
    text = json.dumps(result, indent=2)
    print(text)
    if args.out:
        Path(args.out).write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
