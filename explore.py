"""Random search over scripted policies, to look for exploits.

This is NOT the balance league. The eight strategies in bots.py stay fixed. This
samples many parameter mixes of the same policy and ranks them by mean NEV, to
see whether anything beats measured-risk by a wide margin or uses a degenerate
trick. Each sample runs alone as 3 copies (one per incident variant), so whale
contract slots are not contested as they would be among 15 teams.

    python explore.py [samples] [seed]
"""
import random
import statistics
import sys

import bots
import config
import engine

MODES = ["low", "medium", "high"]
Q4_JUMPS = [(), ("D3",), ("D1",), ("D3", "D1"), ("D1", "D3", "D2")]


class Explorer(bots.Policy):
    def __init__(self, name, params):
        super().__init__(name, quality="medium", reports=True, order=params["order"],
                         p1_from=params["p1_from"], p2_from=params["p2_from"], d4=params["d4"],
                         incident=params["incident"], bespoke=params["bespoke"],
                         whale_first=params["bespoke"] and params["whale_first"])
        self.params = params

    def _candidates(self, view):
        known = self._utility(view)
        urgent = self._alert_cards(view)
        out = []
        for c in view["cards"]:
            if c["status"] != "available" or c["bespoke"] or c["stage"] is None:
                continue
            if self.order == "pitch":
                value = c["pitch_arr"] / c["cost"]
            else:
                if c["id"] not in known or known[c["id"]] < self.params["util_min"]:
                    continue
                value = known[c["id"]] * c["pitch_arr"] / c["cost"]
            rank = (0 if c["id"] in urgent else 1,
                    0 if (self.whale_first and c["seg"] == "W") else 1, -value, c["id"])
            out.append((rank, c["id"]))
        return [cid for _, cid in sorted(out)]

    def __call__(self, view, day):
        p = self.params
        quarter = view["quarter"]
        self.reports = p["reports_q"][quarter - 1]
        acts = super().__call__(view, day)
        if day != 0 and self.mem.get("q_mode") != quarter:
            mode = p["quality_q"][quarter - 1]
            if mode != view["quality"]:
                acts.append(dict(type="set_quality", mode=mode))
        elif day == 0:
            acts = [a for a in acts if a["type"] != "set_quality"]
            acts.append(dict(type="set_quality", mode=p["quality_q"][0]))
        self.mem["q_mode"] = quarter
        first_q4_day = 3 * config.WEEKS_PER_QUARTER * config.DAYS_PER_WEEK
        if day == first_q4_day:
            acts += [dict(type="queue_add", card=c) for c in p["q4_jump"]]
        if day == first_q4_day + 1 and p["q4_jump"]:
            names = {c["id"]: c["name"] for c in config.CARDS}
            ids = {cid: it["id"] for it in view["queue"] if it["kind"] == "card"
                   for cid in p["q4_jump"] if names[cid] == it["label"]}
            for pos, cid in enumerate(c for c in p["q4_jump"] if c in ids):
                acts.append(dict(type="queue_reorder", item=ids[cid], position=pos))
        return acts


def sample(rng):
    return dict(
        quality_q=[rng.choice(MODES) for _ in range(4)],
        reports_q=[rng.random() < 0.7 for _ in range(4)],
        p1_from=rng.choice([None, 1, 2, 3, 4]),
        p2_from=rng.choice([None, 1, 2, 3]),
        d4=rng.random() < 0.7,
        incident=rng.choice(["fix", "fix", "patch"]),
        bespoke=rng.random() < 0.4,
        whale_first=rng.random() < 0.5,
        util_min=rng.choice([0, 30, 50, 70]),
        order=rng.choice(["value", "value", "pitch"]),
        q4_jump=list(rng.choice(Q4_JUMPS)),
    )


def run_sample(cfg, params):
    teams = [(n, "x", Explorer("x", params)) for n in (1, 2, 3)]
    res = bots.run_game(cfg, teams)
    nevs = [r["score"]["nev"] for r in res.values()]
    first = list(res.values())[0]
    return statistics.mean(nevs), statistics.mean(r["score"]["uod"] for r in res.values()), first["weekly"][-1]


def describe(p):
    q = "".join(m[0].upper() for m in p["quality_q"])
    r = "".join("R" if x else "-" for x in p["reports_q"])
    return "quality %s reports %s P1 %s P2 %s D4 %s %s %s util>=%d %s Q4 %s" % (
        q, r, p["p1_from"], p["p2_from"], "y" if p["d4"] else "n", p["incident"],
        "whale" if p["bespoke"] else "-", p["util_min"], p["order"], ",".join(p["q4_jump"]) or "-")


def main(argv):
    n = int(argv[0]) if argv else 400
    rng = random.Random(int(argv[1]) if len(argv) > 1 else 1)
    cfg = config.load()
    base = run_sample(cfg, dict(quality_q=["medium"] * 4, reports_q=[True] * 4, p1_from=2, p2_from=None,
                                d4=True, incident="fix", bespoke=False, whale_first=False,
                                util_min=50, order="value", q4_jump=[]))
    print("measured-risk equivalent: NEV %.1f UOD %.1f" % base[:2])
    results = []
    for i in range(n):
        p = sample(rng)
        nev, uod, arr = run_sample(cfg, p)
        results.append((nev, uod, arr, p))
        if (i + 1) % 100 == 0:
            print("  %d samples" % (i + 1), flush=True)
    results.sort(key=lambda r: -r[0])
    print("\nTop 12 of %d (NEV, final UOD, ARR52):" % n)
    for nev, uod, arr, p in results[:12]:
        print("%7.1f %5.1f %6.2f  %s" % (nev, uod, arr, describe(p)))
    beat = [r for r in results if r[0] > base[0]]
    print("\n%d of %d samples beat the measured-risk equivalent (%.1f); best %.1f, +%.1f%%" % (
        len(beat), n, base[0], results[0][0], 100 * (results[0][0] / base[0] - 1)))
    print("median NEV %.1f" % statistics.median(r[0] for r in results))


if __name__ == "__main__":
    main(sys.argv[1:])
