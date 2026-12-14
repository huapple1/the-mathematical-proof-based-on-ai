#!/usr/bin/env python3
"""a = v_3(n-1) = 0 branch: the 11-adic structure (PAPER + COMP).

Background (global reduction): if D_n is an odd-prime ell-th power, then with
n-1 = u^ell * s_ell (exponents of s_ell < ell), every prime of s_ell must be a
bad prime K(p) == 1 mod p, and bad primes below 10^6 are only 3 and 11.

For a = v_3(n-1) = 0, prime 3 is absent from s_ell, so s_ell = 11^b (0 <= b < ell).
Hence every a=0 candidate has the shape

    n - 1 = u^ell * 11^b,        0 <= b < ell,

where u is any integer ("good-prime ell-th-power part").  This note establishes
what the 11-adic valuation does and does not give.

Main theorem (PAPER, generalises P3-B Theorem C to arbitrary u):

    Let b = v_11(n-1) >= 2.  Then v_11(D_n) = b + 1.

Proof is the same period argument as R2-1 / P3-B: F_{j+11^b} == F_j (mod 11^b),
so C_n == +/- (1 - D_{11^b - 1}) (mod 11^b), and D_{11^b - 1} == D_120 == 12
(mod 121) gives v_11(D_{11^b-1} - 1) = 1, hence v_11(C_n) = 1.

Consequences for D_n = w^ell (ell odd prime):

  * b >= 2:  need ell | v_11(D_n) = b+1, i.e. b == -1 (mod ell).
  * b = 1:   need ell | 1 + v_11(C_n); for ell=5 this is IMPOSSIBLE (see below),
             for other ell it is a Hensel-lifting condition (OPEN).
  * b = 0:   11-adic gives no information at all.

ell=5 exclusion for b=1 (PAPER): write u^5 mod 11 in {1,10} (the two nonzero
5th-power residues mod 11).  The lift v_11(C_n) >= 2 happens iff u^ell == 4
(mod 11); 4 is not a 5th-power residue mod 11, so v_11(D_n) = 2, and 5 does not
divide 2.  Hence ell=5, b=1 is excluded by 11-adic alone.

Usage:
    python3 scripts/a0_branch.py --self-check
    python3 scripts/a0_branch.py --out data/a0_branch.json
"""

import argparse
import json
from collections import Counter

from common import vp


def build_F_table(mod):
    """F_n = (-1)^n D_n satisfies F_0=1, F_n = 1 - n F_{n-1}; period mod = m."""
    F = [0] * mod
    F[0] = 1 % mod
    for n in range(1, mod):
        F[n] = (1 - n * F[n - 1]) % mod
    return F


def make_evaluator(F, mod, K):
    """Return f(n) = v_11(D_n) truncated at K (K means >= K)."""

    def f(n):
        r = n % mod
        d = (-F[r] if n % 2 else F[r]) % mod
        return K if d == 0 else vp(d, 11)

    return f


def self_check():
    """Fast self-check: theorem A0 (b>=2), ell=5 b=1 residue fact, period."""
    K = 4
    mod = 11 ** K
    F = build_F_table(mod)
    v11D = make_evaluator(F, mod, K)

    # A0: for arbitrary u (coprime to 11) and b=2,3, v_11(D_n) = b+1.
    a0 = 0
    tot = 0
    for u in range(1, 400):
        if u % 11 == 0:
            continue
        for b in (2, 3):
            n = u ** 3 * 11 ** b + 1
            got = v11D(n)
            tot += 1
            if got != b + 1:
                a0 += 1
    assert a0 == 0, f"A0 failed on {a0}/{tot}"

    # period: F_{n+11^K} == F_n mod 11^K (check a few n via table wrap)
    assert all(F[(n + mod) % mod] == F[n % mod] for n in (0, 1, 5, 26, 120))

    # ell=5 b=1: 5th-power residues mod 11 are {1,10}; 4 absent.
    fifth = {pow(u, 5, 11) for u in range(1, 11)}
    assert 4 not in fifth and fifth == {1, 10}

    # b=1 distribution sanity: v_11(D_n) in {2,3,...}, and 5 never divides it
    # (we only check the residue criterion proxy here; full scan in build_data)
    return {
        "A0_b_ge_2": f"PASS ({tot} tests)",
        "F_period_mod_11^K": "PASS",
        "ell5_5th_power_residues": sorted(fifth),
        "4_not_5th_power_residue": "PASS",
    }


def build_data(ell_list, K=5, u_limit=20000):
    """Generate the a=0 branch classification data."""
    mod = 11 ** K
    F = build_F_table(mod)
    v11D = make_evaluator(F, mod, K)

    slices = {}

    # c=1 (b=1) distribution, and ell=5 exclusion evidence
    for ell in ell_list:
        dist = Counter()
        for u in range(1, u_limit):
            if u % 11 == 0:
                continue
            n = u ** ell * 11 + 1
            dist[v11D(n)] += 1
        dist = {str(k): v for k, v in sorted(dist.items())}

        # v_11(D_n) divisible by ell?  (ell | valuation)
        divisible = {k: v for k, v in dist.items() if int(k) % ell == 0}
        ell5_note = None
        if ell == 5:
            ell5_note = {
                "claim": "v_11(D_n) = 2 for every b=1 candidate",
                "verified_valuations": sorted(int(k) for k in dist),
                "excluded": all(int(k) % ell != 0 for k in dist),
            }

        slices[str(ell)] = {
            "b1_valuation_distribution": dist,
            "b1_valuations_divisible_by_ell": divisible,
            "ell5_b1_exclusion": ell5_note,
        }

    # A0 test summary (b>=2) with ell=3 exponent u^3
    a0_tests = 0
    a0_fail = 0
    for u in range(1, 500):
        if u % 11 == 0:
            continue
        for b in (2, 3, 4):
            n = u ** 3 * 11 ** b + 1
            a0_tests += 1
            if v11D(n) != b + 1:
                a0_fail += 1

    # b=1 Hensel lifting chain for ell=3: record heights reachable.  Existence
    # of arbitrarily high v_11(D_n) here is why 11-adic alone cannot close b=1.
    KM = max(K, 6)
    modM = 11 ** KM
    FM = build_F_table(modM)
    v11M = make_evaluator(FM, modM, KM)
    lift_first = {}
    for u in range(1, 20000):
        if u % 11 == 0:
            continue
        v = v11M(u ** 3 * 11 + 1)
        if v not in lift_first:
            lift_first[v] = u
    lift_first = {str(k): v for k, v in sorted(lift_first.items())}

    return {
        "branch": "a = v_3(n-1) = 0",
        "shape": "n-1 = u^ell * 11^b, 0 <= b < ell (s_ell = 11^b only)",
        "self_check": self_check(),
        "parameters": {"K": K, "u_limit": u_limit, "ells": ell_list},
        "theorem_A0": {
            "statement": "b=v_11(n-1)>=2 => v_11(D_n)=b+1 (arbitrary u)",
            "tests": a0_tests,
            "failures": a0_fail,
        },
        "b1_hensel_chain_ell3": {
            "description": "first u (coprime 11) reaching each v_11(D_{11u^3+1}) height",
            "first_u_by_height": lift_first,
            "note": "unbounded chain exists => 11-adic alone cannot close b=1 for ell=3",
        },
        "slices": slices,
        "boundaries": [
            "COMP certificate only; no Lean verification.",
            "b=1 for ell != 5 is a Hensel-lifting condition (OPEN).",
            "b=0: 11-adic gives no information.",
            "Bad-prime set {3,11} verified only for p < 10^6 (P1 gap).",
        ],
        "reproduce": "python scripts/a0_branch.py --out data/a0_branch.json",
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--self-check", action="store_true")
    ap.add_argument("--ells", type=str, default="3,5,7,11,13")
    ap.add_argument("--K", type=int, default=5)
    ap.add_argument("--u-limit", type=int, default=20000)
    ap.add_argument("--out", type=str, default=None)
    args = ap.parse_args()

    if args.self_check:
        print(json.dumps(self_check(), indent=2))
        return

    ells = [int(e) for e in args.ells.split(",") if e.strip()]
    data = build_data(ells, args.K, args.u_limit)
    text = json.dumps(data, indent=2)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
        print(f"wrote {args.out}")
    else:
        print(text)


if __name__ == "__main__":
    main()
