"""19-branch a=2: fixed-integer Galois character formulation.

Instead of using q | Y^ell - 1 (which gives n == 20/11 mod q), split by the
parity of n and use a fixed ell-th power c^ell:

  A = 0   (n even):  c = 11,  a_even = 9*11^(ell-1) + 1.
  A >= 1  (n odd):   c = 22,  a_odd  = 9*2^ell*11^(ell-1) + 1.

Since Y/c is integral in the corresponding parity branch, Zsigmondy gives a
primitive prime q of (Y/c)^ell - 1.  Then ord_q(Y/c) = ell, q == 1 (mod ell),
q does not divide Y (hence not G), and

    n == a_even or a_odd (mod q),

with matching parity.  Therefore D_n mod q = fixed integer D_a mod q.  The
witness condition is the ell-th power residue character of the FIXED integer
D_a, so it is a Frobenius character of Q(zeta_ell, D_a^(1/ell)).

Usage:
    python3 scripts/s19_galois_character.py --self-check
    python3 scripts/s19_galois_character.py --out data/s19_galois_character.json
"""

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from s19_primitive_witness import sieve, D_table  # noqa: E402


def fixed_a(ell, parity):
    if parity == "even_A0":
        return 9 * 11 ** (ell - 1) + 1
    if parity == "odd_Age1":
        return 9 * (2 ** ell) * 11 ** (ell - 1) + 1
    raise ValueError(parity)


def c_for(ell, parity):
    return 11 if parity == "even_A0" else 22


def classify(ell, q, parity, tbl):
    a = fixed_a(ell, parity)
    r = a % (2 * q)
    d = tbl[r]
    if d == 0:
        status = "zero"
        witness = False
    elif pow(d, (q - 1) // ell, q) == 1:
        status = "ell_power_residue"
        witness = False
    else:
        status = "ell_nonresidue"
        witness = True
    return {"q": q, "a_mod_2q": r, "D_a_mod_q": d,
            "status": status, "witness": witness}


def self_check():
    # Congruence algebra: if (Y/c)^ell == 1 mod 2q, then n == a mod 2q.
    for ell in (7, 11, 13):
        for parity in ("even_A0", "odd_Age1"):
            c = c_for(ell, parity)
            a = fixed_a(ell, parity)
            for q in (29, 43, 71, 127):
                if q % ell != 1 or q == 11:
                    continue
                inv11 = pow(11, -1, q)
                for Y in range(c, c + 3 * q):
                    if (Y - c) % c != 0 or pow(Y * pow(c, -1, q) % q, ell, q) != 1:
                        continue
                    # Only n mod q comes from the primitive-divisor relation;
                    # parity fixes which of the two lifts modulo 2q is used.
                    n0 = (9 * pow(Y, ell, q) * inv11 + 1) % q
                    r = n0 if n0 % 2 == a % 2 else n0 + q
                    assert r % (2 * q) == a % (2 * q), (ell, parity, q, Y, r)
    # D table consistency.
    for q in (29, 43, 53):
        tbl = D_table(q)
        for r in (0, 1, 7, q + 3):
            from common import D_mod
            assert tbl[r % (2 * q)] == D_mod(r % (2 * q), q)
    return {"congruence": "PASS", "D_table": "PASS",
            "counterexample": counterexample_check()}


def counterexample_check():
    """Verify the explicit failure of the primitive-divisor-only proposition.

    ell=7, odd branch, Y/22=2 (so Y=44, A=2, t=1, G=1).  Phi_7(2)=127 and
    ord_127(2)=7.  The fixed odd-branch residue a gives D_a mod 127 = 103,
    which is a 7th-power residue; hence q=127 cannot witness this Y.
    """
    from common import D_mod
    ell = 7
    q = 127
    parity = "odd_Age1"
    a = fixed_a(ell, parity)
    d = D_mod(a % (2 * q), q)
    assert pow(2, ell, q) == 1 and pow(2, 1, q) != 1
    assert (2 ** ell - 1) // (2 - 1) == q
    assert d == 103
    assert pow(d, (q - 1) // ell, q) == 1
    Y = 44
    n = 9 * Y ** ell // 11 + 1
    assert n % q == a % q
    assert D_mod(n % (2 * q), q) == d
    return {"ell": 7, "Y": 44, "x": 2, "q": 127,
            "D_a_mod_q": 103, "is_7th_power_residue": True}


def build_data(ells, qmax):
    chk = self_check()
    slices = {}
    for ell in ells:
        rows = {"even_A0": [], "odd_Age1": []}
        bad = {"even_A0": [], "odd_Age1": []}
        for q in sieve(qmax):
            if q <= 11 or q % ell != 1:
                continue
            tbl = D_table(q)
            for parity in rows:
                rec = classify(ell, q, parity, tbl)
                rows[parity].append(rec)
                if not rec["witness"]:
                    bad[parity].append(q)
        slices[ell] = {
            "a_even": fixed_a(ell, "even_A0"),
            "a_odd": fixed_a(ell, "odd_Age1"),
            "c_even": 11,
            "c_odd": 22,
            "candidate_primes": len(rows["even_A0"]),
            "bad_even_count": len(bad["even_A0"]),
            "bad_odd_count": len(bad["odd_Age1"]),
            "bad_even_primes": bad["even_A0"],
            "bad_odd_primes": bad["odd_Age1"],
            "both_witness_count": sum(
                e["witness"] and o["witness"]
                for e, o in zip(rows["even_A0"], rows["odd_Age1"])),
            "records": rows,
        }
    return {
        "strategy": ("fixed-integer power residue character: "
                     "q primitive divisor of (Y/c)^ell-1 gives n == a mod q"),
        "self_check": chk,
        "parameters": {"ells": ells, "qmax": qmax},
        "slices": slices,
        "galois_statement": (
            "For q == 1 mod ell, the witness status is the ell-th power residue "
            "symbol of fixed D_a; it is a Frobenius character of "
            "Q(zeta_ell, D_a^(1/ell))/Q."),
        "boundary": ("This solves the Galois-character gate only.  It does NOT prove "
                     "that Phi_ell(Y/c) always has a primitive divisor outside the "
                     "bad Frobenius set."),
        "reproduce": "python scripts/s19_galois_character.py "
                     "--out data/s19_galois_character.json",
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--self-check", action="store_true")
    ap.add_argument("--ells", type=str,
                    default="7,11,13,17,19,23,29,31,37,41,43")
    ap.add_argument("--qmax", type=int, default=100000)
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
