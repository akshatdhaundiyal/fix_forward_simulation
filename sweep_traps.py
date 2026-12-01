"""Sweep the three pitch-trap cards (A1, B4, C3): scale their hidden gain and risk,
re-solve lifts, re-run the league. Nothing is committed.

    python sweep_traps.py                 # default grid
    python sweep_traps.py 0.5 1.0         # gain scale, risk scale
"""
import copy
import sys

import bots
import calibrate
import config
import sweep

TRAPS = ["A1", "B4", "C3"]
GRID = [(1.0, 1.0), (0.5, 1.0), (0.25, 1.0), (0.5, 1.5), (0.25, 1.5), (0.25, 2.0)]


def trap_cards(gain_scale, risk_scale):
    cards = copy.deepcopy(config.CARDS)
    for c in cards:
        if c["id"] in TRAPS:
            c["gain"] = round(c["gain"] * gain_scale, 3)
            c["risk"] = round(c["risk"] * risk_scale)
    return cards


def run(gain_scale, risk_scale, extra=None):
    ov = dict(CARDS=trap_cards(gain_scale, risk_scale))
    result = calibrate.calibrate(ov)
    ov.update(LIFTS=result["lifts"],
              CALIBRATED_GAIN={c["id"]: c["achieved"] for c in result["cards"]})
    ov.update(extra or {})
    return sweep.run_row(ov)


COMBINED = [(g, 1.0, dict(UOD_VALUATION_COST=u, REPORT_COST=rc))
            for g in (0.5, 0.25) for u in (0.25, 0.6, 1.0) for rc in (2, 3, 4)]


def main(argv):
    if argv == ["combined"]:
        grid = COMBINED
    elif argv:
        grid = [(float(argv[0]), float(argv[1]), {})]
    else:
        grid = [(g, r, {}) for g, r in GRID]
    print("flags: A measured-risk wins, B corner-cutter leads wk26 and loses, C fixed plan bottom half, D no single tactic within 5%")
    for g, r, extra in grid:
        rows, by, checks = run(g, r, extra)
        label = dict({"trap_gain_x": g, "trap_risk_x": r}, **extra)
        print(sweep.row_line(label, rows, by, checks), flush=True)


if __name__ == "__main__":
    main(sys.argv[1:])
