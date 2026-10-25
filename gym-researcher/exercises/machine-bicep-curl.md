# Bicep Curl (Machine)

- slug: `machine-bicep-curl`
- CSV aliases: `Bicep Curl (Machine)` (Hevy). Different exercises: `Preacher Curl (Machine)`, `Preacher Curl (Dumbbell)`.
- last updated: 2026-10-25
- general rules: [methodology.md](../methodology.md)

## Technique
- Elbows aligned with the machine's pivot, upper arms flat on the pad, seat at the same setting every session.
- Full range: from almost straight arms (control the stretch, ~2 s down) to full flexion without lifting the elbows off the pad.
- No swinging or leaning back.

## Common mistakes
- Cutting the bottom (stretched) part of the range to lift more.
- Elbows misaligned with the pivot (elbow discomfort, shifting tension).
- Grinding to failure every set while also climbing twice a week (see recovery note).

## Alternatives
| Alternative | When to choose it |
|---|---|
| Machine preacher curl | Nippard S tier; stable, emphasises the stretch |
| Dumbbell preacher curl | No machine; already in Mateusz's history |
| Hammer / neutral-grip curl | Elbow irritation from climbing (more brachioradialis, keeps training going) |

## Rep range and intensity

| | Reps per set | Why |
|---|---|---|
| Minimum | 8 | below 8: drop one step |
| Optimal range | 8–12 | hypertrophy; similar growth across loads when sets are hard ([Schoenfeld 2017](https://vuir.vu.edu.au/42281/), [SBS](https://www.strongerbyscience.com/?p=57109)); moderate loads keep joint stress low |
| Maximum | 12 | all 3 sets at 12 → +2.5 kg |
| Target RIR | 2 (last set 1) | not to failure: elbow flexors already get heavy weekly load (see below); failure adds only a trivial benefit ([Refalo 2023](https://openrepository.aut.ac.nz/items/78679612-6ff4-4d00-95d1-7920d072a760/full)) |

Strength vs. hypertrophy: biceps size/strength helps pull-ups and the muscle-up pull, but this is an accessory; avoid fatigue that
hurts pull-up quality.

**Recovery (R-18).** Elbow flexors are loaded by weighted pull-ups (A#2), pull-ups (B#1), lat pulldown, iso-lateral row,
behind-the-back curl (B#6) plus **bouldering 1×/week and rope climbing 1×/week**. Indirect sets count roughly half for
hypertrophy ([Remmert/Pelland 2025 preprint](https://sportrxiv.org/index.php/server/preprint/view/537)), so weekly biceps
volume is already high. Climbing's repetitive bent-elbow pulling is a known cause of brachialis/elbow overuse when recovery is short
([The Climbing Doctor](https://theclimbingdoctor.com/brachialis-tendinopathy-in-climbers/); clinical article, not peer-reviewed).
Hence: keep 3 sets, RIR 2, no failure or intensity techniques; if the elbow hurts (front of the elbow), hold the weight and switch to a
neutral grip or drop the exercise for a week. Avoid curling the day before rope climbing if the schedule allows.

## Progression
Double progression with straight sets:
1. Add reps until all 3 sets reach 12 at RIR ≤ 2 → +2.5 kg, aim 8+.
2. First set below 8 after the increase → back to the previous weight.
3. Elbow pain or a bad day after climbing: repeat the last weight, not counted as a stall.

Start point (last 2026-08-26: 35×12, 40×6, 37.5×6; 2-month gap since): **3 × 35 kg**, aim 10–12. Then 37.5 kg once 3×12 is done.

```yaml
progression:
  method: double_progression
  rep_range: [8, 12]
  sets: 3
  target_rir: 2
  increment_kg: 2.5            # steps seen: 20, 22.5, 25, 27.5, 30, 35, 37.5, 40
  stall_sessions: 3
  on_stall: deload_10_percent
  plan_position: "A#6"
```

## Mateusz's history
Source: `data/raw/2026-10-25_hevy.csv`, 8 sessions, 24 sets (2026-05-27 to 2026-08-26), all `normal`, pyramid loading.
- Middle set rose from 30×10 to 35×12 (May → July): real progress. Top set 40 kg stays at 3–8 reps; 37.5×6–7 is the ceiling.
- Best: 35×12 (several), 40×8 (2026-07-29).
- No sessions after 2026-08-26 (exercise missing on 2026-09-10, 10-13, 10-20): expect some detraining, restart at 35 kg.
- No scale anomalies.

## Equipment and anomaly notes
- Selectorized stack, 2.5 kg steps (~7% of 35 kg). Machine curls differ a lot between brands (cam profile); a different gym's
  "35 kg" is not comparable (R-11).

## Jeff Nippard's take
- Ranks the **machine preacher curl S tier** ("locked in"); he sometimes does it in the bottom half only to emphasise the stretch
  ([Fitness Volt summary](https://fitnessvolt.com/jeff-nippard-ranks-best-and-worst-bicep-exercises/), [video](https://www.youtube.com/watch?v=GNO4OtYoCYk)).
- Min-Max: preacher/Bayesian curls 6–8 reps at RPE 9 then 10 ([Boostcamp](https://www.boostcamp.app/users/p1xXzM-jeff-nippards-min-max)).
- Research check: effort and range advice match Robinson 2024 / Refalo 2023. We deviate on purpose: RIR 2 instead of failure, because of
  Mateusz's climbing load (his programs assume no extra sport).

## Sources
- Schoenfeld BJ et al. 2017, JSCR: low vs. high load. https://vuir.vu.edu.au/42281/ ; summary https://www.strongerbyscience.com/?p=57109
- Refalo MC et al. 2023, Sports Medicine: proximity to failure. https://openrepository.aut.ac.nz/items/78679612-6ff4-4d00-95d1-7920d072a760/full
- Robinson ZP et al. 2024, Sports Medicine: proximity to failure. https://lida.sport-iat.de/ta/Record/4089104?lng=en
- Remmert JF, Pelland JC et al. 2025, SportRxiv preprint: volume, fractional counting. https://sportrxiv.org/index.php/server/preprint/view/537
- The Climbing Doctor: brachialis tendinopathy in climbers. https://theclimbingdoctor.com/brachialis-tendinopathy-in-climbers/
- Jeff Nippard: biceps ranking https://www.youtube.com/watch?v=GNO4OtYoCYk ; Min-Max https://www.boostcamp.app/users/p1xXzM-jeff-nippards-min-max
