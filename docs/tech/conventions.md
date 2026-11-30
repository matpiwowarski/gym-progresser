# Engineering conventions

## General
- Everything in the repo is in English: code, identifiers, comments, commit messages and documentation.
- Small, focused changes. Every non-trivial decision gets an ADR.
- Reference requirements by ID (`R-08`) in ADRs, tests and commit messages.

## Data
- `data/raw/` is append-only; file name: `YYYY-MM-DD_<source>.csv` (export date).
- `data/processed/` and `reports/` are generated; each is regenerated with a single command.
- Internal units: kilograms as floating-point numbers; dates in ISO 8601.
- Exercises are identified by a canonical `slug` (e.g. `barbell-bench-press`); CSV aliases are mapped in the catalog.

## Planning
- Every target comes with a reason (why this target) and a reference to the knowledge source.
- Anomaly thresholds and progression rules live in `gym-researcher/methodology.md` and the cards, not in ad-hoc judgement.

## Scripts (`tools/`)
- Python 3, standard library only, runnable with `python3 tools/<script>.py` from the repo root.
- Deterministic output, so regenerated files only change when the data changes.

## Public repo
- The repo is public: no secrets, tokens, email addresses or other private data in files or commit messages.

## Git
- One branch, `main`; no PRs and no asking for approval.
- Every finished piece of work: commit and push to `main` right away. Small, frequent commits.
