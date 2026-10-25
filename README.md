# gym-progresser

A local web app that plans my next workout and tracks progress, based on my training `.csv` files,
my training plan and knowledge about progression. Main goal: lift heavier weights week after week
in the most optimal way.

## Repository map

| Location | Contents |
|---|---|
| [`docs/product/`](docs/product/) | Requirements, product decisions, open questions |
| [`docs/tech/`](docs/tech/) | Architecture, technical decisions (ADRs), engineering conventions |
| [`data/`](data/) | Raw CSV files (source of truth), processed data, training plans |
| [`gym-researcher/`](gym-researcher/) | Exercise expert module: technique, alternatives, rep ranges, progression |
| [`.claude/`](.claude/) | Claude Code harness: skills, `gym-researcher` agent, hooks |
| [`CLAUDE.md`](CLAUDE.md) | Working rules for Claude in this repo |

Status: requirements phase. No application code yet.
