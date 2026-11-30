# PD-017: Agent only, no web app

- Date: 2026-11-30
- Status: accepted (Mateusz: "in the end there will be no app, only the agent")
- Requirements: R-03, R-05, R-08, R-10, R-12, R-19
- Supersedes: PD-005 (planning before the dashboard UI)
- Amends: PD-001 (the repo is no longer private)

## Context
The project started as a local web app with a dashboard (R-12) and a planning engine (PD-005, ADR-0003).
Since 2026-10-25 every plan has been produced by Claude in this repo with the `plan-next-workout` skill, the
`gym-researcher` cards and the scheduled email (PD-009). That works, and no application code was ever written.
On 2026-11-30 Mateusz also made the repository public.

## Decision
gym-progresser is an **agent, not an app**. Claude (Claude Code), working in this repository, is the product:
- it ingests Hevy CSV exports (`import-training-csv`),
- plans the next workout from the history, the training plan and the exercise cards (`plan-next-workout`),
- keeps the exercise knowledge base up to date (`gym-researcher`, `research-exercise`),
- delivers the plan by email through a scheduled task (PD-009),
- tracks progress in generated Markdown reports (`reports/progress.md`, built by `tools/progress_report.py`).

No web app, dashboard UI, server or database will be built. Small helper scripts in `tools/` are fine when they
make the agent's work reproducible (e.g. reports, parsing).

## Consequences
- ADR-0003 (web stack) is rejected. The architecture describes the agent's workflow instead of app modules.
- "The app" / "the engine" in older documents now means the agent following `gym-researcher/methodology.md`.
- The repository is public: training history, the weekly routine and the plans are visible to anyone.
  No secrets or credentials may be committed (see `CLAUDE.md`).
