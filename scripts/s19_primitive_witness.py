"""19-branch a=2: classify primitive-divisor witnesses for Y^ell - 1.

Residual shape (after V2 / V11 / W3):

    n - 1 = 2^(ell*A) * 3^2 * 11^(ell*t-1) * G^ell,
    Y     = 2^A * 11^t * G,
    9 Y^ell = 11 (n - 1).

Let q be a primitive divisor of Y^ell - 1.  Then ord_q(Y) = ell, q == 1
(mod ell) and q does not divide Y, hence q does not divide G and cannot be
neutralized by adding q to G.  Moreover Y^ell == 1 (mod q), so

    n == 1 + 9/11 == 20/11 (mod q).

A prime q is a witness only if D_n mod q is a nonzero ell-th NON-residue for
BOTH parities of n (A=0 gives n even; A>=1 gives n odd).  Otherwise Y could
compatible with that parity.

This script classifies all such q <= qmax for each ell.  It is COMP evidence,
not a proof that every Y has a usable primitive divisor.

Usage:
    python3 scripts/s19_primitive_witness.py --self-check
    python3 scripts/s19_primitive_witness.py --out data/s19_primitive_witness.json
"""

import argparse
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import D_mod  # noqa: E402


def sieve(limit):
    if limit < 2:
        return []
    s = bytearray(b"\x01") * (limit + 1)
    s[0:2] = b"\x00\x00"
    for i in range(2, math.isqrt(limit) + 1):
        if s[i]:
            s[i * i:limit + 1:i] = b"\x00" * (((limit - i * i) // i) + 1)
    return [i for i in range(2, limit + 1) if s[i]]


def D_table(m):
    T = 2 * m
    tbl = [0] * T
    tbl[0] = 1 % m
    if T > 1:
        tbl[1] = 0
    x, y = 1 % m, 0
    for k in range(2, T):
        x, y = y, (k * y + (1 if k % 2 == 0 else -1)) % m
        tbl[k] = y
    return tbl


def classify_prime(ell, q, tbl):
    """Return classification for q == 1 mod ell, q not in {2, 11}."""
    n0 = 20 * pow(11, -1, q) % q
    r_even = n0 if n0 % 2 == 0 else n0 + q
    r_odd = n0 if n0 % 2 == 1 else n0 + q
    out = {}
    for parity, r in (("even_A0", r_even), ("odd_Age1", r_odd)):
        d = tbl[r]
        if d == 0:
            status = "zero"
            is_residue = True
        elif pow(d, (q - 1) // ell, q) == 1:
            status = "ell_power_residue"
            is_residue = True
        else:
            status = "ell_nonresidue"
            is_residue = False
        out[parity] = {"r_mod_2q": r, "D_mod_q": d,
                       "status": status, "witness": not is_residue}
    out["q"] = q
    out["n_mod_q"] = n0
    out["is_witness"] = out["even_A0"]["witness"] and out["odd_Age1"]["witness"]
    return out


def self_check():
    # D table agrees with the direct recurrence.
    for q in (29, 47, 53, 89, 127):
        tbl = D_table(q)
        for r in (0, 1, 2, 5, q - 1, q + 3):
            assert tbl[r % (2 * q)] == D_mod(r % (2 * q), q), (q, r)
    # n == 20/11 whenever Y^ell == 1 mod q.
    for ell in (7, 11, 13):
        for q in (29, 43, 53, 79, 127):
            if q % ell != 1:
                continue
            n0 = 20 * pow(11, -1, q) % q
            for Y in range(1, q):
                if pow(Y, ell, q) == 1:
                    assert (9 * pow(Y, ell, q) * pow(11, -1, q) + 1) % q == n0
    return {"D_table": "PASS", "n_20_over_11": "PASS"}


def build_data(ells, qmax):
    chk = self_check()
    primes = sieve(qmax)
    slices = {}
    for ell in ells:
        rows, bad = [], []
        for q in primes:
            if q <= 11 or q % ell != 1:
                continue
            row = classify_prime(ell, q, D_table(q))
            rows.append(row)
            if not row["is_witness"]:
                bad.append(q)
        slices[ell] = {
            "candidate_primes": len(rows),
            "witness_count": len(rows) - len(bad),
            "bad_count": len(bad),
            "bad_primes": bad,
            "witness_ratio": round((len(rows) - len(bad)) / len(rows), 4)
                             if rows else None,
            "records": rows,
        }
    return {
        "strategy": ("primitive divisors of Y^ell-1 as n-dependent witnesses; "
                     "q does not divide Y, hence not G"),
        "self_check": chk,
        "parameters": {"ells": ells, "qmax": qmax},
        "slices": slices,
        "boundary": ("COMP classification of candidate q only.  It does NOT prove "
                     "that every Y has a usable primitive divisor.  The open "
                     "problem is whether Phi_ell(Y) always has at least one "
                     "primitive divisor outside bad_primes."),
        "reproduce": "python scripts/s19_primitive_witness.py "
                     "--out data/s19_primitive_witness.json",
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--self-check", action="store_true")
    ap.add_argument("--ells", type=str,
                    default="7,11,13,17,19,23,29,31,37,41,43")
    ap.add_argument("--qmax", type=int, default=20000)
    ap.add_argument("--out", type=str, default=None)
    args = ap.parse_args()

    if args.self_check:
        print(json.dumps({"self_check": "PASS", **self_check()}, indent=2))
        return

    ells = sorted({int(x) for x in args.ells.split(",") if x.strip()})
    data = build_data(ells, args.qmax)
    text = json.dumps(data, indent=2)
    print(text)
    if args.out:
        Path(args.out).write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
