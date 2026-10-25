# PD-009: Workout plan notifications by email

- Date: 2026-10-25
- Status: accepted (Mateusz: "email for now")
- Requirements: R-19, R-20

## Decision
The plan for the next workout is emailed to Mateusz the evening before each workout:
**Tuesday ~19:00 (for Wednesday) and Saturday ~19:00 (for Sunday)**, Europe/Warsaw time.

First implementation: a Claude Code scheduled task (fresh session per run) that reads the repo, writes/updates the
plan in `plans/`, pushes it, and the run summary (the plan) is emailed to Mateusz via the scheduled task's email
notification. A dedicated mail integration (Gmail connector or SMTP from the local app) can replace it later.

## Consequences
The plan email leaves the local machine (accepted by Mateusz; exception to PD-001 for notifications only).
Plans are only as fresh as the last CSV in `data/raw/`: Mateusz should upload the Hevy export after each workout.
