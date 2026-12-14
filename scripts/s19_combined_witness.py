"""19-branch: combined primitive-divisor + auxiliary-prime witness search.

For a residual candidate with G included, write

  even branch (A=0):  Y = 11*x,  n-1 = (a_e-1)*x^ell,  x odd;
  odd  branch (A>=1): Y = 22*x,  n-1 = (a_o-1)*x^ell.

Two witness sources are combined:

  1. primitive q | x^ell - 1 with ord_q(x)=ell; q does not divide Y.
     Its witness status is the fixed integer character chi(D_a/q).
  2. auxiliary q from the pure-shape finite witness sets; it works only when
     q does not divide Y (otherwise G neutralizes it).

The script searches a finite x range and reports uncovered x.  Large primitive
divisors outside the classified range are marked UNKNOWN, never counted as
witnesses; an uncovered x is only reported when all primitive divisors are
known-bad and all auxiliary witnesses fail.

Usage:
    python3 scripts/s19_combined_witness.py --self-check
    python3 scripts/s19_combined_witness.py --xmax 200 --out data/s19_combined_witness.json
"""

import argparse
import json
import math
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import D_mod  # noqa: E402
from s19_galois_character import fixed_a  # noqa: E402
from s19_primitive_witness import D_table  # noqa: E402


def is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def pollard_rho(n):
    if n % 2 == 0:
        return 2
    while True:
        c = random.randrange(1, n)
        x = random.randrange(n)
        y = x
        d = 1
        while d == 1:
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            d = math.gcd(abs(x - y), n)
        if d != n:
            return d


def factorize(n, out):
    if n == 1:
        return
    if is_prime(n):
        out.append(n)
        return
    d = pollard_rho(n)
    factorize(d, out)
    factorize(n // d, out)


def primitive_divisors(x, ell):
    f = []
    factorize((x ** ell - 1) // (x - 1), f)
    out = []
    for q in sorted(set(f)):
        if q == ell or x % q == 0:
            continue
        if pow(x, ell, q) == 1 and pow(x, 1, q) != 1:
            out.append(q)
    return out


def char_status(q, ell, parity, bad_by_ell):
    """True=witness, False=known bad, None=unknown (q too large)."""
    if q <= 100000:
        return q not in bad_by_ell[ell][parity]
    return None


def aux_witness(q, ell, parity, x, table):
    if q <= 11 or x % q == 0:
        return False
    a = fixed_a(ell, parity) - 1
    n_minus_1 = a * pow(x, ell, 2 * q) % (2 * q)
    n_mod = (n_minus_1 + 1) % (2 * q)
    d = table[n_mod]
    return bool(d) and pow(d, (q - 1) // ell, q) != 1


def check_x(ell, parity, x, aux_qs, bad_by_ell, qmax=100000):
    prim = primitive_divisors(x, ell)
    prim_status = [(q, char_status(q, ell, parity, bad_by_ell)) for q in prim]
    primitive_ok = any(s is True for _, s in prim_status)
    primitive_unknown = any(s is None for _, s in prim_status)

    aux_ok = []
    for q in aux_qs:
        if aux_witness(q, ell, parity, x, D_table(q)):
            aux_ok.append(q)
    covered = primitive_ok or bool(aux_ok)
    return {
        "x": x,
        "covered": covered,
        "definite_uncovered": (not covered) and (not primitive_unknown),
        "primitive_divisors": prim_status,
        "primitive_witness": primitive_ok,
        "primitive_unknown": primitive_unknown,
        "auxiliary_witnesses": aux_ok,
    }


def self_check():
    # Known counterexample to primitive-only route must be rescued by auxiliaries.
    ell, parity, x = 7, "odd_Age1", 2
    assert primitive_divisors(x, ell) == [127]
    aux = [1429, 2269, 337, 29]
    bad = {7: {"odd_Age1": {127}, "even_A0": set()}}
    row = check_x(ell, parity, x, aux, bad)
    assert not row["primitive_witness"] and row["auxiliary_witnesses"], row
    return {"primitive_only_counterexample_rescued": row["auxiliary_witnesses"]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--self-check", action="store_true")
    ap.add_argument("--ells", type=str, default="7,11,13")
    ap.add_argument("--xmax", type=int, default=200)
    ap.add_argument("--out", type=str, default=None)
    args = ap.parse_args()
    if args.self_check:
        print(json.dumps({"self_check": "PASS", **self_check()}, indent=2))
        return

    chk = self_check()
    gal = json.load(open("data/s19_galois_character.json", encoding="utf-8"))
    finite = json.load(open("data/s19_finite_state.json", encoding="utf-8"))
    bad = {}
    for ell_s, rec in gal["slices"].items():
        bad[int(ell_s)] = {
            "even_A0": set(rec["bad_even_primes"]),
            "odd_Age1": set(rec["bad_odd_primes"]),
        }

    results = {}
    for ell_s in args.ells.split(","):
        ell = int(ell_s)
        aux = finite["slices"][ell_s]["chosen_witnesses"]
        rows = []
        xs = range(3, args.xmax + 1, 2) if ell % 2 else range(2, args.xmax + 1)
        for x in xs:
            rows.append(check_x(ell, "even_A0", x, aux, bad))
            rows.append(check_x(ell, "odd_Age1", x, aux, bad))
        definite = [r for r in rows if r["definite_uncovered"]]
        results[ell_s] = {
            "auxiliary_witnesses": aux,
            "states": len(rows),
            "covered": sum(r["covered"] for r in rows),
            "definite_uncovered": definite,
            "rows": rows,
        }
    data = {"self_check": chk, "parameters": {"ells": args.ells,
            "xmax": args.xmax}, "results": results,
            "boundary": "Large primitive divisors outside q<=1e5 are UNKNOWN, not failures."}
    text = json.dumps(data, indent=2)
    print(text)
    if args.out:
        Path(args.out).write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
