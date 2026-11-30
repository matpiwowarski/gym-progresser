# ADR-0003: Technology stack

- Date: 2026-10-25
- Status: **rejected** on 2026-11-30: no app will be built (PD-017)
- Requirements: R-03, R-05, R-12

## Context
Local app, single user, small data volume (2 workouts a week is ~100 sessions a year).
Needed: CSV parsing, pure domain logic, charts, easy start with a single command.

## Options considered
| Option | Pros | Cons |
|---|---|---|
| A. TypeScript: Vite + React, importer as a Node script, data in JSON | One language everywhere, rich charting, no database server | JSON is less convenient for large data (irrelevant here) |
| B. TypeScript + SQLite (local Node server) | SQL queries, easy aggregations | Extra process and a database schema |
| C. Python: Streamlit + pandas + SQLite | Very fast analytical prototype | Less control over the UI, separate ecosystem |

## Proposal
Option A to start with (the data volume is small, JSON in `data/processed/` is readable and diffable in git),
with the option to move to SQLite if the need arises. Final decision after approval.
