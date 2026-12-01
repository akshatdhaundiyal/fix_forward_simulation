"""Sweep the whale contract values with the trap gains at half: the NEV multiple on
bespoke ARR, the capacity tax per contract, and the signed ARR of B1 and C1.
Nothing is committed.

    python sweep_whales.py
"""
import itertools

import calibrate
import sweep
import sweep_traps

TRAP_GAIN_X = 0.5
MULTS = [2.0, 1.5, 1.0]
TAXES = [0.8, 1.6]
SIGNED_X = [1.0, 0.6]
DEBT_COSTS = [0.25, 1.0]


def cards_with(signed_x):
    cards = sweep_traps.trap_cards(TRAP_GAIN_X, 1.0)
    for c in cards:
        if c.get("bespoke"):
            c["signed"] = round(c["signed"] * signed_x, 3)
    return cards


def main():
    base = dict(CARDS=cards_with(1.0))
    result = calibrate.calibrate(base)   # contract cards are not solved, so one solve serves every row
    fixed = dict(LIFTS=result["lifts"], CALIBRATED_GAIN={c["id"]: c["achieved"] for c in result["cards"]})
    print("flags: A measured-risk wins, B corner-cutter leads wk26 and loses, C fixed plan bottom half, D no single tactic within 5%")
    for u, m, t, s in itertools.product(DEBT_COSTS, MULTS, TAXES, SIGNED_X):
        ov = dict(fixed, CARDS=cards_with(s), UOD_VALUATION_COST=u, BESPOKE_VALUE_MULT=m,
                  BESPOKE_CAPACITY_TAX=t)
        rows, by, checks = sweep.run_row(ov)
        label = dict(debt=u, whale_mult=m, tax=t, signed_x=s)
        wc = by["whale-chaser"]["nev"]
        print(sweep.row_line(label, rows, by, checks) + "  whale-chaser %6.1f" % wc, flush=True)


if __name__ == "__main__":
    main()
