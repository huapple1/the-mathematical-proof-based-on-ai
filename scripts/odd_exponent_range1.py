"""Verify the range-1 (n < 2^ell) single-prime witness discovery.

Range 1 of the odd prime exponent branch reduces to n = 3^a * 11^b + 1
(bad primes up to 1e5 are only 3 and 11).  This script checks, for each
odd prime ell, whether one prime q == 1 (mod ell) can exclude every
candidate via the ell-th power residue test on D_n mod q.

Usage:
    python scripts/odd_exponent_range1.py
    python scripts/odd_exponent_range1.py --ell 23 --prime-limit 20000
"""

import argparse
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import D_mod  # noqa: E402


def primes_upto(n):
    if n < 2:
        return []
    sieve = bytearray(b"\x01") * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, math.isqrt(n) + 1):
        if sieve[i]:
            sieve[i * i : n + 1 : i] = b"\x00" * (((n - i * i) // i) + 1)
    return [i for i in range(n + 1) if sieve[i]]


def candidates(ell, bad_primes=(3, 11)):
    """All even n = product of bad primes + 1 with n < 2^ell."""
    lim = 1 << ell
    out = []
    a = 0
    while bad_primes[0] ** a < lim:
        b = 0
        while bad_primes[0] ** a * bad_primes[1] ** b < lim:
            n = bad_primes[0] ** a * bad_primes[1] ** b + 1
            if n > 2 and n % 2 == 0:
                out.append((a, b, n))
            b += 1
        a += 1
    return out


def is_nonresidue(ell, q, n):
    """True if D_n mod q witnesses that D_n is not an ell-th power."""
    d = D_mod(n, q)
    if d == 0:
        return False
    return pow(d, (q - 1) // ell, q) != 1


def find_single_witness(ell, prime_limit=5000):
    cands = candidates(ell)
    qs = [q for q in primes_upto(prime_limit) if q % ell == 1 and q > ell]
    for q in qs:
        if all(is_nonresidue(ell, q, n) for _, _, n in cands):
            return q
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ell", type=int, default=None, help="test one ell only")
    ap.add_argument("--prime-limit", type=int, default=5000)
    ap.add_argument("--out", type=str, default=None)
    args = ap.parse_args()

    ells = [args.ell] if args.ell else [3, 5, 7, 11, 13, 17, 19]
    rows = []
    for ell in ells:
        cands = candidates(ell)
        w = find_single_witness(ell, args.prime_limit)
        rows.append({
            "ell": ell,
            "candidate_count": len(cands),
            "single_witness": w,
            "covers_all": w is not None,
        })
        print(f"ell={ell:2d} candidates={len(cands):3d} witness={w}")

    if args.out:
        import json
        Path(args.out).write_text(json.dumps({"rows": rows}, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
