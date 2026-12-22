# Requirements: gym-progresser

Source: Mateusz's description from 2026-10-25, updated 2026-11-30 (PD-017: agent only, no app).
IDs (R-xx) are stable so code and ADRs can reference them.

## Goal
**R-01.** The primary goal: help me progress, i.e. lift heavier weights week after week in the most optimal way.
**R-02.** Recommendations are based on two inputs: my historical data and knowledge from the internet
about how to progress (collected by `gym-researcher`).

## Environment
**R-03.** There is **no app**: the product is Claude working in this repository (PD-017). No hosted service, accounts
or database; all data, knowledge and plans live in the repo. The repo is public (since 2026-11-30).

## Data
**R-04.** From time to time I upload training `.csv` files. The raw files are stored in the repo as the
**source of truth** and are never overwritten.
**R-05.** CSV data may be transformed into JSON files or another form if that makes the agent's work
easier or more reliable. Any processed form must be reproducible from the raw CSVs.

## Weekly context
**R-18.** Besides the 2 gym workouts, every week Mateusz plays **football once**, goes **bouldering once** and does
**rope climbing (longer routes) once**. Progression must account for this extra load: a lot of pulling, grip,
forearm and biceps work (climbing) and leg/conditioning load (football). These activities are not in the CSV.
Usual days: **climbing Monday and Friday, football Tuesday**. Full week: Mon climbing, Tue football, Wed gym (A), Fri climbing, Sun gym (B); confirmed 2026-10-31. So Wednesday's workout is ~24 h after football and
~48 h after climbing; Sunday's is ~48 h after climbing.

## Training plan
**R-06.** I train twice a week, usually on Wednesday and Sunday, but sometimes on other days.
**R-07.** I have a separate plan for "Wednesday" and a separate plan for "Sunday". The plan defines which
exercises I want to progress in.
**R-08.** The agent plans the **next workout**: it picks the right plan (A/B) and gives target weights,
sets and reps for every exercise. The day of the week must not be a hard key (see R-06).
Every target must beat the last performed result (more weight, or more reps on at least one set): no repeated targets (PD-018).

## Priorities
**R-13.** The top progression priority is the **flat barbell bench press** (chest).
**R-14.** A skill goal: progress towards doing a **muscle-up**.
**R-15.** In the plan, exercise names, their order and the number of sets are fixed by Mateusz. The rep range,
maximum reps and progression method (when to add weight vs. reps) come from `gym-researcher`.

## gym-researcher
**R-09.** A separate `gym-researcher` module is an expert on every exercise I do. For each exercise:
- how to perform it technically,
- what the alternatives are,
- **most importantly:** the optimal number of reps and how to progress.

**R-16.** gym-researcher keeps one local Markdown card per exercise with min / optimal / max reps and how to
progress, so Claude can answer questions about any exercise from that file.
**R-17.** Knowledge must come from verified research and reliable sources. Jeff Nippard is the preferred coach source.

## Anomalies
**R-10.** The agent detects anomalies: results much higher or much lower than usual.
**R-11.** Such an anomaly most likely means a different gym or a different machine with a different
weight scale. Anomalies must not distort progression planning (they must not be treated as normal progress or regression).

## Delivery: planning and notifications
**R-19.** First priority is **planning and notifications**, not the visual layer: Mateusz wants to receive the plan for
the upcoming Wednesday and Sunday workouts (and reminders).
**R-20.** Notifications are sent **by email** for now (PD-009).

## Progress tracking
**R-12.** Progress over time (weights, volume, records) for exercises in the plan is shown in a generated Markdown
report, `reports/progress.md` (`python3 tools/progress_report.py`). No dashboard UI (PD-017).
