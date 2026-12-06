"""Check the p-adic lifting condition that controls gcd(W+, W-).

For a bad prime p (K(p) == 1 mod p) define q = (K(p)-1)/p mod p.
Established in prior work:

    q = 1  <=>  D_{p^2-2} == 0 (mod p^2)
           <=>  -2 is the high-lifting class of p
           <=>  in the square branch n = 3v^2+1, p | v implies p | w.

P4 asserts q != 1 for p > 3.  This script verifies the equivalence
numerically on all bad primes up to a bound, and checks the known
special lifting primes 2633, 429943, 480143.

Usage:
    python3 scripts/lifting.py --limit 20000
"""

import argparse
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import D_mod, K_mod, is_bad_prime, vp  # noqa: E402


def primes_upto(n):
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
    ap.add_argument("--limit", type=int, default=20000)
    ap.add_argument("--out", type=str, default=None)
    args = ap.parse_args()

    rows = []
    for p in primes_upto(args.limit):
        if p < 3 or not is_bad_prime(p):
            continue
        Kp2 = K_mod(p, p * p)
        q = ((Kp2 - 1) // p) % p
        Dp2m2 = D_mod(p * p - 2, p * p)
        predicted_zero = (q == 1)
        actual_zero = (Dp2m2 % (p * p) == 0)
        rows.append({
            "p": p,
            "q": q,
            "K_mod_p2": Kp2,
            "D_pm1_minus_1_over_p": None if p == 3 else None,
            "D_p2m2_mod_p2": Dp2m2,
            "D_p2m2_over_p_mod_p": (Dp2m2 // p) % p if Dp2m2 % p == 0 else None,
            "equivalence_holds": predicted_zero == actual_zero,
            "v_p_D_p2m2": vp(Dp2m2, p) if Dp2m2 else None,
        })

    # Known special lifting primes from Miska; check if any are bad.
    special = []
    for p in [2633, 429943, 480143]:
        if p <= args.limit:
            Kp = K_mod(p, p)
            Kp2 = K_mod(p, p * p)
            special.append({
                "p": p,
                "K_mod_p": Kp,
                "is_bad": (Kp == 1 % p),
                "K_mod_p2": Kp2,
            })

    result = {
        "limit": args.limit,
        "bad_prime_rows": rows,
        "equivalence_all_hold": all(r["equivalence_holds"] for r in rows),
        "q1_exceptions": [r["p"] for r in rows if r["q"] == 1],
        "known_special_lifting_primes": special,
        "note": "q=1 <=> p^2 | D_{p^2-2}. p=3 is the known q=1 case; P4 excludes p>3.",
    }
    text = json.dumps(result, indent=2)
    print(text)
    if args.out:
        Path(args.out).write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
