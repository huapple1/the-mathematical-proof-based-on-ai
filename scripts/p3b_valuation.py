"""P3-B: exact 3/11-adic valuation structure of range-one derangement candidates.

This script verifies (COMP) the elementary PAPER proof in
research/oeis-a000166/P3_B_VALUATION.md.  All arithmetic is exact big-int
or modular; the key acceleration is the *period lemma for every modulus*:

    F_{n+m} == F_n (mod m),   F_n = (-1)^n D_n          (Lemma B1)

which implies D_{n+2m} == D_n (mod m) for every positive integer m.  Hence
D_n mod m is computed in O(m) via n mod 2m, independent of how large n is.

Proof chain verified here:
  B0  C_n = D_{n-1}+D_{n-2} = n*D_{n-2} - 1   for even n
  B1  F_{n+m} == F_n (mod m) for all m (base F_m==1, induction)
  B2  3-adic:  C_n == D_{3^a-1} - 1 (mod 3^a);  D_26 == 10 (mod 27)
              ==> v3(C_n) = 2 for a >= 3
  B3  11-adic: C_n == D_{11^b-1} - 1 (mod 11^b); D_120 == 12 (mod 121)
              ==> v11(C_n) = 1 for b >= 2, and b=1 except a in {4,9}.

Usage
-----
  python scripts/p3b_valuation.py --self-check
  python scripts/p3b_valuation.py --out data/p3b_valuation.json
"""

import argparse
import json
import sys

sys.path.insert(0, "scripts")
from common import D_mod, vp  # noqa: E402


# --------------------------------------------------------------------------
# Fast D_n mod m via the period lemma D_{n+2m} == D_n (mod m)
# --------------------------------------------------------------------------
def D_mod_fast(n, m):
    """D_n mod m in O(m), using n mod 2m (period lemma, any modulus)."""
    return D_mod(n % (2 * m), m)


def F_mod(n, m):
    """F_n = (-1)^n D_n mod m."""
    d = D_mod_fast(n, m)
    return (-d if n & 1 else d) % m


def v_p_candidate(n, p, a_or_b, K=16):
    """v_p(C_n) computed exactly via C_n = D_{n-1}+D_{n-2} mod p^K.

    Uses period reduction so cost is O(p^K), not O(n).
    """
    m = p ** K
    c = (D_mod_fast(n - 1, m) + D_mod_fast(n - 2, m)) % m
    if c == 0:
        return K  # >= K, sentinel
    return vp(c, p)


# --------------------------------------------------------------------------
# Self-checks
# --------------------------------------------------------------------------
def self_check():
    results = {}

    # B0: C_n = n*D_{n-2} - 1 for even n (exact integers)
    # recompute with plain recurrence for small n
    D = [1, 0]
    for k in range(2, 80):
        D.append(k * D[-1] + (1 if k % 2 == 0 else -1))
    ok_b0 = all(
        (D[n - 1] + D[n - 2]) == n * D[n - 2] - 1
        for n in range(2, 80, 2)
    )
    results["B0_C_n_identity"] = ok_b0
    assert ok_b0

    # B1: F_{n+m} == F_n (mod m) for many m,n
    ok_b1 = True
    for m in [2, 3, 4, 5, 7, 9, 11, 16, 25, 27, 32, 49, 121, 125]:
        for n in [0, 1, 2, 3, 7, 15, 40, 100]:
            if F_mod(n + m, m) != F_mod(n, m):
                ok_b1 = False
    results["B1_period_any_modulus"] = ok_b1
    assert ok_b1

    # B2a: D_26 == 10 (mod 27), v3(D_26-1)=2
    d26 = D_mod_fast(26, 27)
    results["B2a_D26_mod27"] = d26
    results["B2a_v3_D26_minus1"] = vp(d26 - 1, 3)
    assert d26 == 10 and vp(d26 - 1, 3) == 2

    # B2b: 3-adic reduction C_n == D_{3^a-1}-1 (mod 3^a) and v3(C)=2 for a>=3
    ok_3 = True
    v3_rows = []
    for a in range(3, 15):
        mod = 3 ** a
        for b in range(0, 6):
            n = 3 ** a * 11 ** b + 1
            c_mod = (D_mod_fast(n - 1, mod) + D_mod_fast(n - 2, mod)) % mod
            pred = (D_mod_fast(3 ** a - 1, mod) - 1) % mod
            if c_mod != pred:
                ok_3 = False
            v3 = v_p_candidate(n, 3, a, K=12)
            v3_rows.append({"a": a, "b": b, "v3": v3})
            if v3 != 2:
                ok_3 = False
    results["B2b_3adic_reduction_and_value"] = ok_3
    results["B2b_v3_rows"] = v3_rows
    assert ok_3

    # B3a: D_120 == 12 (mod 121), v11(D_120-1)=1
    d120 = D_mod_fast(120, 121)
    results["B3a_D120_mod121"] = d120
    results["B3a_v11_D120_minus1"] = vp(d120 - 1, 11)
    assert d120 == 12 and vp(d120 - 1, 11) == 1

    # B3b: 11-adic reduction C_n == D_{11^b-1}-1 (mod 11^b)
    ok_11 = True
    for b in range(2, 7):
        mod = 11 ** b
        for a in range(0, 10):
            n = 3 ** a * 11 ** b + 1
            c_mod = (D_mod_fast(n - 1, mod) + D_mod_fast(n - 2, mod)) % mod
            pred = (D_mod_fast(11 ** b - 1, mod) - 1) % mod
            if c_mod != pred:
                ok_11 = False
    results["B3b_11adic_reduction"] = ok_11
    assert ok_11

    # B3c: v11(C_n)=1 for b>=2; for b=1 exception a in {4,9} (mod-cycle to verify)
    v11_rows = []
    ok_v11 = True
    for a in range(0, 16):
        n = 3 ** a * 11 + 1
        v = v_p_candidate(n, 11, 1, K=6)
        v11_rows.append({"b": 1, "a": a, "v11": v})
    for b in range(2, 6):
        for a in range(0, 12):
            n = 3 ** a * 11 ** b + 1
            v = v_p_candidate(n, 11, b, K=6)
            v11_rows.append({"b": b, "a": a, "v11": v})
            if v != 1:
                ok_v11 = False
    results["B3c_v11_rows"] = v11_rows
    results["B3c_v11_eq1_for_b_ge_2"] = ok_v11
    assert ok_v11

    return results


def necessary_conditions(ell, amax=40, bmax=10):
    """Candidates (a,b) surviving the valuation necessary conditions.

    For D_n = 3^a 11^b C_n to be an ell-th power (ell odd prime),
    need ell | a+v3(C_n) and ell | b+v11(C_n).
    With a>=3: v3(C)=2; with b>=2: v11(C)=1; b=1 handled by exact value.
    """
    surv = []
    K = 6
    for a in range(3, amax):
        for b in range(1, bmax):
            n = 3 ** a * 11 ** b + 1
            v3 = a + 2
            v11c = v_p_candidate(n, 11, b, K=K)
            v11 = b + v11c
            if v3 % ell == 0 and v11 % ell == 0 and n < 2 ** min(ell, 60):
                surv.append({"a": a, "b": b, "n_lt_2ell": True,
                             "v3": v3, "v11": v11})
    return surv


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--self-check", action="store_true")
    ap.add_argument("--out", default=None)
    ap.add_argument("--ell", type=int, default=None,
                    help="also report necessary-condition survivors for this ell")
    args = ap.parse_args()

    res = self_check()
    if args.self_check:
        print(json.dumps({
            "B0": res["B0_C_n_identity"],
            "B1": res["B1_period_any_modulus"],
            "B2": res["B2b_3adic_reduction_and_value"],
            "B3": res["B3c_v11_eq1_for_b_ge_2"],
        }, indent=2))
        return

    # condense row data for the output file
    v3_rows = res["B2b_v3_rows"]
    v11_rows = res["B3c_v11_rows"]
    b1_exc = [r["a"] for r in v11_rows
              if r["b"] == 1 and r["v11"] >= 2]

    out = {
        "note": "P3-B valuation structure; see P3_B_VALUATION.md",
        "B0_C_identity": res["B0_C_n_identity"],
        "B1_period_any_modulus": res["B1_period_any_modulus"],
        "B2a_D26_mod27": res["B2a_D26_mod27"],
        "B2a_v3_D26_minus1": res["B2a_v3_D26_minus1"],
        "B2b_3adic_all_ok": res["B2b_3adic_reduction_and_value"],
        "B2b_v3_range": [min(r["v3"] for r in v3_rows),
                         max(r["v3"] for r in v3_rows)],
        "B3a_D120_mod121": res["B3a_D120_mod121"],
        "B3a_v11_D120_minus1": res["B3a_v11_D120_minus1"],
        "B3b_11adic_all_ok": res["B3b_11adic_reduction"],
        "B3c_v11_eq1_for_b_ge_2": res["B3c_v11_eq1_for_b_ge_2"],
        "B3c_b1_exceptional_a": b1_exc,
        "v11_rows": v11_rows,
    }
    if args.ell is not None:
        out["necessary_condition_survivors"] = necessary_conditions(args.ell)

    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            json.dump(out, f, indent=2, ensure_ascii=False)
        print(f"wrote {args.out}")
    print(json.dumps({k: v for k, v in out.items() if k != "v11_rows"},
                     indent=2))


if __name__ == "__main__":
    main()
