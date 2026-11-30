# ADR-0002: Data pipeline raw → processed

- Date: 2026-10-25
- Status: accepted (principle); no importer has been built. Since PD-017 (agent only) the agent reads `data/raw/`
  directly, and an importer script is only worth writing if reading the raw CSVs becomes error-prone.
- Requirements: R-04, R-05, PD-002

## Decision
1. A raw CSV goes into `data/raw/` unmodified.
2. The importer, with an adapter for the given source format, normalizes data into a common model
   (session → exercise → set: date, exercise, weight kg, reps, optional RPE/notes).
3. The result is written to `data/processed/`. The importer is idempotent: rerunning it gives the same result,
   and duplicate sessions from overlapping exports are merged.
4. Anomaly flags and user confirmations (e.g. "this was a different gym") are stored separately from raw data,
   in an overrides file, so they survive regeneration.

## Consequences
The first source format is Hevy (see `data/README.md`); the Hevy adapter is the first one to build.
