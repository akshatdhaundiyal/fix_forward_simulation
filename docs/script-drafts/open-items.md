# Open organiser items: drafts and recommendations

Everything here is a draft for the organiser to edit or reject. Nothing in this file has been applied to `config.py` or the engine. The CTO lines are in `cto-lines.md`.

## 1. Decline conversation: which checkpoint

**Recommendation: checkpoint 2 (end of week 26).**

The spec puts the decline conversation at checkpoint 1, but B1 only unlocks in Q2 and applications run weeks 14 to 17, so at checkpoint 1 nobody has applied or declined yet. The slots are awarded at the end of week 17, so the first checkpoint where "teams that did not apply" is known is checkpoint 2.

The server already accepts the decline result once per team at any time, so no code change is needed. The only change is the MC's run of show: the three decline actors work the room at checkpoint 2, not checkpoint 1. Whale trust moves by +5, 0 or −5 at that point, which still leaves two quarters for it to matter (peak season at week 28 checks Whale trust through the outage rule).

Alternative: checkpoint 3 (end of week 39). Later, but it leaves only Q4 for Whale trust to show up, and it collides with the week-39 churn alerts.

## 2. "Biggest collapse" in the debrief

**Recommendation: keep the current rule, the largest drop from a team's peak weekly ARR to its final ARR.**

It picks a team the room remembers as doing well and then losing it, which is what the debrief wants to talk about. Alternatives and why not:

- Largest fall in rank between week 26 and the end: depends on how many other teams moved, so it can name a team that did nothing wrong.
- Largest hidden-debt peak: the screen then shows the team with the worst debt rather than the one that lost the most. That may be the corner-cutter, who never led.

One caveat to tell the MC: the rule uses weekly ARR from history, which leaves out bespoke contract ARR. A whale-chaser's collapse can look slightly smaller than it was.

## 3. Incident alert wording

The alert shows the symptom only, never the cause (spec 6.3). Current text is short and does not say where to look. Draft alternatives, each cause-free and still pointing at the funnel explorer:

| Incident | Current | Draft |
| :--- | :--- | :--- |
| 1 (week 6) | "Retention is falling." | "Retention has started falling. Open the funnel explorer and find where." |
| 2 (ship in weeks 15 to 24) | "Activation has dropped sharply." | "Activation dropped sharply after your last release. Find which users it hit." |
| 3 (week 33) | "Paid conversion has fallen." | "Paid conversion has fallen. Check who is not paying, and when it began." |
| Week 39, whale | "A whale account (about 3 Cr ARR) is at risk of leaving in Q3." | "A whale account, about 3 Cr of ARR, is talking about leaving. Ask its account lead what would change their mind." |
| Week 39, mid-market | "Mid-market accounts are evaluating a competitor over reporting." | "Mid-market accounts are looking at a competitor, and reporting comes up in every conversation." |

Check before using: the incident symptoms live in `INCIDENTS` in `config.py`, which is a game key, so changing them changes the config digest and needs a new game or a restart that accepts the new digest. The week-39 alert text is in `ALERTS` and is a plain display string. Edit them between runs, not in the middle of one.

## 4. One-page printed incident packet (spec section 11 fallback)

Used only if the server is down for more than 10 minutes. One page per team, no rehearsal, root-cause exercise while the operator recovers. Print three versions (A, B, C) and hand out by team number modulo 3: team numbers 3, 6, 9 and so on get A; 1, 4, 7 get B; 2, 5, 8 get C. (Check the mapping against `VARIANT_ORDER` before printing: variant is `VARIANT_ORDER[team number % 3]`, so remainder 0 is A, 1 is B, 2 is C.)

**Page layout (same for every team):**

1. **Alert.** "Retention has started falling." No cause.
2. **Table.** Weekly churn, before and after week 6, for each segment and each slice (all-account, annual plans, monthly plans, new cohort, old cohort, web, mobile). Fill the one slice where it moved with a clear jump (about double) and the rest flat. These numbers are illustrative; fill from a run of the real engine for the variant if you want fidelity.
3. **Support tickets and p99 latency by hour** for the affected segment, so the pattern of when it happens is visible.
4. **Question.** "Pick the most likely cause: external load, organic growth, your own release, vendor." Then "What would you do first?" with three choices: patch, targeted fix, rollback.
5. **Answer box** the MC reads out last. The correct answer for incident 1 depends on the variant: A is a bulk job from one whale, B is organic traffic growth in Self-Serve, C is vendor degradation on annual-plan renewals. All three are fixed by a targeted fix.

The three data tables are generated from the engine in `incident-packet-tables.md` (script: `make_packet_tables.py`). They show a team that has not acted, so they match what its console would show: variant A raises Whale churn and p99 latency, variant B raises Self-serve churn and p99, variant C raises churn on annual plans only with p99 flat. Rerun the script after any change to the frozen numbers before printing.

## 5. Briefing note on the changed numbers

The frozen numbers change what the briefing should say. Suggested wording for the MC (no hidden numbers):

- "At the end, your valuation counts your ARR, your trust with customers, and a price on the shortcuts still sitting in your product. That price is steep, so do not carry a pile of shortcuts to the finish."
- "Bespoke contracts are worth the money they bring in, but each one takes a slice of your build capacity every week for the rest of the year."
- "A report costs build time and tells you what a feature is likely to be worth. Not every feature that sounds exciting adds much."

Do not give per-point debt prices or the exact trap-card gains in the briefing: the first is spec section 3.4 hidden, and the second is what the debrief reveals.

Any printed handout that quotes the NEV formula must read: non-bespoke ARR times the trust multiple, plus bespoke ARR times 1.0, minus 1.5 Cr per hidden debt point, minus penalties.

## 6. Still needs a person

- The router model and venue network details (README runbook has placeholders).
- A rehearsal with the frozen numbers, including the address takeover timed end to end.
- Who operates the server on the day.
