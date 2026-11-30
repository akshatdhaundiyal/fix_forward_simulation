"""Balance sweep: run the scripted league for named config overrides and print
the four section 13 criteria per row, with the baseline beside each.

Only numbers that do not change solved lifts are swept here (end-of-game debt
cost, report cost). Anything that moves card economics needs calibrate.py first.

    python sweep.py                      # the default grid
    python sweep.py UOD_VALUATION_COST=0.6 REPORT_COST=2
"""
import itertools
import sys

import bots
import config

DEFAULT_GRID = {
    "UOD_VALUATION_COST": [0.25, 0.6, 1.0],
    "REPORT_COST": [2, 3, 4],
}


def run_row(overrides):
    cfg = config.load(overrides)
    rows = bots.run_league(cfg)
    by = {r["name"]: r for r in rows}
    checks = bots.criteria(rows)
    return rows, by, checks


def row_line(overrides, rows, by, checks):
    flags = "".join("P" if ok else "-" for _, ok, _ in checks)
    top = rows[0]
    return "%-44s %s  winner %-15s %6.1f  measured-risk %6.1f  late-sprinter %6.1f  no-reports %6.1f  corner-cutter %6.1f" % (
        ", ".join("%s=%s" % kv for kv in overrides.items()) or "baseline",
        flags, top["name"], top["nev"], by["measured-risk"]["nev"],
        by["late-sprinter"]["nev"], by["no-reports"]["nev"], by["corner-cutter"]["nev"])


def parse(argv):
    out = {}
    for item in argv:
        key, _, value = item.partition("=")
        out[key] = float(value) if "." in value else int(value)
    return out


def main(argv):
    if argv:
        grid = [parse(argv)]
    else:
        keys = list(DEFAULT_GRID)
        grid = [dict(zip(keys, values)) for values in itertools.product(*DEFAULT_GRID.values())]
    print("flags: A measured-risk wins, B corner-cutter leads wk26 and loses, C fixed plan bottom half, D no single tactic within 5%")
    for overrides in grid:
        rows, by, checks = run_row(overrides)
        print(row_line(overrides, rows, by, checks), flush=True)


if __name__ == "__main__":
    main(sys.argv[1:])
