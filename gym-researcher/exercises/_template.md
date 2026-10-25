# <Exercise name>

- slug: `<slug>`
- CSV aliases: <names under which the exercise appears in exports>
- last updated: YYYY-MM-DD
- general rules: [methodology.md](../methodology.md)

## Technique
## Common mistakes
## Alternatives
| Alternative | When to choose it |
|---|---|

## Rep range and intensity

| | Reps per set | Why |
|---|---|---|
| Minimum | | below this: add no weight / reduce load |
| Optimal range | | working range for Mateusz's goal |
| Maximum | | at this point add weight |
| Target RIR | | |

Strength vs. hypertrophy notes.

## Progression
When to add **reps** vs. when to add **weight**, the increment, and what to do on a stall or a bad day.

```yaml
progression:
  method: double_progression   # double_progression | linear | rpe_based
  rep_range: [6, 10]
  sets: 3
  target_rir: 2
  increment_kg: 2.5            # smallest sensible increment
  stall_sessions: 3            # sessions without progress before reacting
  on_stall: deload_10_percent
  set_structure: straight     # straight | ramp
  start_load_kg: null          # suggested load for the next session
  plan_position: "A#1"         # workout (A=Wednesday, B=Sunday) and order in it
```

## Mateusz's history
Short analysis of this exercise in `data/raw/` (trend, best sets, stalls, suspected anomalies).

## Equipment and anomaly notes
## Jeff Nippard's take
What Jeff Nippard recommends for this exercise (with links), and whether the research agrees.

## Sources
Research first (meta-analyses, studies), then coaches. Every entry with a link.
