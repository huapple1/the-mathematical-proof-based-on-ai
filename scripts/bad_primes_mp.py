"""Multiprocess bad-prime search up to a bound (no numpy/gcc needed).

A bad prime p satisfies K(p) = sum_{r=0}^{p-1} r! == 1 (mod p).
Each prime is independent, so the work splits cleanly across processes.
The inner loop keeps `total` in [0,p) to avoid big-integer growth.

Usage:
    python scripts/bad_primes_mp.py --limit 200000
    python scripts/bad_primes_mp.py --limit 1000000 --workers 18 --out ../data/bad_primes_1e6.json
"""

import argparse
import json
import math
import multiprocessing as mp
import time
from pathlib import Path


def primes_upto(n):
    if n < 2:
        return []
    sieve = bytearray(b"\x01") * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, math.isqrt(n) + 1):
        if sieve[i]:
            sieve[i * i : n + 1 : i] = b"\x00" * (((n - i * i) // i) + 1)
    return [i for i in range(n + 1) if sieve[i]]


def check_chunk(ps):
    """Return list of primes p in ps with K(p) == 1 (mod p)."""
    bad = []
    for p in ps:
        if p < 3:
            continue
        f = 1          # running r! mod p, starts as 0! = 1 before loop
        total = 1      # 0! term
        for r in range(1, p):
            f = f * r % p
            total += f
            if total >= p:
                total -= p
        if total == 1:  # 1 % p == 1 for p > 1
            bad.append(p)
    return bad


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=200000)
    ap.add_argument("--workers", type=int, default=mp.cpu_count())
    ap.add_argument("--out", type=str, default=None)
    args = ap.parse_args()

    t0 = time.time()
    ps = primes_upto(args.limit)
    # interleave into chunks of similar total work: contiguous blocks of primes
    nchunk = args.workers * 4
    chunks = [ps[i::nchunk] for i in range(nchunk)]
    with mp.Pool(args.workers) as pool:
        parts = pool.map(check_chunk, chunks)
    bad = sorted(p for part in parts for p in part)

    elapsed = time.time() - t0
    result = {
        "limit": args.limit,
        "prime_count": len(ps),
        "bad_primes": bad,
        "count": len(bad),
        "workers": args.workers,
        "elapsed_seconds": round(elapsed, 2),
        "note": "bad prime: K(p)=sum_{r=0}^{p-1} r! == 1 (mod p); P1 range-1 completeness",
    }
    text = json.dumps(result, indent=2)
    print(text)
    if args.out:
        Path(args.out).write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
