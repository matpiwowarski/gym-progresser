# CLAUDE.md

Instructions for Claude Code working in this repository.

## Context
gym-progresser is a **local** web app that plans the next strength workout from CSV history,
a training plan and progression knowledge. Owner: Mateusz. Full requirements: `docs/product/requirements.md`.

## Where things go
- A requirement, scope change, or "what the app should do" decision → `docs/product/` (requirements, `decisions/PD-XXX-*.md`).
- A "how we build it" decision (stack, data format, algorithm) → `docs/tech/adr/XXXX-*.md` (skill `record-decision`).
- Engineering rules → `docs/tech/conventions.md`. Architecture → `docs/tech/architecture.md`.
- Exercise knowledge → `gym-researcher/exercises/<slug>.md` (agent `gym-researcher`, skill `research-exercise`).
- Unresolved issues → `docs/product/open-questions.md`. Do not guess; add a question.

## Hard rules
1. **`data/raw/` is append-only.** A new CSV is added as a new file; existing files are never edited or deleted.
   Enforced by the hook `.claude/hooks/protect_raw_data.py`.
2. Everything in `data/processed/` must be reproducible from `data/raw/` with a single command.
3. The app runs locally only: no external services at runtime, training data never leaves the machine.
4. Progression recommendations must be justified: historical data + a source from `gym-researcher/` (with a link).
5. **One main branch `main`, no PRs.** When a piece of work is ready: commit and push to `main` right away,
   without asking for approval, and keep working. Commit in small chunks, as often as possible.
6. **Everything in the repo is in English**: code, identifiers, commit messages and all documentation.
   (Conversations with Mateusz may be in Polish.)

## Answering questions about an exercise
When Mateusz asks about an exercise, answer from `gym-researcher/exercises/<slug>.md` (and `gym-researcher/methodology.md`).
If the card is missing or does not cover the question, run the `research-exercise` skill and update the card first.

## Skills
- `import-training-csv`: ingest a new training CSV file.
- `plan-next-workout`: plan the next workout.
- `research-exercise`: create/refresh an exercise card in `gym-researcher/`.
- `record-decision`: record a product (PD) or technical (ADR) decision.
