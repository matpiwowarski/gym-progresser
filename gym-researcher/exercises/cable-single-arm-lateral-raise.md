# Single Arm Lateral Raise (Cable)

- slug: `cable-single-arm-lateral-raise`
- CSV aliases: `Single Arm Lateral Raise (Cable)` (Hevy)
- last updated: 2026-10-25
- general rules: [methodology.md](../methodology.md)

## Technique
- Cable at about hand height (Nippard), handle in the far hand, cable crossing in front of or behind the body; stand side-on, slight lean is fine.
- Raise the arm out to the side to about shoulder height, elbow slightly bent, lead with the elbow; 2 s controlled lowering
  into the stretch across the body.
- Do all reps on the weaker side first, match reps on the other side. Same pulley height every session.

## Common mistakes
- Shrugging / swinging the torso to finish the rep (traps and momentum take over).
- Jumping 1.25 kg when the stack is this light: 2.5 → 3.75 kg is +50% (see Equipment).
- Unequal reps per side, or logging only one side.

## Alternatives
| Alternative | When to choose it |
|---|---|
| Behind-the-back cuffed cable lateral raise | Both arms at once; Nippard S tier, twice as time-efficient |
| Lean-in dumbbell lateral raise | No cable free; Nippard A tier |
| Standing dumbbell lateral raise | Hypertrophy similar to cable in trained lifters ([Larsen 2025](https://www.frontiersin.org/journals/physiology/articles/10.3389/fphys.2025.1611468/full)) |

## Rep range and intensity

| | Reps per set | Why |
|---|---|---|
| Minimum | 12 | below 12: weight too heavy, go back one step |
| Optimal range | 12–20 | Larsen 2025 grew side delts with 12–16 reps to failure, 2×/week ([Frontiers](https://www.frontiersin.org/journals/physiology/articles/10.3389/fphys.2025.1611468/full)); light loads grow muscle when sets are hard ([Schoenfeld 2017](https://vuir.vu.edu.au/42281/)) |
| Maximum | 20 | all 3 sets at 20 → add the smallest weight step |
| Target RIR | 0–1 | small, low-risk isolation; with light loads closeness to failure matters most ([SBS on Lasevicius 2019](https://www.strongerbyscience.com/?p=57109), [Robinson 2024](https://lida.sport-iat.de/ta/Record/4089104?lng=en)) |

Strength vs. hypertrophy: purely a hypertrophy exercise (shoulder health and appearance). It adds little fatigue for the bench press
or muscle-up, so it can be trained hard. The range is wider than usual (12–20) because each weight step is a big relative jump.

## Progression
Double progression with straight sets, **reps first**:
1. Keep the weight until all 3 sets (each side) reach 20 at RIR 0–1 → next session +1.25 kg, aim for 12+.
2. If any set drops below 12 after the increase → return to the previous weight.
3. Rep progression is as effective as load progression for hypertrophy ([Plotkin 2022](https://peerj.com/articles/14142)),
   so many sessions at the same weight are expected here.

Start point (2026-10-13: 1.25×15, 3.75×10, 3.75×10; earlier 3.75×15 twice): **3 × 3.75 kg**, aim 12–15 reps.

```yaml
progression:
  method: double_progression
  rep_range: [12, 20]
  sets: 3                      # per side
  target_rir: 1
  increment_kg: 1.25           # smallest step seen in history (1.25, 2.5, 3.75, 5)
  stall_sessions: 3
  on_stall: deload_10_percent  # round down to the nearest stack step (= one step back)
  plan_position: "A#4"
```

## Mateusz's history
Source: `data/raw/2026-10-25_hevy.csv`, 9 sessions, 27 sets (2026-04-01 to 2026-10-13), all `normal`, pyramid loading.
- Typical: 1.25–2.5×15 (warm-up-like first set), 3.75×10–15, 5×6–10.
- Best: 3.75×15 (2026-07-22, 2026-08-19), 5×10 (2026-08-19). 2026-10-13 (3.75×10 ×2) is lower after a ~7-week gap
  (no session between 08-19 and 10-13): detraining, not an anomaly.
- The first set is usually much lighter: it behaves like a warm-up, but Hevy logs it as `normal`. The app should not count it
  as a working set if it is ≥ 1 step below the others.
- No scale anomalies found.

## Equipment and anomaly notes
- Cable stack, Hevy shows 1.25 kg steps. On ~3.75 kg each step is +33–50%; if the gym has add-on magnet weights or a
  pulley with a different ratio, use them ([micro-progressions](https://triagemethod.com/how-to-use-micro-progressions-in-the-gym/)).
- A different cable station (different pulley ratio) can halve or double the felt weight: treat a sudden ±50% change as a
  different machine, not progress (R-11).

## Jeff Nippard's take
- Ranks the **cable lateral raise S tier**, his #1 for side delts: consistent tension, cable at about hand height
  ([Fitness Volt summary](https://fitnessvolt.com/jeff-nippard-ranks-best-worst-shoulder-exercises/), [video](https://www.youtube.com/watch?v=SgyUoY0IZ7A)).
- Min-Max program: cable/machine lateral raise 8–10 reps at RPE 9 then 10 ([Boostcamp](https://www.boostcamp.app/users/p1xXzM-jeff-nippards-min-max)).
- Research check: Larsen 2025 found cable and dumbbell raises equally effective, so the cable is a good choice, not a must.
  We go higher than his 8–10 (12–20) because Mateusz's stack forces 33–50% jumps; Larsen used 12–16 successfully.

## Sources
- Larsen S et al. 2025, Frontiers in Physiology 16:1611468: dumbbell vs. cable lateral raise. https://www.frontiersin.org/journals/physiology/articles/10.3389/fphys.2025.1611468/full
- Schoenfeld BJ et al. 2017, JSCR: low vs. high load. https://vuir.vu.edu.au/42281/ ; summary incl. Lasevicius: https://www.strongerbyscience.com/?p=57109
- Robinson ZP et al. 2024, Sports Medicine: proximity to failure. https://lida.sport-iat.de/ta/Record/4089104?lng=en
- Plotkin D et al. 2022, PeerJ: load vs. rep progression. https://peerj.com/articles/14142
- Micro-progressions (coach article): https://triagemethod.com/how-to-use-micro-progressions-in-the-gym/
- Jeff Nippard: shoulder ranking https://www.youtube.com/watch?v=SgyUoY0IZ7A ; Min-Max https://www.boostcamp.app/users/p1xXzM-jeff-nippards-min-max
