"""Search for bad primes and second-order Kurepa exceptions (P4).

Outputs JSON to stdout and optionally a file with --out.

A bad prime p:  K(p) == 1 (mod p), equivalently D_{p-1} == 1 (mod p).
Second-order exception: q = (K(p)-1)/p == 1 (mod p).  P4 predicts none
for p > 3; p = 3 is the known exceptional case.

Usage:
    python3 scripts/bad_primes.py --limit 20000
    python3 scripts/bad_primes.py --limit 20000 --out ../data/bad_primes.json
"""

import argparse
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import D_mod, K_mod, is_bad_prime, kurepa_q, vp  # noqa: E402


def primes_upto(n):
    """Sieve of Eratosthenes."""
    if n < 2:
        return []
    sieve = bytearray(b"\x01") * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, math.isqrt(n) + 1):
        if sieve[i]:
            sieve[i * i : n + 1 : i] = b"\x00" * (((n - i * i) // i) + 1)
    return [i for i in range(n + 1) if sieve[i]]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=20000, help="search primes up to this bound")
    ap.add_argument("--out", type=str, default=None, help="optional JSON output file")
    ap.add_argument("--check-derangement", action="store_true",
                    help="also verify D_{p-1} == 1 (mod p) independently")
    args = ap.parse_args()

    ps = primes_upto(args.limit)
    bad = []
    for p in ps:
        if p < 3:
            continue
        if is_bad_prime(p):
            q = kurepa_q(p)
            entry = {
                "p": p,
                "K_mod_p": K_mod(p, p),
                "q": q,
                "q_equals_1": (q == 1),
            }
            if args.check_derangement:
                entry["D_pm1_mod_p"] = D_mod(p - 1, p)
                entry["v_p_D_pm1_minus_1"] = vp(D_mod(p - 1, p * p) - 1 + p * p, p)
            bad.append(entry)

    result = {
        "limit": args.limit,
        "prime_count": len(ps),
        "bad_primes": bad,
        "count": len(bad),
        "q1_exceptions": [e["p"] for e in bad if e["q_equals_1"]],
        "note": "P4 asserts q1_exceptions is empty for p > 3; p=3 is known.",
    }
    text = json.dumps(result, indent=2)
    print(text)
    if args.out:
        Path(args.out).write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
