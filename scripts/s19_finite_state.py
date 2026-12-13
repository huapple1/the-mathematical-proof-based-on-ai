"""19-branch, ell >= 7: finite-state auxiliary-witness closure automation.

Residual shape (after V2 / V11 / GP = W3 valuation obstructions):

    n - 1 = 2^(ell*A) * 3^2 * 11^c,        c = -1 (mod ell),

with the additional Hensel condition ell | v_3(D_n), i.e. n modulo 3^ell lies
in the 19-branch Hensel set S_ell = {n mod 3^ell : v_3(D_n) >= ell}.

This script turns the pair (A, c) into a FINITE state machine:

  * S_ell has exactly 9 classes (computed from the p-adic falling-factorial
    expansion, no O(3^ell) table);
  * for a fixed s in S_ell and a residue class c, a discrete logarithm modulo
    3^ell determines the congruence class of A modulo phi(3^ell) = 2*3^(ell-1);
  * for an auxiliary prime q = 1 (mod ell), n mod q depends only on
    A mod ord_q(2^ell) and c mod ord_q(11); both periods are small.

A prime q covers a state (s, c) only if it kills D_n for EVERY A residue
compatible with (s, c).  A greedy set-cover over finite c classes produces a
witness set and a zero-residue certificate for each ell slice.

Without --include-good-ell-powers this is a COMP certificate for the pure
2/3/11 residual shape.  With that flag, G^ell is included and the automation
detects a structural obstruction: a good auxiliary prime q can itself divide
G, forcing n == 1 mod q and D_n == 0 mod q, so all such witnesses are killed.
No bad primes q == 1 (mod ell) were found in the searched range for ell >= 7.

This is COMP (plus the elementary obstruction theorem), not Lean.

Usage:
    python3 scripts/s19_finite_state.py --self-check
    python3 scripts/s19_finite_state.py --out data/s19_finite_state.json
    python3 scripts/s19_finite_state.py --include-good-ell-powers \
        --out data/s19_finite_state_with_g.json
"""

import argparse
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import D_mod  # noqa: E402


# ---------------------------------------------------------------------------
# elementary number theory helpers
# ---------------------------------------------------------------------------

def lcm(a, b):
    return a // math.gcd(a, b) * b


def factorize(n):
    """Trial-division factorization; sufficient for the ranges used here."""
    n = int(n)
    assert n >= 1
    f = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def sieve(limit):
    if limit < 2:
        return []
    s = bytearray(b"\x01") * (limit + 1)
    s[0:2] = b"\x00\x00"
    for i in range(2, math.isqrt(limit) + 1):
        if s[i]:
            s[i * i:limit + 1:i] = b"\x00" * (((limit - i * i) // i) + 1)
    return [i for i in range(2, limit + 1) if s[i]]


def multiplicative_order(a, m):
    """ord_m(a), assuming gcd(a, m) = 1; factor m-1 by trial division."""
    a %= m
    if math.gcd(a, m) != 1:
        return None
    phi = m - 1
    fac = factorize(phi)
    order = phi
    for p in fac:
        while order % p == 0 and pow(a, order // p, m) == 1:
            order //= p
    return order


def build_D_table(m):
    """D_k mod m for 0 <= k < 2m, built once in O(m)."""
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


def residue_witness(n, ell, q, table):
    """D_n is an ell-th power mod q => zero or ell-th power residue."""
    d = table[n % (2 * q)]
    return bool(d) and pow(d, (q - 1) // ell, q) != 1


# ---------------------------------------------------------------------------
# F_n = (-1)^n D_n modulo 3^k from the falling-factorial expansion
# ---------------------------------------------------------------------------

def F_mod_3k(n, k):
    """F_n = sum_{t>=0} (-1)^t n*(n-1)*...*(n-t+1) mod 3^k.

    Among any 3k consecutive integers at least k are divisible by 3, so
    t >= 3k contributes valuation >= k and may be dropped.
    """
    m = 3 ** k
    nm = n % m
    total = 1 % m
    prod = 1 % m
    for t in range(1, 3 * k):
        prod = prod * ((nm - t + 1) % m) % m
        total = (total - prod if t % 2 else total + prod) % m
    return total


def hensel_classes(max_k):
    """S_k = {n mod 3^k : v_3(D_n) >= k}, k = 5..max_k, on n == 19 mod 27."""
    out = {}
    classes = [19 + 27 * j for j in range(9)]
    out[5] = classes
    for k in range(5, max_k):
        mod = 3 ** (k + 1)
        step = 3 ** k
        nxt = set()
        for r in classes:
            for j in range(3):
                cand = (r + j * step) % mod
                if F_mod_3k(cand, k + 1) == 0:
                    nxt.add(cand)
        classes = sorted(nxt)
        out[k + 1] = classes
    return out


# ---------------------------------------------------------------------------
# Pohlig-Hellman for the cyclic group (Z/3^k)^×
# ---------------------------------------------------------------------------

def dlog_3_group(h, y, n, m):
    """log_h(y), where h has order 3^n modulo m."""
    base = pow(h, 3 ** (n - 1), m)
    table = [pow(base, d, m) for d in range(3)]
    x = 0
    z = y % m
    for i in range(n):
        t = pow(z * pow(h, -x, m) % m, 3 ** (n - 1 - i), m)
        d = table.index(t)
        x += d * 3 ** i
    return x % (3 ** n)


def dlog_generator(g, y, k):
    """log_g(y) modulo 3^k; g must be a generator of (Z/3^k)^×.

    Every generator of (Z/3^k)^× is congruent to -1 modulo 3, hence the
    exponent parity is read from y mod 3 and the remaining 3-part is handled
    by the subgroup <g^2> of order 3^(k-1).
    """
    m = 3 ** k
    phi = 2 * 3 ** (k - 1)
    parity = 0 if y % 3 == 1 else 1
    y2 = y * pow(g, -parity, m) % m
    x3 = dlog_3_group(pow(g, 2, m), y2, k - 1, m)
    x = parity + 2 * x3
    if pow(g, x, m) != y % m:
        raise AssertionError("dlog_generator failed")
    return x % phi


# ---------------------------------------------------------------------------
# finite-state closure for one ell
# ---------------------------------------------------------------------------

class AuxPrime:
    __slots__ = ("q", "ordA", "ord11", "gcdA", "Lq", "table",
                 "bad", "g_powers", "g_zero")

    def __init__(self, q, ell, phi):
        self.q = q
        self.ordA = multiplicative_order(pow(2, ell, q), q)
        self.ord11 = multiplicative_order(11, q)
        self.gcdA = math.gcd(phi, self.ordA)
        self.Lq = lcm(ell, lcm(self.ord11, self.gcdA))
        self.table = build_D_table(q)
        # bad prime: D_{q-1} == 1 mod q, so q cannot be a good-prime factor
        # of G in the residual shape.  For a good q, q | G is allowed and
        # forces G^ell == 0 mod q.
        self.bad = D_mod(q - 1, q) == 1 % q
        powers = {pow(x, ell, q) for x in range(1, q)}
        self.g_zero = not self.bad
        self.g_powers = sorted(powers | ({0} if self.g_zero else set()))


def compatible_A_residues(inf, ell, phi, E_s, dK, c):
    """All A mod ordA compatible with (s,c), given log_g((s-1)/9) = E_s."""
    gA = inf.gcdA
    if gA == 1:
        a0 = 0
    else:
        rhs = (E_s - dK * c) % gA
        a0 = rhs * pow(ell, -1, gA) % gA
    step = phi % inf.ordA
    return sorted({(a0 + t * step) % inf.ordA for t in range(inf.ordA // gA)})


def prime_covers(inf, ell, phi, E_s, dK, c, cache, include_g=False):
    """Does q kill every (A, G) state compatible with (s, c)?

    Without G, A is pinned to a small class by the 3-adic discrete log.
    With G^ell included, the ell-th power map is bijective on (Z/3^ell)^×,
    so G can absorb any 3-adic discrepancy: A ranges over ALL residues mod
    ord_q(2^ell), and G^ell ranges over all ell-th power residues mod q
    (plus 0 when q is a good prime and may divide G).
    """
    q = inf.q
    key = (q, E_s, c % inf.Lq, include_g)
    if key in cache:
        return cache[key]

    if include_g:
        if inf.g_zero:
            # q itself may be one of the good primes in G: n == 1 mod q,
            # hence D_n == 0 mod q and q cannot witness.
            cache[key] = False
            return False
        base11 = 9 * pow(11, c, q) % q
        ok = True
        for h in inf.g_powers:
            base = base11 * h % q
            for ares in range(inf.ordA):
                nq = (pow(2, ell * ares, q) * base + 1) % q
                if not residue_witness(nq, ell, q, inf.table):
                    ok = False
                    break
            if not ok:
                break
        cache[key] = ok
        return ok

    ok = True
    for ares in compatible_A_residues(inf, ell, phi, E_s, dK, c):
        nq = (pow(2, ell * ares, q) * 9 * pow(11, c, q) + 1) % q
        if not residue_witness(nq, ell, q, inf.table):
            ok = False
            break
    cache[key] = ok
    return ok


def close_slice(ell, classes, qmax, max_l, max_states, include_g=False):
    m = 3 ** ell
    phi = 2 * 3 ** (ell - 1)
    g = pow(2, ell, m)
    dK = dlog_generator(2, 11 % m, ell)
    # Every s in S_ell satisfies s == 19 (mod 27), hence v_3(s-1) = 2
    # exactly and the division by 9 is an integer division.
    E = {s: dlog_generator(g, (s - 1) // 9, ell) for s in classes}

    aux = {}
    for q in sieve(qmax):
        # q = 11 is already used by the V11 valuation obstruction, and 11 is
        # not invertible modulo q, so it is outside this residue model.
        if q > 2 and q != 11 and q % ell == 1:
            inf = AuxPrime(q, ell, phi)
            if inf.Lq <= max_l:
                aux[q] = inf

    # Universe starts with the single c class c = -1 mod ell.
    L = ell
    c0 = ell - 1
    uncovered = [(s, c0) for s in classes]
    chosen = []
    cache = {}
    rounds = []

    while uncovered:
        best = None
        for q, inf in aux.items():
            L2 = lcm(L, inf.Lq)
            if L2 > max_l:
                continue
            if len(classes) * (L2 // ell) > max_states:
                continue
            covered, remain = [], []
            for s, c in uncovered:
                for c2 in range(c, L2, L):
                    if prime_covers(inf, ell, phi, E[s], dK, c2, cache,
                                    include_g=include_g):
                        covered.append((s, c2))
                    else:
                        remain.append((s, c2))
            if not covered:
                continue
            key = (-len(covered), L2, q)
            if best is None or key < best[0]:
                best = (key, q, inf, L2, covered, remain)

        if best is None:
            return {
                "ell": ell,
                "closed": False,
                "include_good_ell_powers": include_g,
                "reason": "no prime increased coverage",
                "details": ("every good auxiliary prime q can itself divide G, "
                            "forcing n == 1 mod q and D_n == 0 mod q"),
                "aux_good_primes": sorted(q for q, i in aux.items() if not i.bad),
                "aux_bad_primes": sorted(q for q, i in aux.items() if i.bad),
                "states_left": len(uncovered),
                "period_L": L,
                "chosen_witnesses": chosen,
            }

        _, q, inf, L2, covered, remain = best
        L = L2
        uncovered = remain
        chosen.append(q)
        rounds.append({
            "q": q,
            "ord_2^ell": inf.ordA,
            "ord_11": inf.ord11,
            "gcd_phi_ordA": inf.gcdA,
            "period_L": L,
            "newly_covered": len(covered),
            "states_left": len(uncovered),
        })

    # Independent replay of the final certificate.
    replay_ok = True
    for s in classes:
        for c in range(ell - 1, L, ell):
            if not any(prime_covers(aux[q], ell, phi, E[s], dK, c, cache,
                                    include_g=include_g)
                       for q in chosen):
                replay_ok = False
                break
        if not replay_ok:
            break

    return {
        "ell": ell,
        "closed": bool(chosen) and replay_ok and not uncovered,
        "include_good_ell_powers": include_g,
        "aux_good_primes": sorted(q for q, i in aux.items() if not i.bad),
        "aux_bad_primes": sorted(q for q, i in aux.items() if i.bad),
        "replay_ok": replay_ok,
        "hensel_classes_mod_3^ell": classes,
        "c_period_L": L,
        "c_classes": L // ell,
        "state_count": len(classes) * (L // ell),
        "chosen_witnesses": chosen,
        "greedy_rounds": rounds,
        "witness_set_kills_all_states": replay_ok and not uncovered,
    }


# ---------------------------------------------------------------------------
# self-check and driver
# ---------------------------------------------------------------------------

def self_check():
    # Falling-factorial truncation against the direct recurrence.
    for k in range(3, 9):
        m = 3 ** k
        for n in (19, 39, 46, 208, 694, 2152, 15274, 100000):
            direct = D_mod(n % (2 * m), m)
            sign = -direct if n % 2 else direct
            assert F_mod_3k(n, k) == sign % m, (k, n)

    # Known Hensel class counts up to k=12.
    hs = hensel_classes(12)
    assert len(hs[5]) == 9
    for k in range(5, 13):
        assert len(hs[k]) == 9, (k, len(hs[k]))
    assert hs[7] == sorted([208, 451, 694, 937, 1180, 1423, 1666, 1909, 2152])

    # Discrete logs in (Z/3^k)^×.
    for k in (3, 5, 7, 10):
        m = 3 ** k
        assert pow(2, dlog_generator(2, 11, k), m) == 11 % m
        g = pow(2, 7, m)
        y = (19 - 1) // 9
        assert pow(g, dlog_generator(g, y, k), m) == y

    # ell=5 sanity: the greedy machinery must also close the known slice.
    five = close_slice(5, hensel_classes(7)[5], qmax=300, max_l=5000,
                       max_states=5000)
    assert five["closed"], five

    # With G^ell included, a good auxiliary prime q can divide G itself, so
    # n == 1 mod q and q can never be a residue witness.  Verify that the
    # same greedy machinery detects the obstruction.
    seven_g = close_slice(7, hs[7], qmax=300, max_l=5000, max_states=5000,
                          include_g=True)
    assert not seven_g["closed"], seven_g
    assert seven_g["aux_bad_primes"] == [], seven_g

    return {
        "F_truncation": "PASS",
        "hensel_class_counts_5_to_12": {str(k): len(hs[k]) for k in range(5, 13)},
        "dlog_generator": "PASS",
        "ell5_regression": five["chosen_witnesses"],
        "ell7_with_G_obstruction": "PASS",
    }


def build_data(ells, qmax, max_l, max_states, include_g=False):
    checked = self_check()
    max_k = max(ells) if ells else 5
    hs = hensel_classes(max_k)
    slices = {}
    for ell in ells:
        print(f"[s19-finite-state] ell={ell} ...", file=sys.stderr)
        slices[ell] = close_slice(ell, hs[ell], qmax, max_l, max_states,
                                  include_g=include_g)
    all_closed = all(v["closed"] for v in slices.values())
    shape = ("n-1 = 2^(ell*A)*9*11^c*G^ell (good-prime ell powers included)"
             if include_g else
             "n-1 = 2^(ell*A)*9*11^c (pure residual shape)")
    boundary_g = (
        "Good auxiliary primes cannot be used as residue witnesses once G^ell is "
        "included: taking G divisible by q gives n == 1 mod q and D_n == 0 mod q. "
        "Only bad primes q (D_{q-1} == 1 mod q) would survive; none were found "
        "among q == 1 mod ell in the searched range for ell >= 7."
        if include_g else
        "Covers the pure 2/3/11 residual shape; the good-prime ell-th-power "
        "factor of n-1 is not included in this mode."
    )
    out_name = ("data/s19_finite_state_with_g.json" if include_g else
                "data/s19_finite_state.json")
    return {
        "strategy": "19-branch residual shape " + shape
                    + "; finite-state model by Hensel classes + auxiliary witnesses",
        "self_check": checked,
        "parameters": {"ells": ells, "qmax": qmax, "max_l": max_l,
                       "max_states": max_states,
                       "include_good_ell_powers": include_g},
        "slices": slices,
        "all_requested_slices_closed": all_closed,
        "boundaries": [
            "COMP certificate only; no Lean verification.",
            boundary_g,
            "Witness sets are produced per ell by greedy set cover; minimality "
            "is not claimed.",
        ],
        "reproduce": f"python scripts/s19_finite_state.py --out {out_name}"
                     + (" --include-good-ell-powers" if include_g else ""),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--self-check", action="store_true")
    ap.add_argument("--ells", type=str,
                    default="7,11,13,17,19,23,29,31,37,41,43")
    ap.add_argument("--qmax", type=int, default=3000)
    ap.add_argument("--max-l", type=int, default=200000)
    ap.add_argument("--max-states", type=int, default=200000)
    ap.add_argument("--include-good-ell-powers", action="store_true",
                    help="include G^ell with G a product of good primes")
    ap.add_argument("--out", type=str, default=None)
    args = ap.parse_args()

    if args.self_check:
        print(json.dumps({"self_check": "PASS", **self_check()}, indent=2))
        return

    ells = sorted({int(x) for x in args.ells.split(",") if x.strip()})
    data = build_data(ells, args.qmax, args.max_l, args.max_states,
                      include_g=args.include_good_ell_powers)
    text = json.dumps(data, indent=2)
    print(text)
    if args.out:
        Path(args.out).write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
