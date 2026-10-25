# Chest Fly (Machine)

- slug: `machine-chest-fly`
- CSV aliases: `Chest Fly (Machine)` (Hevy). Related but different: `Iso-Lateral Horizontal Bench Press`, `Chest Press (Machine)`.
- last updated: 2026-10-25
- general rules: [methodology.md](../methodology.md)

## Technique
- Seat height so the handles are at mid-chest; shoulders down and back, chest up, slight fixed elbow bend.
- Move only at the shoulder (horizontal adduction). Control the eccentric (~2 s) into a deep but pain-free stretch,
  then bring the handles together without letting the shoulders roll forward.
- Same seat and handle settings every session (write them in the Hevy exercise note), otherwise loads are not comparable.

## Common mistakes
- Turning it into a press (bending/straightening the elbows): more triceps, less pec.
- Cutting the stretch short to move more weight; shoulders protracting at the end.
- Ramping to a heavy top set every session (Mateusz's current pattern, see history): makes progress hard to read.

## Alternatives
| Alternative | When to choose it |
|---|---|
| Seated cable fly | Machine busy or different gym; Nippard ranks it S tier (constant tension, easy small increments) |
| Pec deck (pad version) | Same pattern; fine 1:1 swap |
| Dumbbell fly | No machines; little tension in the top third of the range ([Solstad 2020 via Henselmans](https://mennohenselmans.com/bench-press-vs-flys/)) |

## Rep range and intensity

| | Reps per set | Why |
|---|---|---|
| Minimum | 8 | below 8 on the first set: weight too heavy, drop one step |
| Optimal range | 8–12 | hypertrophy accessory for the bench press; loads ≥ ~30% 1RM grow muscle similarly when sets are hard ([Schoenfeld 2017](https://vuir.vu.edu.au/42281/), [SBS summary](https://www.strongerbyscience.com/?p=57109)) |
| Maximum | 12 | all 3 sets at 12 → add weight |
| Target RIR | 1–2 (last set 0–1) | growth improves closer to failure, strength does not depend on it ([Robinson 2024](https://lida.sport-iat.de/ta/Record/4089104?lng=en)); failure itself adds only a trivial benefit ([Refalo 2023](https://openrepository.aut.ac.nz/items/78679612-6ff4-4d00-95d1-7920d072a760/full)) |

Strength vs. hypertrophy: the fly is not a strength test; its job is pec hypertrophy that supports the bench press.
Low-risk machine, so near-failure work is safe, but it comes after 4 sets of bench and 4 of weighted pull-ups, so keep it at 3 sets
without extra intensity techniques. Hypertrophy benefits flatten with per-session volume
([Remmert/Pelland 2025 preprint](https://sportrxiv.org/index.php/server/preprint/view/537)).

## Progression
Double progression with **straight sets** (same weight for all 3 sets):
1. Add reps until all 3 sets reach 12 at RIR ≤ 1 → next session +2.5 kg, aim for 8+.
2. If the first set falls below 8 after an increase → go back to the previous weight and keep adding reps.
3. Bad day (reps clearly below last time): keep the weight, do not count it as a stall unless repeated.
Rep and load progression give similar hypertrophy ([Plotkin 2022](https://peerj.com/articles/14142)), so adding reps is real progress.

Start point (from 2026-10-13: 60×10, 65×10, 70×5): **3 × 65 kg**, aim 10+ reps.

```yaml
progression:
  method: double_progression
  rep_range: [8, 12]
  sets: 3
  target_rir: 1
  increment_kg: 2.5            # smallest step seen in history (65, 67.5, 70, 72.5)
  stall_sessions: 3
  on_stall: deload_10_percent
  plan_position: "A#3"
```

## Mateusz's history
Source: `data/raw/2026-10-25_hevy.csv`, 16 sessions, 47 sets, all `normal` sets, ascending (pyramid) loads within a session.
- Home-gym sessions (12, 2026-04-29 to 2026-10-13): typical 60×10–12, 65×7–10, 70×4–8. Since July the top set at 70 kg has
  not moved past 8 reps → effectively a **3-month stall** caused by ramping without a rule.
- 2026-04-29 (65/80/87.5 ×6) and 2026-06-24 (80×8, 72.5×6) are heavier than anything later; likely a different seat/handle
  setting or shorter ROM. Treat as suspect, do not use as the baseline.
- **Anomalies (different scale):** 2026-04-08 (20–25 kg, note "Skala KTW fabryka formy (nie wiem ile kg)"),
  2026-04-26 (15–25 kg), 2026-05-17 (15–27.5 kg, "Rozruchowy trening"), 2026-09-10 (20–25 kg). All are ~30–40% of the usual
  load. Only 04-08 is confirmed by a note; the others match the same scale and should be tagged as the KTW gym (Q-03).

## Equipment and anomaly notes
- Selectorized machine, 2.5 kg steps at the home gym. Other gyms' machines use different cams/scales: a load < 50% of the
  rolling median is almost certainly a different machine, not regression (R-11). Keep such sessions out of progression.
- Different machine = different exercise for planning; if Mateusz trains at KTW again, plan from KTW history only.

## Jeff Nippard's take
- Ranks seated cable flyes **S tier** and pec deck flyes **A tier** for chest hypertrophy; flyes should be a regular part of chest
  work ([BarBend summary](https://barbend.com/news/jeff-nippard-ranks-chest-exercises-for-hypertrophy/), [video](https://www.youtube.com/watch?v=fGm-ef-4PVk)).
- His Min-Max program uses pec deck for 6–8 reps at RPE 9 then 10 (last set to failure)
  ([Boostcamp](https://www.boostcamp.app/users/p1xXzM-jeff-nippards-min-max)); for intermediates he recommends most sets at 1–2 RIR
  and the last set of low-risk exercises to failure ([Fitness Volt](https://fitnessvolt.com/jeff-nippard-how-hard-should-you-train/)).
- Agreement with research: yes on effort (Robinson 2024, Refalo 2023). His 6–8 is lower than our 8–12; both are inside the
  effective range (Schoenfeld 2017). We use 8–12 because 2.5 kg on ~65 kg is a ~4% jump, easier to earn with a wider range.

## Sources
- Schoenfeld BJ et al. 2017, JSCR 31(12): low vs. high load meta-analysis. https://vuir.vu.edu.au/42281/ ; summary https://www.strongerbyscience.com/?p=57109
- Robinson ZP et al. 2024, Sports Medicine: proximity to failure dose-response. https://lida.sport-iat.de/ta/Record/4089104?lng=en
- Refalo MC et al. 2023, Sports Medicine 53: proximity to failure and hypertrophy. https://openrepository.aut.ac.nz/items/78679612-6ff4-4d00-95d1-7920d072a760/full
- Plotkin D et al. 2022, PeerJ 10:e14142: load vs. rep progression. https://peerj.com/articles/14142
- Remmert JF, Pelland JC et al. 2025, SportRxiv preprint: per-session volume. https://sportrxiv.org/index.php/server/preprint/view/537
- Solstad TE et al. 2020, JSSM (via Henselmans): bench vs. fly EMG. https://mennohenselmans.com/bench-press-vs-flys/
- Jeff Nippard: chest ranking https://www.youtube.com/watch?v=fGm-ef-4PVk ; Min-Max https://www.boostcamp.app/users/p1xXzM-jeff-nippards-min-max ; effort https://fitnessvolt.com/jeff-nippard-how-hard-should-you-train/
