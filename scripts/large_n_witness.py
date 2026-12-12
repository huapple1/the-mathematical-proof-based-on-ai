"""ROADMAP step 5: odd prime exponent ell with 2^ell <= n.

Verifies (COMP) the PAPER results in research/oeis-a000166/RANGE2_LARGE_N.md:

  R2-1  For ANY n>2 with a=v3(n-1)>=3: v3(D_n) = a+2.
        (P3-B valuation structure extends beyond the range-1 case u=1.)
        Proof: C_n ~ +/- (D_{3^a-1}-1) mod 3^a, and v3(D_{26}-1)=2 < a.
  R2-2  n = 4,7 (mod 9)  <=>  v3(D_n)=2  (so an odd ell never divides it).
  R2-3  a=2 is a lifting chain (v3(D_8-1)=2 = a, critical) -- recorded, OPEN.
  R2-4  Small primes q=1 mod ell cover ALL n in a tested 2^ell<=n window,
        BUT no FINITE prime set covers all n (CRT: each q leaves ~1/ell classes).
  R2-5  For q=1 mod ell, u^ell mod q takes only ell-th-power residues (~1/ell
        of F_q), compressing the witness target set.

All arithmetic uses the any-modulus period lemma D_{n+2m} == D_n (mod m),
so cost is O(m), independent of n's size.

Usage:
  python scripts/large_n_witness.py --self-check
  python scripts/large_n_witness.py --out data/large_n_witness.json
"""
import argparse
import json
import math
import sys
from collections import defaultdict

sys.path.insert(0, "scripts")
from common import D_mod, vp  # noqa: E402


# --------------------------------------------------------------------------
# modular derangement via period lemma
# --------------------------------------------------------------------------
def D_mod_fast(n, m):
    return D_mod(n % (2 * m), m)


def F_mod(n, m):
    d = D_mod_fast(n, m)
    return (-d if n & 1 else d) % m


def v3D(n, K=9):
    m = 3 ** K
    d = D_mod_fast(n, m)
    return vp(d, 3) if d else K


def C_mod(n, m):
    return (D_mod_fast(n - 1, m) + D_mod_fast(n - 2, m)) % m


def vp_of(x, p):
    v = 0
    while x % p == 0:
        x //= p
        v += 1
    return v


def is_prime(x):
    if x < 2:
        return False
    if x % 2 == 0:
        return x == 2
    for d in range(3, int(math.isqrt(x)) + 1, 2):
        if x % d == 0:
            return False
    return True


# --------------------------------------------------------------------------
# checks
# --------------------------------------------------------------------------
def check_R2_1():
    """v3(D_n)=a+2 for ANY n with a=v3(n-1)>=3 (both parities)."""
    ok = True
    fails = []
    for a in [3, 4, 5, 6]:
        for t in range(1, 60):
            if t % 3 == 0:
                continue
            n = 3 ** a * t + 1
            v = v3D(n, K=9)
            if v != a + 2:
                ok = False
                fails.append((n, a, v))
                if len(fails) > 5:
                    break
    return {"ok": ok, "fails": fails[:5]}


def check_R2_2():
    """n=4,7 mod 9 iff v3(D_n)=2 (for a=1, i.e. 3||(n-1))."""
    ok = True
    fails = []
    for n in range(3, 4000):
        a = vp_of(n - 1, 3)
        if a != 1:
            continue
        v = v3D(n, K=6)
        if v != 2 or n % 9 not in (4, 7):
            ok = False
            fails.append((n, n % 9, v))
            if len(fails) > 5:
                break
    # converse: n=4,7 mod 9 -> a=1 and v3=2
    for n in range(3, 4000):
        if n % 9 in (4, 7) and v3D(n, K=6) != 2:
            ok = False
            fails.append((n, n % 9, v3D(n, K=6)))
            break
    return {"ok": ok, "fails": fails[:5]}


def check_R2_1_reduction():
    """C_n == +/-(D_{3^a-1}-1) mod 3^a, and v3(D_26-1)=2."""
    ok = True
    fails = []
    for a in [3, 4, 5]:
        mod = 3 ** a
        d0 = (D_mod_fast(3 ** a - 1, mod) - 1) % mod
        for t in range(1, 30):
            if t % 3 == 0:
                continue
            n = 3 ** a * t + 1
            c = C_mod(n, mod)
            if c != d0 and c != (-d0) % mod:
                ok = False
                fails.append((n, a, c, d0))
                break
    return {
        "ok": ok,
        "fails": fails[:5],
        "D26_mod27": D_mod_fast(26, 27),
        "v3_D26_minus1": vp(D_mod_fast(26, 27) - 1, 3),
    }


def check_R2_3():
    """a=2 lifting chain: v3(D_n) varies; v3(D_8-1)=2 = a (critical)."""
    buckets = defaultdict(set)
    for n in range(3, 8000):
        if vp_of(n - 1, 3) == 2:
            buckets[n % 27].add(v3D(n, K=9))
    return {
        "D8_minus1_v3": vp(D_mod_fast(8, 3 ** 6) - 1, 3),
        "by_n_mod27": {str(r): sorted(v) for r, v in sorted(buckets.items())},
    }


def q_excludes(ell, q, r):
    """Does prime q=1 mod ell exclude n == r mod q from being an ell-power?"""
    d = D_mod_fast(r, q)
    if d == 0:
        return None  # q | D_n: needs valuation check, treated as unresolved
    return pow(d, (q - 1) // ell, q) != 1


def check_R2_4(ell, N=None):
    """Small primes cover all n in [2^ell, N); yet each q leaves bad classes."""
    if N is None:
        N = min(2 ** ell * 16, 40000)
    qs = [q for q in range(2, 400) if is_prime(q) and q % ell == 1 and q > ell]
    residual = []
    usage = defaultdict(int)
    for n in range(2 ** ell, N):
        if v3D(n, K=4) == 2:  # mod-9 barrier
            usage["mod9"] += 1
            continue
        found = None
        for q in qs:
            if q_excludes(ell, q, n % q) is True:
                found = q
                break
        if found:
            usage[f"q={found}"] += 1
        else:
            residual.append(n)
    # CRT obstruction: for each q, set of r mod q NOT excluded
    bad = {}
    for q in qs[:8]:
        bad[q] = sum(1 for r in range(q) if q_excludes(ell, q, r) is not True)
    return {
        "ell": ell,
        "range": [2 ** ell, N],
        "residual_count": len(residual),
        "residual_sample": residual[:10],
        "top_usage": sorted(usage.items(), key=lambda x: -x[1])[:6],
        "bad_class_count_by_q": bad,
        "finite_set_cannot_cover": all(v > 0 for v in bad.values()),
    }


def check_R2_5(ell, q):
    """u^ell mod q takes at most (q-1)/ell + 1 residues (ell-power residues)."""
    img = {pow(u, ell, q) for u in range(q)}
    return {
        "ell": ell,
        "q": q,
        "ell_power_image_size": len(img),
        "expected": (q - 1) // ell + 1,
        "fraction": len(img) / q,
    }


def necessary_survivors(ell, N):
    """n in [2^ell,N) passing ALL 3-adic necessary conditions (a=2: permissive)."""
    surv = []
    for n in range(2 ** ell, N):
        a = vp_of(n - 1, 3)
        if a == 1:
            continue  # v3(D)=2, odd ell cannot divide
        if a == 2:
            surv.append(n)  # lifting chain: keep (permissive)
            continue
        if a >= 3 and (a + 2) % ell != 0:
            continue
        surv.append(n)  # a=0: v3=0, no obstruction from 3
    return surv


def self_check():
    r1 = check_R2_1()
    r2 = check_R2_2()
    r12 = check_R2_1_reduction()
    out = {
        "R2_1_v3_an2_any_n": r1["ok"],
        "R2_2_mod9_barrier": r2["ok"],
        "R2_1_reduction": r12["ok"],
        "D26_mod27": r12["D26_mod27"],
        "v3_D26_minus1": r12["v3_D26_minus1"],
    }
    assert r1["ok"], r1
    assert r2["ok"], r2
    assert r12["ok"], r12
    assert r12["D26_mod27"] == 10 and r12["v3_D26_minus1"] == 2
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--self-check", action="store_true")
    ap.add_argument("--out", default=None)
    ap.add_argument("--ells", default="3,5,7,11,13")
    args = ap.parse_args()

    base = self_check()
    if args.self_check:
        print(json.dumps(base, indent=2))
        return

    ells = [int(x) for x in args.ells.split(",")]
    out = dict(base)
    out["R2_3_a2_lifting"] = check_R2_3()
    out["R2_4_coverage"] = [check_R2_4(e) for e in ells]
    out["R2_5_compression"] = [check_R2_5(e, min([q for q in range(e + 1, 400)
                                                   if is_prime(q) and q % e == 1]))
                               for e in ells if any(is_prime(q) and q % e == 1
                                                    for q in range(e + 1, 400))]
    out["R2_necessary_survivors_count"] = {
        str(e): len(necessary_survivors(e, min(2 ** e * 16, 40000))) for e in ells
    }
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            json.dump(out, f, indent=2, ensure_ascii=False)
        print(f"wrote {args.out}")
    print(json.dumps({
        "self_check": base,
        "coverage_residual": [(c["ell"], c["residual_count"]) for c in out["R2_4_coverage"]],
        "finite_set_cannot_cover": [c["finite_set_cannot_cover"] for c in out["R2_4_coverage"]],
        "necessary_survivors": out["R2_necessary_survivors_count"],
    }, indent=2))


if __name__ == "__main__":
    main()
