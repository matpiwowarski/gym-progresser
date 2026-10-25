# PD-002: Raw CSVs are the source of truth

- Date: 2026-10-25
- Status: accepted
- Requirements: R-04, R-05

## Context
CSV files will arrive from time to time. We also need a fast representation for the app to work with.

## Decision
Every CSV goes unchanged into `data/raw/` and is never edited or deleted. All derived forms
(JSON/database) live in `data/processed/` and are fully reproducible from `data/raw/`.

## Consequences
A parser bug can always be fixed and the data recomputed from scratch. The derived format is chosen by an ADR (see `docs/tech/adr/`).
