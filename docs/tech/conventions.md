# Engineering conventions

## General
- Everything in the repo is in English: code, identifiers, comments, commit messages and documentation.
- Small, focused changes. Every non-trivial decision gets an ADR.
- Reference requirements by ID (`R-08`) in ADRs, tests and commit messages.

## Data
- `data/raw/` is append-only; file name: `YYYY-MM-DD_<source>.csv` (export date).
- `data/processed/` is generated; regenerated with a single command (to be defined with ADR-0003).
- Internal units: kilograms as floating-point numbers; dates in ISO 8601.
- Exercises are identified by a canonical `slug` (e.g. `barbell-bench-press`); CSV aliases are mapped in the catalog.

## Domain logic
- Pure, deterministic functions with no file/network/clock access ("today" is passed as a parameter).
- Every recommendation returns a `reason` (why this target) and a reference to the knowledge source.
- Anomaly thresholds and progression rules are configurable, not hard-coded.

## Tests
- Unit tests for the importer, anomaly detection, progression and scheduling.
- Fixtures are built from real fragments of CSVs in `data/raw/`.

## Git
- One branch, `main`; no PRs and no asking for approval.
- Every finished piece of work: commit and push to `main` right away. Small, frequent commits.
