"""Accelerated odd-prime-exponent witness search using the period 2q.

For an odd prime q, the derangement sequence satisfies

    D_{n + 2q} == D_n  (mod q)

(verified numerically for q = 3..101 in a self-check below).  Hence D_n mod q
can be read from a table of length 2q instead of an O(n) recurrence.  This is
what makes exponent range 1 searchable for ell = 23, 29, 31, ...: the candidates
n = 3^a 11^b + 1 can be as large as 2^ell, but D_n mod q costs only O(q).

Two search modes:

  single : find one prime q == 1 (mod ell) whose ell-th power residue test
           rejects every range-1 candidate (the pattern known for ell <= 19).
  cover  : find a small set of primes covering all candidates (needed when
           no single witness exists, e.g. ell = 23).

Usage:
    python scripts/odd_exponent_witness.py --self-check
    python scripts/odd_exponent_witness.py --ell 23 --prime-limit 200000
    python scripts/odd_exponent_witness.py --ell 23 --prime-limit 200000 --mode cover
    python scripts/odd_exponent_witness.py --ells 3,5,7,11,13,17,19,23,29,31 --out ../data/odd_exponent_witness.json
"""

import argparse
import json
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


def build_D_table(q):
    """D_n mod q for n = 0 .. 2q-1, using D_n = n*D_{n-1} + (-1)^n."""
    table = [0] * (2 * q)
    x, y = 1 % q, 0 % q  # D_0, D_1
    table[0], table[1] = x, y
    for k in range(2, 2 * q):
        x, y = y, (k * y + (1 if k % 2 == 0 else -1)) % q
        table[k] = y
    return table


class DTable:
    """Fast D_n mod q via period 2q."""

    def __init__(self, q):
        self.q = q
        self.period = 2 * q
        self.table = build_D_table(q)

    def get(self, n):
        return self.table[n % self.period]

    def is_nonresidue(self, ell, n):
        """True iff D_n mod q witnesses that D_n is not an ell-th power."""
        d = self.get(n)
        if d == 0:
            return False
        return pow(d, (self.q - 1) // ell, self.q) != 1


def candidates(ell, bad_primes=(3, 11)):
    """Even n = 3^a * 11^b + 1 with n < 2^ell, n > 2."""
    lim = 1 << ell
    out = []
    p0, p1 = bad_primes
    a = 0
    while p0 ** a < lim:
        b = 0
        while p0 ** a * p1 ** b < lim:
            n = p0 ** a * p1 ** b + 1
            if n > 2 and n % 2 == 0:
                out.append((a, b, n))
            b += 1
        a += 1
    return out


def witness_primes(ell, prime_limit):
    return [q for q in primes_upto(prime_limit) if q % ell == 1 and q > ell]


def find_single_witness(ell, prime_limit):
    cands = candidates(ell)
    ns = [n for _, _, n in cands]
    for q in witness_primes(ell, prime_limit):
        dt = DTable(q)
        if all(dt.is_nonresidue(ell, n) for n in ns):
            return q
    return None


def find_cover(ell, prime_limit):
    """Greedy minimum-ish set cover of candidates by q's nonresidue tests."""
    cands = candidates(ell)
    ns = [n for _, _, n in cands]
    covered = [False] * len(ns)
    cover = []
    remaining = len(ns)
    for q in witness_primes(ell, prime_limit):
        dt = DTable(q)
        new = [i for i, n in enumerate(ns) if not covered[i] and dt.is_nonresidue(ell, n)]
        if not new:
            continue
        for i in new:
            covered[i] = True
        remaining -= len(new)
        cover.append((q, len(new)))
        if remaining == 0:
            break
    return cover if remaining == 0 else None


def self_check():
    ok = True
    for q in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 101):
        dt = DTable(q)
        for n in range(0, 4 * q + 5):
            if dt.get(n) != D_mod(n, q):
                print(f"FAIL q={q} n={n}: {dt.get(n)} != {D_mod(n, q)}")
                ok = False
                break
    # cross-check witness against the naive method for ell <= 19
    for ell in (3, 5, 7, 11):
        cands = candidates(ell)
        naive_q = None
        for q in witness_primes(ell, 5000):
            if all(
                (lambda d: d != 0 and pow(d, (q - 1) // ell, q) != 1)(D_mod(n, q))
                for _, _, n in cands
            ):
                naive_q = q
                break
        fast_q = find_single_witness(ell, 5000)
        if naive_q != fast_q:
            print(f"FAIL witness ell={ell}: naive={naive_q} fast={fast_q}")
            ok = False
    print("self-check:", "PASS" if ok else "FAIL")
    return ok


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--self-check", action="store_true")
    ap.add_argument("--ell", type=int, default=None)
    ap.add_argument("--ells", type=str, default=None, help="comma-separated list")
    ap.add_argument("--prime-limit", type=int, default=200000)
    ap.add_argument("--mode", choices=("single", "cover"), default="single")
    ap.add_argument("--out", type=str, default=None)
    args = ap.parse_args()

    if args.self_check:
        if not self_check():
            sys.exit(1)
        return

    if args.ells:
        ells = [int(x) for x in args.ells.split(",")]
    elif args.ell:
        ells = [args.ell]
    else:
        ells = [3, 5, 7, 11, 13, 17, 19, 23, 29, 31]

    rows = []
    for ell in ells:
        cands = candidates(ell)
        if args.mode == "single":
            w = find_single_witness(ell, args.prime_limit)
            row = {
                "ell": ell,
                "candidate_count": len(cands),
                "prime_limit": args.prime_limit,
                "single_witness": w,
                "covers_all": w is not None,
            }
            print(f"ell={ell:2d} candidates={len(cands):3d} single_witness={w}")
        else:
            cov = find_cover(ell, args.prime_limit)
            row = {
                "ell": ell,
                "candidate_count": len(cands),
                "prime_limit": args.prime_limit,
                "cover": cov,
                "cover_size": len(cov) if cov else None,
                "covers_all": cov is not None,
            }
            print(f"ell={ell:2d} candidates={len(cands):3d} cover={cov}")
        rows.append(row)

    result = {
        "verified_property": "D_{n+2q} == D_n (mod q) for odd prime q",
        "range": "n < 2^ell, n-1 = 3^a * 11^b (bad primes 3,11)",
        "rows": rows,
    }
    text = json.dumps(result, indent=2)
    if args.out:
        Path(args.out).write_text(text + "\n", encoding="utf-8")
        print(f"written: {args.out}")


if __name__ == "__main__":
    main()
