# Fix Forward

A live product-management simulation. One Python server, one browser console per team.

## Run the game

Python 3.10 or newer, standard library only. No Node and no internet are needed.

```powershell
uv run python server.py --teams 3 --seconds-per-day 0.2 --new-game
```

The server prints the admin password and each team's code, and starts paused. Teams open `http://<server address>:8000/` and enter their code. Plain `python3 server.py` works the same way.

## Tests

```powershell
uv run python -m unittest discover -s tests
npm --prefix web run test
npm --prefix web run typecheck
```

## Change the console

The console source is in `web/` (Vite, React, TypeScript, Tailwind, shadcn/ui). Node 20 or newer is needed on the machine where you edit it, and nowhere else.

```powershell
npm --prefix web install
npm --prefix web run build
```

The build writes `static/`, which the server serves and which **is committed**. Rebuild and commit `static/` together with any change under `web/`, so every laptop that clones the repo runs the same console. For live editing, run `npm --prefix web run dev`; it proxies `/api` to a server on port 8000.

## Debrief on the projector

After the operator triggers the final reveal on the admin screen, the projector shows four views, switched with the number keys on the projector laptop: 1 ranking by valuation, 2 hidden-debt curves for the week-26 leader, the final winner and the biggest collapse, 3 each of those teams' error rate with the CTO's light week by week, 4 the hidden target gains of AI Copilot, Partner marketplace API and AI meeting summaries. Before the reveal none of this is available.

## When something breaks (operator runbook)

Never add `--new-game` while recovering: it moves the saved game aside and starts a new one. Every command below keeps the game. The server always comes back **paused**; resume it from the admin screen.

| What happened | What to run | Takes |
| :--- | :--- | :--- |
| The server process died or the laptop rebooted | On the same laptop: `python server.py --state-dir state --admin-password <same> --stakeholder-password <same>` | Seconds: 0.4 to 0.8 s to answer on a small log, 2.4 s on a 16-team full-length log |
| The primary laptop is dead | On the spare, stop `replicate.py`, give the spare the primary's address (organiser's step, see below), then run the same command as above | Seconds, plus the address change |
| The log is gone but a snapshot file survives | `python server.py --state-dir state --from-snapshot <snapshot file> [--registry <teams.json>]` | Seconds. Team charts start at the snapshot's day |
| The router was pulled or Wi-Fi dropped | Nothing on the server. Consoles show a connection banner and recover on their own when the network returns | None |

Use the same admin and stakeholder passwords as the dead server, or the screens will ask for new ones. Team codes come with the saved game, so teams keep their codes.

**Spare laptop.** Before the event, on the spare, run this and leave it running. It copies the log, the team registry and the newest snapshot every 5 seconds, so a takeover loses at most the last 5 seconds of actions.

```powershell
python replicate.py --primary <primary address>:8000 --admin-password <admin password> --state-dir state
```

If it prints `STOPPED: ... differ`, the primary was restarted from a snapshot or began a new game. Start the copy again in a fresh `--state-dir`. Taking over the primary's address is covered next.

### Taking over the address

Teams type one address, so the spare must answer on the primary's. Pick one setup at the venue router, once, before the event.

**Setup A: a fixed address that either laptop can claim (works with any router).**

1. In the router's admin page, find the DHCP range (for example 192.168.0.100 to 192.168.0.199). Choose an address outside it, for example `192.168.0.10`. This is the server address. Write it on the runbook card and on the sheet teams are given.
2. On the primary, set its Wi-Fi or Ethernet adapter to that fixed address. The subnet mask and gateway are the router's own (usually `255.255.255.0` and `192.168.0.1`). On Windows: `netsh interface ip set address name="Wi-Fi" static 192.168.0.10 255.255.255.0 192.168.0.1`. Use the adapter's real name from `netsh interface show interface`.
3. Leave the spare on automatic addressing, so the two laptops never claim the same address at once. Run `replicate.py --primary 192.168.0.10:8000 ...` on it as above.
4. Allow Python through the Windows firewall on both laptops (private network) the first time the server starts, or teams cannot connect.

**Takeover, when the primary is dead or unreachable:**

1. Switch the primary off, or turn off its Wi-Fi, so the address is free. Two laptops on one address breaks both.
2. On the spare, stop `replicate.py`, then set its adapter to the same fixed address: `netsh interface ip set address name="Wi-Fi" static 192.168.0.10 255.255.255.0 192.168.0.1`.
3. Start the server there with the recovery command from the table (same state directory, same passwords). It comes back paused.
4. Open `http://192.168.0.10:8000/` on the spare and check the admin screen shows the right day and team count, then resume.
5. Consoles reload on their own. Teams keep their codes.

**Setup B: a router that can reserve addresses by hardware address.** Reserve `192.168.0.10` for the primary's hardware address. For a takeover, change the reservation to the spare's hardware address and restart the spare's adapter (or `ipconfig /renew`). It needs no `netsh` change on the laptops, but it needs the router's admin page open and reachable during the incident, so keep the login on the runbook card. Use setup A when unsure.

**Rehearse it.** Run the whole takeover once before the event (kill the primary mid-game, follow the steps, time them) and write down the time taken. The recovery bar is 5 minutes. Undo the fixed address afterwards: `netsh interface ip set address name="Wi-Fi" dhcp`.

**Prove it.** Both scripts start real server processes and exit non-zero on any failure:

```powershell
python drill.py                       # kills, spare takeover, bare-snapshot start, full-length log
python loadtest.py                    # 16 teams, 20 consoles polling every 3 s, one game day per second (about 7 minutes)
python loadtest.py --full-length      # the event's pace, about 90 minutes
```

Measured on the build laptop, 25 November 2026:

| Check | Result | Bar |
| :--- | :--- | :--- |
| Hard kill mid-quarter, inside a checkpoint break, mid action burst | Back in 0.4 to 0.8 s, no acknowledged action lost, no day lost | 5 minutes |
| Spare started from the follower's copy | Back in 0.5 s, nothing lost older than the last pull | 5 minutes |
| Start from a bare snapshot after deleting the log | Back in 0.5 s, carried on 28 days | 5 minutes |
| Rebuild of a 16-team log to day 360 | 2.4 s | 1 minute |
| Load: 16 teams and 20 consoles, 11,890 requests, one full game | 0 errors, p99 under 70 ms for every kind of request, clock ticks p95 within 6% of target | 0 errors, p99 under 1 s, ticks within 25% |
| Load at the event pace (13 s per game day, 60 s checkpoint breaks, about 90 minutes): 16 teams, 20 consoles, 78,028 requests | 0 errors, p99 under 90 ms for every kind of request, ticks median 13.023 s and worst 13.065 s, replay after the run passed | 0 errors, p99 under 1 s, ticks within 25% |

## Where things are

- `fix_forward_build_spec_v3.md`: the game design. `DECISIONS.md`: why it is that way, and every build decision.
- `config.py`: every game number. `engine.py`: the pure simulation. `bots.py` and `calibrate.py`: balance testing.
- `server.py`, `game.py`, `clock.py`, `store.py`: the server, clock, event log and snapshots.
- `replicate.py`, `drill.py`, `loadtest.py`: the spare laptop follower, the failure drill and the load test.
- `docs/plans/`: the plan for each build stage.
