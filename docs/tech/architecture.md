# Architecture (draft)

Status: draft pending approval. The stack is not chosen yet (ADR-0003, proposed).

## Data flow

```
data/raw/*.csv  ──import──▶  data/processed/  ──▶  domain (analysis, anomalies, planning)  ──▶  UI (dashboard)
 (source of truth)          (normalized,                        ▲
                             reproducible)       data/plans/ ───┤  (plan A/B)
                                                 gym-researcher/exercises/ ─┘  (rep ranges, progression rules)
```

## Modules

| Module | Responsibility | Requirements |
|---|---|---|
| `importer` | Parses CSV (one adapter per source format), normalizes units and exercise names, writes to `data/processed/`. Idempotent. | R-04, R-05 |
| `exercise-catalog` | Exercise dictionary: canonical identifier + CSV aliases + link to the card in `gym-researcher/`. | R-07, R-09 |
| `anomaly-detector` | Compares a session with the exercise history (e.g. deviation from the median e1RM of the last N sessions) and flags sessions/sets as anomalies suspected to be a "different gym/machine". | R-10, R-11 |
| `progression-engine` | For each exercise in the plan, computes the target for the next workout (weight × sets × reps) from anomaly-free history and the rules on the exercise card. Returns a justification. | R-01, R-02, R-08 |
| `scheduler` | Picks which plan (A/B) comes next based on the last session, not the day of the week. | R-06, R-08 |
| `dashboard` (UI) | Local interface: next workout, progress charts, list of anomalies. | R-12 |
| `gym-researcher` | Exercise knowledge base (Markdown + a structured block), built offline by an agent. | R-09 |

## Key principle
Domain logic (`anomaly-detector`, `progression-engine`, `scheduler`) is pure functions with no I/O,
unit-tested on data from real CSVs. The UI and importer are thin layers around them.
