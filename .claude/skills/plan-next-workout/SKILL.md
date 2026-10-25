---
name: plan-next-workout
description: Plan Mateusz's next workout (plan A/B, weights, sets, reps) from his history and the gym-researcher cards. Use when Mateusz asks what to do in the next workout.
---

1. Determine which plan comes next (A "Wednesday" / B "Sunday") from the **last session**, not the day of the week (R-06, R-08).
2. For each exercise in the plan (`docs/product/training-plan.md` / `data/plans/`):
   - take the history from `data/processed/`, skipping sessions flagged as anomalies,
   - apply the `progression` block from `gym-researcher/exercises/<slug>.md`,
   - compute the target: weight × sets × reps, rounded to the available load increment.
3. Give a one-sentence justification for each target (what happened last time, which rule applied).
4. Once the app exists, the result must match its `progression-engine`; a mismatch is a bug to report.
