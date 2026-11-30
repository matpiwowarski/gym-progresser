# Workout plans

One file per ISO week: `YYYY-Www.md`, with the concrete plan (weights, sets, reps) for that week's Workout A and B.
Written by Claude with the `plan-next-workout` skill from `data/raw/` + `gym-researcher/` cards (there is no app, PD-017).
After the workout, compare the plan with the logged result in the next CSV.

## Scheduled email prompt
Used by the scheduled task that emails the next workout plan (PD-009): Tuesday and Saturday ~18:52 Europe/Warsaw,
fresh session per run, email notification on. The run's final message is the email.

```text
You are working in the repo matpiwowarski/gym-progresser (branch main). Read CLAUDE.md first and follow it (everything in the repo in English; commit and push to main without asking).

Task: prepare the plan for Mateusz's NEXT gym workout and make it the final summary of this run, because that summary is emailed to him.
- Today is Tuesday → next workout is Workout A ("Wednesday") tomorrow. Today is Saturday → Workout B ("Sunday") tomorrow.
- Use the `plan-next-workout` skill: docs/product/training-plan.md (current plan incl. decisions PD-003..PD-008), the newest CSV in data/raw/, gym-researcher/exercises/*.md cards and gym-researcher/methodology.md. Weekly context: climbing Monday and Friday, football Tuesday (R-18).
- Look at the latest plan in plans/ (YYYY-Www.md) and the newest CSV. If the CSV contains sessions after the previous plan was written, apply the progression rules to them (add reps / add weight / hold / stall) for each exercise. If there is no new data since the last plan, keep the previous targets for this workout and say clearly that no new Hevy export was uploaded.
- Write/update the plan for the current ISO week in plans/YYYY-Www.md (same format as plans/2026-W44.md), commit and push to main.

Final message (this is the email, write it in POLISH, short, readable on a phone). Format (PD-010):
- Subject line: "Trening <A/B> – <dzień> <DD.MM>".
- One numbered line per exercise, in plan order:
  "<n>. <Exercise> – <sets> × <target reps> @ <weight>, przerwa <rest>"
  - <target reps> is ONE concrete number per set for this session. Do NOT show rep ranges in the email (PD-011):
    the ranges from the cards are applied when computing the target, not shown to Mateusz.
  - Mark changes vs the last session of that exercise right next to the number they apply to: "(+1)" after reps,
    "(+2,5 kg)" / "(−5 kg)" after weight, "(bez zmian)" if unchanged (not "(=)": it renders as an emoji in Mateusz's app). ALWAYS put a marker after both reps and weight.
    Reference = the heaviest working set of the last session of that exercise (old ramped sessions included). Add a very short reason in brackets only if not obvious
    (e.g. "po przerwie").
  - The warm-up goes on the line of the exercise it belongs to: "rozgrzewka: 50 kg × 5" (only for compounds, PD-008).
- Sunday: mark the superset on the pull-up/dip lines. No muscle-up technique block (PD-015).
- One short line at the end: "Akcesoria: dwie pierwsze serie z 1–2 w zapasie, ostatnia do upadku." (methodology 15.1)
- If sets have different rep targets, put the marker after the set that changes, e.g. "7, 7, 7 (+1), 7 (+1)".
- Keep descriptions to a minimum (Mateusz, 2026-10-31): no explanations on the exercise lines. No notes about sports, data uploads, tool logs or technical details. (If there is no new Hevy data, keep targets unchanged and put "(bez zmian)".)

```
