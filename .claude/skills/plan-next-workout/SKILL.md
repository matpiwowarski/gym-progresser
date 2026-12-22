---
name: plan-next-workout
description: Plan Mateusz's next workout (plan A/B, weights, sets, reps) from his history and the gym-researcher cards. Use when Mateusz asks what to do in the next workout.
---

1. Determine which plan comes next (A "Wednesday" / B "Sunday") from the **last session**, not the day of the week (R-06, R-08).
2. For each exercise in the plan (`docs/product/training-plan.md`):
   - take the history from the newest CSV in `data/raw/` (plus `data/manual/`), skipping sessions flagged as anomalies,
   - apply the `progression` block from `gym-researcher/exercises/<slug>.md`,
   - compute the target: weight × sets × reps, rounded to the available load increment.
   - the target must beat the last performed result (more weight, or more reps on at least one set); never plan a plain repeat, also after a skipped session or a gap (PD-018).
3. Give a one-sentence justification for each target (what happened last time, which rule applied).
4. Write the result to `plans/YYYY-Www.md` (same format as earlier weeks), commit and push to `main`.
5. Reply in chat with the minimal list only (PD-019): one line per exercise, `<n>. <Exercise> – <sets> × <reps> @ <weight> (<change>)`, no warm-ups, rests or explanations.
