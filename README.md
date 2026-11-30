# gym-progresser

A Claude agent that plans my next strength workout. It reads my training history (Hevy `.csv` exports),
my training plan and a sourced knowledge base about progression, and tells me exactly what to lift next time:
exercise, sets, reps and weight, with a reason for each change. Goal: lift heavier weights week after week
in the most optimal way.

**There is no app.** The project started as a plan for a local web app with a dashboard, but the agent alone
turned out to be enough, so the app was dropped ([PD-017](docs/product/decisions/PD-017-agent-only-no-app.md)).
The "product" is [Claude Code](https://claude.com/claude-code) working in this repository with the rules in
[`CLAUDE.md`](CLAUDE.md) and the skills in [`.claude/`](.claude/).

## How it works

```
Hevy export (.csv) ──▶ data/raw/            (append-only source of truth)
                           │
training plan ─────────────┤                docs/product/training-plan.md
exercise cards ────────────┤                gym-researcher/exercises/*.md + methodology.md
                           ▼
                Claude: plan-next-workout ──▶ plans/YYYY-Www.md ──▶ email before each workout
                           │
                           └──▶ reports/progress.md (tools/progress_report.py)
```

1. **Import.** After a workout I upload the Hevy export; the `import-training-csv` skill stores it unchanged in
   `data/raw/` and records the results against the plan.
2. **Plan.** The `plan-next-workout` skill picks the next workout (A or B), applies each exercise's progression rules
   (mostly double progression) to the history, skips anomalies (e.g. a different gym), and writes the plan to
   [`plans/`](plans/).
3. **Deliver.** A scheduled Claude Code task emails the plan the evening before each workout
   ([PD-009](docs/product/decisions/PD-009-email-notifications.md); prompt in [`plans/README.md`](plans/README.md)).
4. **Research.** The `gym-researcher` agent keeps one card per exercise with technique, alternatives, rep ranges and
   progression rules, each number backed by a linked source ([`gym-researcher/`](gym-researcher/)).
5. **Track.** `python3 tools/progress_report.py` regenerates [`reports/progress.md`](reports/progress.md), with one
   chart per exercise.

## Repository map

| Location | Contents |
|---|---|
| [`CLAUDE.md`](CLAUDE.md) | Working rules for the agent |
| [`.claude/`](.claude/) | Skills (`import-training-csv`, `plan-next-workout`, `research-exercise`, `record-decision`), the `gym-researcher` agent, hooks |
| [`data/`](data/) | Raw Hevy CSVs (source of truth), manual logs |
| [`plans/`](plans/) | Weekly workout plans and the progression cheat sheet |
| [`reports/`](reports/) | Generated progress report |
| [`gym-researcher/`](gym-researcher/) | Exercise knowledge base: cards, goals, methodology, source audits |
| [`docs/product/`](docs/product/) | Requirements, training plan, product decisions, open questions |
| [`docs/tech/`](docs/tech/) | Agent workflow, technical decisions (ADRs), conventions |
| [`tools/`](tools/) | Small helper scripts (Python 3, standard library only) |

## Status

In daily use since October 2026: plans for every workout are in `plans/`. The only code is
`tools/progress_report.py`; everything else is Markdown, CSV and Claude Code configuration.

This is a personal project, shared publicly as an example of using Claude Code as a training-planning agent.
The training data in `data/` is my own. Nothing here is medical advice.
