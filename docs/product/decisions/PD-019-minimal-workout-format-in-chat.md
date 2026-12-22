# PD-019: Minimal workout write-up in chat

- Date: 2026-12-22
- Status: accepted (Mateusz, 2026-12-22: "as little text as possible, only exercise, reps, sets, weight and the difference")
- Requirements: R-08
- Related: PD-010, PD-011 (plan email format)

## Context
Workout plans posted to Mateusz in chat carried warm-ups, rests, rule explanations and notes. He wants them shorter.

## Decision
When a workout is written out for Mateusz in chat, post only one line per exercise, in plan order:
`<n>. <Exercise> – <sets> × <reps> @ <weight> (<change vs last result>)`
No warm-ups, rests, justifications or notes in the message. Those stay in `plans/YYYY-Www.md`.
The change marker follows PD-010 (e.g. "+1", "+2,5 kg", "bez zmian"), written in Polish.

## Consequences
- The `plan-next-workout` skill writes the full plan to `plans/` and replies in chat with the minimal list only.
- The scheduled plan email keeps PD-010/PD-011 until Mateusz says it should change too.
