# Fix Forward: event-day guide (draft)

Three parts: a one-page handout for teams, the rehearsal plan, and the operator checklist. Every number below is the frozen value from `config.py` and the spec. Replace the placeholders in angle brackets once the venue and the operator are known. Nothing here is verified at the venue.

---

## 1. Team handout (one page, printed or on the briefing slide)

**What you run.** A software product with ₹25 Cr of annual recurring revenue (ARR). You have 52 simulated weeks in four quarters. One simulated day lasts 13 seconds, so a week is about 90 seconds and a quarter about 20 minutes. The game pauses for 7 minutes at the end of weeks 13, 26 and 39.

**What you decide.** You have the same build capacity every week. Use it by queueing features, running reports, and fixing problems. You can reorder the queue and change quality mode at any time. During a pause you can reorder the queue, book stakeholders and respond to incidents. Nothing ships during a pause.

**Quality mode.** Low builds faster and leaves more shortcuts behind. High builds slower and leaves almost none. Medium sits between.

**Reports.** A segment report costs build time. It tells you what each available feature is likely to be worth for that segment, and any churn warnings. It is the only place you will see those scores.

**Hidden shortcuts.** Every feature you ship can leave shortcuts in the product. You are never shown the amount. You will see their effects (more errors, slower pages, unhappier customers), and your CTO will tell you how the platform feels if you book them.

**Stakeholders.** You can book the VP Sales, a key customer's account lead and the CTO. Each team can book each of them once per quarter for a three-minute meeting, and each stakeholder has only five places per quarter, first come. They are useful and they are biased. Only reports give you utility scores.

**Incidents.** Things will go wrong. An alert tells you the symptom, never the cause. Use the funnel explorer and the operations view to find where and when, then choose how to respond.

**Peak season.** A load surge arrives in weeks 28 to 30. The week before, the platform is checked.

**How you are ranked.** The leaderboard shows live ARR and trust. The final ranking is a valuation measured at the end of week 52: your ARR counted with a multiple that rises with customer trust, plus any bespoke contract value, minus a steep price on the shortcuts still in your product, minus penalties. The shortcut count and the valuation stay hidden until the debrief.

**Rules of the room.** You cannot change the clock. Your team code is private. Every team plays its own company: other teams' results do not change yours.

---

## 2. Rehearsal plan

Do this before the event, with the frozen numbers and the new alert wording. Aim for a run with at least three real teams and the stakeholder actors.

| What to check | How | Pass |
| :--- | :--- | :--- |
| Incident difficulty | Watch which cause each team picks first for incidents 1 to 3 | 50% to 70% of teams pick the correct cause first time (spec 13) |
| Pace | Count team actions per quarter | At least one action every 3 minutes per team, and teams talk before they click |
| Debt feels fair | Ask teams after Q4 whether the shortcut price was clear and fair | No team says it was unreadable. Note any team that lost much of its value to one patch |
| Q4 cards | Check whether teams ever queue D1 to D3 | At least some teams build one. If none do, note why (backlog) |
| Decline conversation | Run it at checkpoint 2 with three actors | 90 seconds each, results entered on the stakeholder screen, all teams done inside the 7 minutes |
| Alert wording | Read each alert aloud at the table | Teams find the right slice without being told the cause |
| Address takeover | Kill the primary mid-game and follow the README runbook on the spare | Back in under 5 minutes. Write down the time |
| Admin screen | Pause, extend a pause, change speed, trigger and cancel an incident, edit a team with a reason, restore a snapshot, final reveal | Each works and each shows in the log |
| Debrief | After the reveal press keys 1 to 4 on the projector | Four views appear instantly |
| Briefing demo | Run the 3-minute console demo from the handout | Every team opens its console and joins with its code |

After the rehearsal, record the results and anything surprising in `DECISIONS.md`. A change to a game number goes through the sweep scripts and is logged. A wording change goes into `config.py` between games, not mid-game.

---

## 3. Operator checklist

### The day before

- Charge both laptops. Keep them on power.
- On both: `git pull`, then run the test suite (`python -m unittest discover -s tests`). All must pass.
- Confirm the router: fixed address `<server address>` chosen outside the router's range, and the takeover steps from the README runbook are on a card next to the spare.
- Print the incident packets (A, B, C) from `docs/script-drafts/incident-packet-tables.md`.
- Write the admin password and the stakeholder password on the runbook card. Never put them on a projected slide.

### Before doors open

1. Primary: set its fixed address, allow Python through the firewall, then start a new game:
   `python server.py --state-dir state --teams <N> --new-game --admin-password <admin> --stakeholder-password <stakeholder>`
   It prints each team's code and starts paused.
2. Spare, on the same router: leave it on automatic addressing and run
   `python replicate.py --primary <server address>:8000 --admin-password <admin> --state-dir state`
3. Open the projector page on the room laptop and check it shows the leaderboard.
4. Open the admin screen and the stakeholder screen (three actors on one laptop each).
5. Give each team its code and the address. Check every team can join before the briefing ends.

### During the game

- Resume from the admin screen when the briefing ends. The server always comes back paused after a restart.
- At each checkpoint the game pauses by itself. Extend the pause if teams need it.
- Watch the replicator's output on the spare for `STOPPED`. If it appears, restart it in a fresh `--state-dir`.
- If something breaks, follow the runbook table in the README. Never add `--new-game` while recovering.

### The end

1. After week 52, use the final reveal on the admin screen.
2. On the projector use keys 1 to 4 to step through ranking, hidden debt, error rate with the CTO's light, and the hidden gains.
3. Save the whole `state` directory somewhere safe before shutting the server down.

### Still to fill in

- Router model and venue address: `<…>`
- Operator for the day: `<…>`
- Number of teams: `<…>`
- Who plays the three stakeholders: `<…>`
