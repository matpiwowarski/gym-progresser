# gym-researcher

Exercise expert module (R-09). For every exercise in the training plan it keeps a card with:
technique, alternatives, the optimal rep range and progression rules.

- Cards: `exercises/<slug>.md`, template: [`exercises/_template.md`](exercises/_template.md).
- They are created by the Claude agent `gym-researcher` (`.claude/agents/gym-researcher.md`) via the `research-exercise` skill.
- Knowledge is collected offline and stored in the repo; the app runs locally and reads the `progression` block from the cards (R-02, R-03).

## Default progression approach (to be confirmed per card)
Starting point: **double progression**. You work within a rep range (e.g. 6–10); once all sets reach
the top of the range at the target reserve (RIR), the weight goes up by the smallest available increment and reps
go back to the bottom of the range. No progress for several sessions in a row triggers the "stall" rule (e.g. a deload).
The exact numbers are set by each exercise's card.
