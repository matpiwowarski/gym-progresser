# Leg Press Horizontal (Machine)

- slug: `machine-horizontal-leg-press`
- CSV aliases: `Leg Press Horizontal (Machine)` (Hevy). Different exercise: 45° leg press.
- last updated: 2026-10-25
- general rules: [methodology.md](../methodology.md)

## Technique
- Back and hips flat on the pad, feet shoulder-width, mid-platform; same seat position every session (note it in Hevy).
- Lower under control (~2 s) as deep as possible without the lower back/hips rolling off the pad; push up fast without locking the
  knees hard.
- Depth does not need to be maximal: ~100° knee flexion grew the quads as well as full range in trained lifters
  ([Larsen 2025](https://rgu-repository.worktribe.com/output/2748835)). Pick one depth and keep it constant.

## Common mistakes
- Hips lifting off the seat at the bottom (lumbar flexion).
- Changing seat position/depth between sessions (makes loads incomparable).
- Grinding to failure two or three days before football.

## Alternatives
| Alternative | When to choose it |
|---|---|
| 45° leg press | Usually deeper range; Nippard A tier |
| Hack squat | More quad stretch; heavier systemic fatigue |
| Bulgarian split squat | No machine; unilateral |

## Rep range and intensity

| | Reps per set | Why |
|---|---|---|
| Minimum | 8 | below 8: drop one step |
| Optimal range | 8–12 | Larsen 2025 used 8–12 reps, 2×/week, and both depths grew the quads ([RGU repository](https://rgu-repository.worktribe.com/output/2748835), [StrengthLog summary](https://www.strengthlog.com/range-of-motion-in-the-leg-press/)) |
| Maximum | 12 | all 3 sets at 12 → +5 kg |
| Target RIR | 2–3 | legs also do football; strength gains do not depend on closeness to failure ([Robinson 2024](https://lida.sport-iat.de/ta/Record/4089104?lng=en)), and failure adds only a trivial hypertrophy benefit ([Refalo 2023](https://openrepository.aut.ac.nz/items/78679612-6ff4-4d00-95d1-7920d072a760/full)) |

Strength vs. hypertrophy: legs are not a priority goal; this is the only leg exercise in the plan, so the aim is to keep and slowly grow
leg strength with minimal fatigue for the priorities (bench, muscle-up) and **football 1×/week (R-18)**.
Concurrent endurance training does not impair hypertrophy or maximal strength, but does reduce explosive strength, more so in the same
session ([Schumann 2022](https://researchonline.jcu.edu.au/71546/)); football is intermittent rather than steady aerobic work,
so this is an approximation. Practical (judgement, no study): keep RIR 2–3, and avoid scheduling Workout A on the day before a football match.
Heavy legs or soreness from football → hold the weight, do not count it as a stall.

## Progression
Double progression with straight sets:
1. Add reps until all 3 sets reach 12 at RIR ≥ 2 → +5 kg (StrengthLog suggests 2.5–5 kg once 12 is exceeded), aim 8+.
2. First set below 8 → back to the previous weight.
3. +5 kg on ~85 kg is ~6%; 2.5 kg is also possible on this machine (seen in history) if 5 kg is too much.

Start point (last 2026-08-19: 75×10, 82.5×10, 92.5×6; 2-month gap since): **3 × 80 kg**, aim 10–12.

```yaml
progression:
  method: double_progression
  rep_range: [8, 12]
  sets: 3
  target_rir: 2
  increment_kg: 5              # 2.5 kg steps also exist (57.5, 72.5, 82.5, 87.5, 92.5)
  stall_sessions: 3
  on_stall: deload_10_percent
  plan_position: "A#7"
```

## Mateusz's history
Source: `data/raw/2026-10-25_hevy.csv`, 7 sessions, 19 sets (2026-05-17 to 2026-08-19), all `normal`, pyramid ×10.
- Steady linear progress June → August: top set 80 → 82.5 → 85 → 87.5 → 90 kg ×10, then 92.5×6 (2026-08-19).
- Every set was exactly 10 reps until the last: sets likely stopped well short of failure, so the 6-rep set is the first real limit.
- **Suspect anomaly:** 2026-05-17 (1 set, 50×10, "Rozruchowy trening") was the same day as the Chest Fly scale anomaly
  (15–27.5 kg), so it may be a different gym's machine. Exclude from baseline (Q-03).
- No sessions since 2026-08-19: restart a bit lower (80 kg).

## Equipment and anomaly notes
- Horizontal leg presses vary a lot between gyms (sled friction, angle, plate-loaded vs. stack); never compare loads across machines (R-11).
- Machine weight limits can cap progression for strong lifters (Nippard); not an issue at ~90 kg.

## Jeff Nippard's take
- Ranks the **horizontal leg press C tier** (usually limited range of motion) and the 45° leg press A tier
  ([Fitness Volt summary](https://fitnessvolt.com/jeff-nippard-ranks-best-worse-quad-exercises), [video](https://www.youtube.com/watch?v=kIXcoivzGf8)).
- Min-Max: leg press 6–8 reps at RPE 9 ([Boostcamp](https://www.boostcamp.app/users/p1xXzM-jeff-nippards-min-max)).
- Research check: Larsen 2025 suggests the limited range is less of a problem than he thinks (100° ≈ full ROM for quad growth). Keep the
  exercise (fixed by Mateusz); a 45° press is the first swap if the gym has one. RIR 2–3 instead of RPE 9 because of football.

## Sources
- Larsen S et al. 2025, J Sports Sci, doi:10.1080/02640414.2025.2481534: leg press ROM. https://rgu-repository.worktribe.com/output/2748835 ; summary https://www.strengthlog.com/range-of-motion-in-the-leg-press/
- Schumann M et al. 2022, Sports Medicine 52:601-612: concurrent training. https://researchonline.jcu.edu.au/71546/
- Robinson ZP et al. 2024, Sports Medicine: proximity to failure. https://lida.sport-iat.de/ta/Record/4089104?lng=en
- Refalo MC et al. 2023, Sports Medicine: proximity to failure. https://openrepository.aut.ac.nz/items/78679612-6ff4-4d00-95d1-7920d072a760/full
- Jeff Nippard: quad ranking https://www.youtube.com/watch?v=kIXcoivzGf8 ; Min-Max https://www.boostcamp.app/users/p1xXzM-jeff-nippards-min-max
