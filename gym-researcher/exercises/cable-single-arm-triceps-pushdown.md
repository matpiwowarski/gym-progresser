# Single Arm Triceps Pushdown (Cable)

- slug: `cable-single-arm-triceps-pushdown`
- CSV aliases: `Single Arm Triceps Pushdown (Cable)` (Hevy). Different exercise: `Triceps Rope Pushdown`.
- last updated: 2026-10-25
- general rules: [methodology.md](../methodology.md)

## Technique
- High pulley, single handle; upper arm pinned to the side, slight forward lean.
- Extend the elbow fully, pause briefly, control the return to ~90° or a bit more of elbow flexion.
- Weaker arm first, match reps on the other arm. Same handle and pulley every session.

## Common mistakes
- Elbow drifting forward/back, so the shoulder and body weight help.
- Partial lockout under heavy loads.
- Jumping 2.5 kg at once (10 → 12.5 kg is +25%; history shows reps crash to 3–4).

## Alternatives
| Alternative | When to choose it |
|---|---|
| Straight-bar pushdown (both arms) | Nippard A tier, more stable, time-efficient |
| Rope pushdown | Nippard B tier; more forearm involvement |
| Overhead cable extension | More long-head growth ([Maeo 2022](https://www.strongerbyscience.com/?p=57800)); already in Workout B (#7) |

## Rep range and intensity

| | Reps per set | Why |
|---|---|---|
| Minimum | 8 | below 8: drop one step |
| Optimal range | 8–15 | hypertrophy accessory; Maeo 2022 grew the triceps with 10-rep sets 2×/week; growth similar across loads when sets are hard ([Schoenfeld 2017](https://vuir.vu.edu.au/42281/)) |
| Maximum | 15 | all 3 sets at 15 → +1.25 kg |
| Target RIR | 1 (last set 0) | low-risk isolation; hypertrophy improves closer to failure ([Robinson 2024](https://lida.sport-iat.de/ta/Record/4089104?lng=en)) |

Strength vs. hypertrophy: this is a lockout/triceps-size accessory for the bench press. Triceps are already loaded by bench (A#1)
and dips (B#2), so 3 sets is enough; more per-session volume gives diminishing returns
([Remmert/Pelland 2025 preprint](https://sportrxiv.org/index.php/server/preprint/view/537)). The wider range (8–15) absorbs the
12–14% jump of each 1.25 kg step.

## Progression
Double progression with straight sets:
1. Add reps until all 3 sets (each arm) reach 15 → +1.25 kg, aim 8+.
2. First set below 8 after the increase → back to the previous weight.
3. Do not mix loads in one session (current pattern 8.75 / 11.25 / 8.75). Rep progression is valid progress ([Plotkin 2022](https://peerj.com/articles/14142)).

Start point (2026-10-20: 8.75×10, 11.25×6, 8.75×12): **3 × 10 kg**, aim 10+ (10×12 and 10×10 done before).

```yaml
progression:
  method: double_progression
  rep_range: [8, 15]
  sets: 3                      # per arm
  target_rir: 1
  increment_kg: 1.25           # stack steps seen: 7.5, 8.75, 10, 11.25, 12.5
  stall_sessions: 3
  on_stall: deload_10_percent  # round down to the nearest stack step
  plan_position: "A#5"
```

## Mateusz's history
Source: `data/raw/2026-10-25_hevy.csv`, 6 sessions, 18 sets (2026-07-22 to 2026-10-20), all `normal`.
- Pattern: medium set, heavy set, back-off set (e.g. 10×10, 12.5×4, 7.5×15).
- Best: 10×12 (2026-07-29), 12.5×4 (2026-08-19). The heavy middle set (11.25–12.5 kg) lands at 3–6 reps, below any useful range.
- No real progress in 3 months: the load bounces between 8.75 and 12.5 kg with no rule. Straight sets should fix this.
- 2026-10-20 was an off-plan "Szybki trening" (Q-08); loads match the normal sessions, so no anomaly.

## Equipment and anomaly notes
- Cable stack in 1.25 kg steps (per Hevy). Different gyms/pulleys can have 2:1 ratios: a sudden ~2× load change means a different
  machine, not progress (R-11).
- Use add-on weights if available for smaller jumps ([micro-progressions](https://triagemethod.com/how-to-use-micro-progressions-in-the-gym/)).

## Jeff Nippard's take
- Ranks the overhand straight-bar pushdown **A tier** (would be S if it hit the long head more), rope **B tier**, and cable overhead
  extensions **S tier**; single-arm pushdowns are not rated separately
  ([BarBend summary](https://barbend.com/news/jeff-nippard-ranks-best-and-worst-triceps-exercises/), [video](https://youtu.be/OpRMRhr0Ycc)).
- Min-Max: rope pushdown 6–8 reps at RPE 9 then 10 ([Boostcamp](https://www.boostcamp.app/users/p1xXzM-jeff-nippards-min-max)).
- Research check: agrees with Maeo 2022 (overhead +28.5% vs. pushdown +19.6% long-head volume; both grew). Keeping the pushdown in
  A is fine because Workout B already has the overhead extension. We use 8–15 instead of 6–8 for the stack-jump reason above.

## Sources
- Maeo S et al. 2022, Eur J Sport Sci, doi:10.1080/17461391.2022.2100279 (PubMed https://pubmed.ncbi.nlm.nih.gov/35819335/); summary https://www.strongerbyscience.com/?p=57800
- Schoenfeld BJ et al. 2017, JSCR: low vs. high load. https://vuir.vu.edu.au/42281/
- Robinson ZP et al. 2024, Sports Medicine: proximity to failure. https://lida.sport-iat.de/ta/Record/4089104?lng=en
- Plotkin D et al. 2022, PeerJ: load vs. rep progression. https://peerj.com/articles/14142
- Remmert JF, Pelland JC et al. 2025, SportRxiv preprint: per-session volume. https://sportrxiv.org/index.php/server/preprint/view/537
- Micro-progressions (coach article): https://triagemethod.com/how-to-use-micro-progressions-in-the-gym/
- Jeff Nippard: triceps ranking https://youtu.be/OpRMRhr0Ycc ; Min-Max https://www.boostcamp.app/users/p1xXzM-jeff-nippards-min-max
