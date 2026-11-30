# gym-researcher

Exercise expert module (R-09). For every exercise in the training plan it keeps a card with:
technique, alternatives, the optimal rep range and progression rules.

- Cards: `exercises/<slug>.md`, template: [`exercises/_template.md`](exercises/_template.md).
- They are created by the Claude agent `gym-researcher` (`.claude/agents/gym-researcher.md`) via the `research-exercise` skill.
- **One card per exercise** Mateusz does. It is the local knowledge base: when Mateusz asks about an exercise,
  Claude answers from its card (min/optimal/max reps, how to progress, technique, alternatives).
- Sources: verified research first; Jeff Nippard (Mateusz's preferred coach) is checked for every exercise.
- Knowledge is collected offline and stored in the repo; the planner (Claude, `plan-next-workout`) applies the `progression` block from the cards (R-02, R-03).

## Default progression approach (to be confirmed per card)
Starting point: **double progression**. You work within a rep range (e.g. 6–10); once all sets reach
the top of the range at the target reserve (RIR), the weight goes up by the smallest available increment and reps
go back to the bottom of the range. No progress for several sessions in a row triggers the "stall" rule (e.g. a deload).
The exact numbers are set by each exercise's card.

## Exercise cards

| Slot | Exercise | Rep range | Increment (kg) |
|---|---|---|---|
| A#1, B#1 | [Bench Press (Barbell)](exercises/barbell-bench-press.md) (Sunday = volume day) | 5–7 (Sun 6–8) | 2.5 |
| A#2 | [Pull Up (Weighted)](exercises/weighted-pull-up.md) | 4–6 | 2.5 |
| A#3 | [Chest Fly (Machine)](exercises/machine-chest-fly.md) | 8–12 | 2.5 |
| A#4 | [Single Arm Lateral Raise (Cable)](exercises/cable-single-arm-lateral-raise.md) | 12–20 | 1.25 |
| A#5 | [Single Arm Triceps Pushdown (Cable)](exercises/cable-single-arm-triceps-pushdown.md) | 8–15 | 1.25 |
| A#6 | [Bicep Curl (Machine)](exercises/machine-bicep-curl.md) | 8–12 | 2.5 |
| A#7 | [Leg Press Horizontal (Machine)](exercises/machine-horizontal-leg-press.md) | 8–12 | 5 |
| B#2a | [Pull Up (explosive, "Dynamic & high")](exercises/pull-up.md) | 5–8 | 0 |
| B#2b | [Chest Dip (Weighted)](exercises/weighted-chest-dip.md) | 6–10 | 2.5 |
| B#3 | [Iso-Lateral Row (Machine)](exercises/machine-iso-lateral-row.md) | 8–12 | 2.5 |
| B#4 | [Lat Pulldown (Cable)](exercises/cable-lat-pulldown.md) | 8–12 | 2.5 |
| B#5 | [Behind the Back Curl (Cable)](exercises/cable-behind-the-back-curl.md) | 8–15 | 2.5 |
| B#6 | [Overhead Triceps Extension (Cable)](exercises/cable-overhead-triceps-extension.md) | 8–12 | 2.5 |
| B#7 | [Rear Kick (Machine)](exercises/machine-rear-kick.md) | 10–15 | 2.5 |
| – | [Incline Bench Press (Barbell)](exercises/barbell-incline-bench-press.md) | removed (PD-004), kept for history | |

Goal docs: [flat bench press](goals/flat-bench-press.md), [muscle-up](goals/muscle-up.md). General rules: [methodology.md](methodology.md).
