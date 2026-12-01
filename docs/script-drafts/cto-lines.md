# CTO script lines: draft for the organiser

Where the wording lives: `SCRIPT_CARDS` in `config.py` (a server-only key, so editing it does not change the game digest). The unprompted Q1 line and the "asked" answers are the spec's own text and are not redrafted here. Only the traffic-light lines below were open.

## Rules the lines follow

- The CTO knows the band (green up to 15, amber up to 30, red above) and nothing finer. Never give a number, a feature name that is the culprit, or a hint about which feature to build.
- One line per visit, said in the actor's own words. Amber and red say what to do about the platform, not what to build.
- Debt now costs 1.5 Cr per point at the end, so a red line should sound serious. Green should never sound like permission to stack risk.
- If a team asks "how many points of debt?" or "what do we score?", the CTO answers: "I do not give numbers. I tell you how it feels from here."

## Traffic-light lines

| Quarter | Green | Amber | Red |
| :--- | :--- | :--- | :--- |
| 2 | "The platform looks healthy. Watch what you ship next." | "Errors are creeping up. I would fund a quality buffer before the next big build." | "The platform is not healthy. Stop stacking features until some of this is paid down." |
| 3 | "Stable so far. The reliability work is paying off." | "Latency and errors are rising. Peak season is close, so plan for it." | "I am worried about peak season. Without hardening, expect an outage." |
| 4 | "The platform is in good shape going into the round." | "There are still shortcuts on the platform. Do not add many more." | "The platform is carrying a lot of shortcuts. Expect them to cost you at the audit." |

Those are the lines already in the build. The alternates below say the same thing in a different voice, so the actor can pick whichever suits their style, or vary them between teams so teams do not overhear the same sentence.

| Quarter | Green, alternate | Amber, alternate | Red, alternate |
| :--- | :--- | :--- | :--- |
| 2 | "I am not losing sleep. Keep an eye on the next big one." | "I am starting to see slow pages and odd errors. A quality buffer now is cheaper than later." | "We are borrowing against the platform and the bill is due. Pause the big builds." |
| 3 | "Quiet on my side. Do not get cocky before peak season." | "My dashboards are drifting the wrong way. Harden before the rush, not during it." | "If peak season hits us like this, we go down. I would harden first and build second." |
| 4 | "Clean enough that the audit should not hurt." | "A handful of shortcuts are still open. Another big build will cost you at the audit." | "There are a lot of open shortcuts. At the audit every one gets priced, and the bill will be big." |

## Quarter 4 closing line (every band)

"Auditors arrive at quarter end. Every unresolved shortcut gets priced."

Optional sharper version, since debt is priced at 1.5 Cr a point: "Auditors arrive at quarter end. Every unresolved shortcut gets priced, and the price is not small."

## For the actor

- Say the line, then stop. Do not volunteer the other bands' wording.
- A team may book the CTO once per quarter, so the same team hears a different band only if their platform changed.
- If a team is red in Q4 and asks what clears the most, the answer stays the spec's: "The audit readiness sprint."
