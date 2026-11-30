# PD-005: Planning and notifications before the visual dashboard

- Date: 2026-10-25
- Status: superseded by PD-017 (agent only, no app)
- Requirements: R-12, R-19

## Decision
The first deliverable is the planning engine and a notification path that delivers the next workout plan.
The dashboard UI comes later. Until the engine exists, Claude writes weekly plans by hand into `plans/` using
the `plan-next-workout` skill and the gym-researcher cards.

## Consequences
ADR-0003 (stack) should favour a headless core (CLI / scheduled job) first; a UI can be added on top later.
