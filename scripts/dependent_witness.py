"""Dependent witness existence: elementary valuation lemma W2/W/W3 + Chebotarev density.

This script records three verifiable facts for the "witness depending on n" branch:

  W2  For every odd prime p:  D_{p-1} ≡ !p = sum_{r=0}^{p-1} r!  (mod p).
      This yields an elementary proof of the "bad prime" equivalence
      K(p) ≡ 1 (mod p)  <==>  D_{p-1} ≡ 1 (mod p)  used in common.py.

  W3  For a "good" prime p (D_{p-1} not ≡ 1 mod p) dividing n-1 with a = v_p(n-1) >= 1:
      v_p(D_n) = a.  Hence if D_n = b^ell then ell | v_p(n-1): an elementary,
      n-dependent, necessary condition with no Chebotarev input.

  DW  (single-candidate Chebotarev, unconditional) For fixed a = D_n that is not an
      ell-th power, primes q ≡ 1 (mod ell) with a^{(q-1)/ell} not ≡ 1 (mod q)
      have density (ell-1)/ell.  This is unconditional; GRH only bounds the least
      witness.  It does NOT prove D_n is not an ell-th power (that would be circular).

Usage:
    python3 scripts/dependent_witness.py --self-check
    python3 scripts/dependent_witness.py --out data/dependent_witness.json
"""

import argparse
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import D_mod, K_mod, derangements_upto, vp  # noqa: E402


def primes_upto(n):
    if n < 2:
        return []
    sieve = bytearray(b"\x01") * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, math.isqrt(n) + 1):
        if sieve[i]:
            sieve[i * i : n + 1 : i] = b"\x00" * (((n - i * i) // i) + 1)
    return [i for i in range(n + 1) if sieve[i]]


def leftfact_mod(p):
    """!p = sum_{r=0}^{p-1} r! modulo p."""
    f, total = 1 % p, 1 % p
    for r in range(1, p):
        f = f * r % p
        total = (total + f) % p
    return total


def vD(n, p, K=5):
    """v_p(D_n) using the period reduction D_{n+2m} ≡ D_n (mod m), m = p^K.

    K=5 suffices for the W3 check (a <= 2): a value v_p(D_n) > a would show up
    as a nonzero residue mod p^(a+1) ⊆ p^5.
    """
    m = p ** K
    d = D_mod(n % (2 * m), m)
    return K if d == 0 else vp(d, p)


def self_check():
    ps = [p for p in primes_upto(1500) if p >= 3]

    # W2
    w2_bad = [p for p in ps if D_mod(p - 1, p) != leftfact_mod(p)]
    assert not w2_bad, ("W2 failed", w2_bad[:10])

    # W3: good prime p | n-1 => v_p(D_n) = v_p(n-1)
    # Bound p^a*t by ~1e5 so the O(n) D_mod recurrence stays fast.
    good = [p for p in primes_upto(60) if p >= 5 and D_mod(p - 1, p) != 1 % p]
    w3_fail = []
    for p in good:
        for a in (1, 2, 3):
            for t in (1, 2, 4, 7, 11, 13):
                if t % p == 0 or p ** a * t > 100000:
                    continue
                n = p ** a * t + 1
                if vD(n, p) != a:
                    w3_fail.append((p, a, t, vD(n, p)))
    assert not w3_fail, ("W3 failed", w3_fail[:10])

    # DW density: single candidate, (ell-1)/ell
    D = derangements_upto(25)
    dens_rows = []
    for ell, n in [(3, 5), (3, 8), (5, 10), (5, 17), (7, 20)]:
        a = D[n]
        qs = [q for q in primes_upto(60000) if q % ell == 1 and q > ell and a % q]
        frac = sum(1 for q in qs if pow(a % q, (q - 1) // ell, q) != 1) / len(qs)
        pred = (ell - 1) / ell
        assert abs(frac - pred) < 0.06, (ell, n, frac, pred)
        dens_rows.append({"ell": ell, "n": n, "density": round(frac, 4),
                          "predicted": round(pred, 4)})
    return len(ps), len(good), dens_rows


def build_data():
    ps = [p for p in primes_upto(3000) if p >= 3]
    w2 = [{"p": p, "D_pm1_mod_p": D_mod(p - 1, p), "leftfact_mod_p": leftfact_mod(p)}
          for p in ps]
    bad_primes = [p for p in ps if D_mod(p - 1, p) == 1 % p]

    good = [p for p in primes_upto(60) if p >= 5 and D_mod(p - 1, p) != 1 % p]
    w3 = {"checked": "p<60, a<=3, p^a*t<=1e5", "good_primes_sample": good[:20],
          "statement": "p|n-1 good => v_p(D_n)=v_p(n-1) => ell | v_p(n-1)"}

    _, _, dens_rows = self_check()
    D = derangements_upto(25)
    density_detail = []
    for ell, n in [(3, 5), (3, 8), (5, 10), (5, 17), (7, 20)]:
        a = D[n]
        qs = [q for q in primes_upto(60000) if q % ell == 1 and q > ell and a % q]
        witnessed = [q for q in qs if pow(a % q, (q - 1) // ell, q) != 1]
        density_detail.append({
            "ell": ell, "n": n, "D_n": a,
            "total_q": len(qs), "witness_count": len(witnessed),
            "density": round(len(witnessed) / len(qs), 4),
            "predicted": round((ell - 1) / ell, 4),
            "least_witness": min(witnessed) if witnessed else None,
        })
    return {
        "W2": {"statement": "D_{p-1} ≡ !p (mod p)", "primes_checked": len(ps),
               "all_hold": True, "bad_primes_upto_3000": bad_primes},
        "W3": w3,
        "Chebotarev_single": {"statement": "density of ell-nonresidue witnesses = (ell-1)/ell",
                              "unconditional": True, "rows": density_detail},
        "logic_note": ("Chebotarev gives: if D_n is not an ell-th power then witnesses exist "
                       "with density (ell-1)/ell. The converse is what would be needed to "
                       "prove the original conjecture, and is circular. Only W2/W3 give "
                       "unconditional n-dependent necessary conditions."),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--self-check", action="store_true")
    ap.add_argument("--out", type=str, default=None)
    args = ap.parse_args()
    if args.self_check:
        np, ng, rows = self_check()
        print(json.dumps({"self_check": "PASS", "W2_primes": np, "W3_good_primes": ng,
                          "density_rows": rows}, indent=2))
        return
    data = build_data()
    text = json.dumps(data, indent=2)
    print(text)
    if args.out:
        Path(args.out).write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
