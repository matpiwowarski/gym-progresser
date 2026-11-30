# Architecture: the agent workflow

There is no application (PD-017). The system is Claude Code working in this repository: Markdown and CSV files are
the data, skills in `.claude/skills/` are the procedures, and `CLAUDE.md` holds the rules.

## Data flow

```
data/raw/*.csv ─────────────┐   (Hevy exports, append-only source of truth)
data/manual/*.csv ──────────┤   (sessions reported in chat before an export arrives)
docs/product/training-plan.md ┤ (plan A/B: exercises, order, sets; fixed by Mateusz, R-15)
gym-researcher/ ────────────┤   (exercise cards with progression rules, methodology.md)
                            ▼
                  Claude (skills) ──▶ plans/YYYY-Www.md ──▶ email (scheduled task, PD-009)
                            │
                            └──▶ reports/progress.md  (tools/progress_report.py)
```

## Components

| Component | Responsibility | Requirements |
|---|---|---|
| `import-training-csv` skill | Stores a new export unchanged in `data/raw/`, compares results with the plan, flags new exercise names and suspected anomalies. | R-04, R-10, R-11 |
| `plan-next-workout` skill | Picks the next workout (A/B) from the last session, applies each card's `progression` block and `methodology.md` to anomaly-free history, writes targets with a reason per exercise. | R-01, R-02, R-06, R-08 |
| `gym-researcher` agent + `research-exercise` skill | Keeps one sourced card per exercise (technique, alternatives, rep ranges, progression rules). | R-09, R-16, R-17 |
| `record-decision` skill | Records product (PD) and technical (ADR) decisions. | – |
| Scheduled task | Fresh Claude Code session on Tuesday and Saturday evening that updates the plan and emails it. | R-19, R-20 |
| `tools/progress_report.py` | Regenerates the progress report (one chart per exercise) from the newest CSV. Python 3, standard library only. | R-12 |
| `.claude/hooks/protect_raw_data.py` | Blocks edits to existing files in `data/raw/`. | R-04 |

## Key principles
- The repo is the only state: every plan, decision and source is a file under version control.
- Every target has a reason (last result + which rule applied) and a link to its source card (CLAUDE.md rule 4).
- Anything derived from the CSVs (reports, any `data/processed/` files) is reproducible from `data/raw/` with one command.
