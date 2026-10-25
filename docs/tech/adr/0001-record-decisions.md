# ADR-0001: Record decisions as ADRs in the repo

- Date: 2026-10-25
- Status: accepted

## Context
The project is run across many sessions with Claude. Without written decisions, context gets lost between sessions.

## Decision
Technical decisions → `docs/tech/adr/`, product decisions → `docs/product/decisions/`. One decision per file,
increasing numbers; accepted decisions are not edited, only superseded by a new one.

## Consequences
Every new session reads `CLAUDE.md` and the relevant ADRs instead of asking again about settled matters.
