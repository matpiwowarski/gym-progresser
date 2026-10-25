# <Exercise name>

- slug: `<slug>`
- CSV aliases: <names under which the exercise appears in exports>
- last updated: YYYY-MM-DD

## Technique
## Common mistakes
## Alternatives
| Alternative | When to choose it |
|---|---|

## Rep range and intensity
Optimal rep range for Mateusz's goal, maximum sensible reps per set, target RIR. Strength vs. hypertrophy notes.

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
  plan_position: "A#1"         # workout (A=Wednesday, B=Sunday) and order in it
```

## Mateusz's history
Short analysis of this exercise in `data/raw/` (trend, best sets, stalls, suspected anomalies).

## Equipment and anomaly notes
## Sources
