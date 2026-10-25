---
name: research-exercise
description: Create or refresh an exercise card in gym-researcher/exercises (technique, alternatives, rep range, sourced progression rules). Use for new exercises in the plan or when progression in an exercise has stalled.
---

1. Determine the exercise `slug` and its CSV aliases.
2. Run the `gym-researcher` agent with the exercise name, context (goal: weight progression, 2 workouts/week,
   history from `data/processed/` if available) and the card path.
3. Check the card: every number has a source, and the `progression` block is valid YAML matching the template.
4. Commit and push to `main`.
