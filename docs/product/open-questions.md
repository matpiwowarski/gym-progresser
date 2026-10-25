# Open questions

Once a question is resolved, move the answer into `requirements.md` or a PD decision and remove it from here.

Resolved: Q-01 (CSV format: Hevy export, described in `data/README.md`), Q-02 (plan: `training-plan.md`).

| # | Question | Relates to | Status |
|---|---|---|---|
| Q-03 | How to mark a different gym/machine: automatic detection only, or also manual confirmation and assigning a "location"? | R-10, R-11 | open |
| Q-04 | Should the app account for subjective feedback (RPE/RIR, how I felt) if the CSV doesn't contain it? (RPE is empty in the Hevy export so far.) | R-08 | open |
| Q-05 | What weight increments are available (1.25 kg plates, 5 kg machine steps, etc.)? | R-08 | open |
| Q-06 | How does internet knowledge get into the app: exercise cards prepared by Claude in the repo (offline), or should the app fetch anything itself? Default assumption is the former, because of R-03. | R-02, R-09 | open |
| Q-07 | The first CSV arrived via chat (Claude saves it to `data/raw/`). Should the app also have its own import button? | R-04 | open |
| Q-08 | Off-plan sessions ("Szybki trening", "Evening workout", with a trainer): count them towards progression normally, or separately? | R-08 | open |
| Q-09 | Iso-Lateral Row (Machine): is the logged weight the total or per side? | R-08, R-12 | open |
| Q-10 | Bodyweight: log it (and how often) so bodyweight/weighted pull-ups and dips can use total load? | R-12, R-14 |  open |
| Q-11 | Pull Up (B#1): add a note per set with pull height (chest / sternum / waist) to track muscle-up readiness? | R-14 | open |
| Q-12 | What does the "Muscle up" note on Lat Pulldown (Machine) mean? | R-14 | open |
| Q-13 | Notifications: which channel (Hevy routine update, calendar event, email, phone push, Claude chat) and when (e.g. evening before the workout)? | R-19 | open |
| Q-14 | Climbing/football days: which days of the week, so gym sessions within 24–48 h can be flagged as possibly fatigued? | R-18 | open |
