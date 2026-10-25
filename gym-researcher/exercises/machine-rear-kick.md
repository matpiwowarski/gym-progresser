# Rear Kick (Machine)

- slug: `machine-rear-kick`
- CSV aliases: `Rear Kick (Machine)` (glute kickback machine)
- last updated: 2026-10-25

## Technique
- Brace the torso on the machine pad/handles, hips square, working foot on the plate/pad.
- Extend the hip by squeezing the glute; kick **back and slightly up/out** (diagonal), without arching the lower back. Pause ~1 s at the top, lower under control to a full hip-flexed stretch.
- Do both legs with the same load and reps.

## Common mistakes
- Lumbar hyperextension at the top (the back does the work, not the glute).
- Swinging the leg using momentum; no control at the bottom.
- Rotating the pelvis open to get more range.
- Going to failure after football: the legs/glutes are already loaded once a week (R-18).

## Alternatives
| Alternative | When to choose it |
|---|---|
| Cable glute kickback | Machine missing; same pattern with an ankle strap |
| Hip thrust / glute bridge | More load and higher glute activation (hip thrust variants are among the highest in EMG [S9]), but more systemic fatigue |
| Step-up | Highest glute EMG in the review [S9]; less suitable as a light finisher |

## Rep range and intensity

| | Reps per set | Why |
|---|---|---|
| Minimum | 10 | Below 10: too heavy for a stable finisher, reduce it |
| Optimal range | 10–15 | Plan target 12 sits in the middle; light/moderate loads give similar hypertrophy [S1] |
| Maximum | 15 | All 3 sets at 15: add weight |
| Target RIR | 2 | Football adds leg/glute load (R-18); failure adds little growth [S2] |

- **Hypertrophy / joint-friendly glute work.** No strength goal; this is the last exercise of workout B (B#8).

## Progression
Double progression:
1. Keep the load until all 3 sets reach **15** at ~2 RIR.
2. Add **2.5 kg** (the smallest step seen in the log: 42.5 kg) and go back to ~10–12 reps.
3. **Stall:** 3 sessions without added reps: drop 10%.
4. **Football:** if there was a match/training within ~48 h and the hamstrings/glutes are sore, keep the load and do 2 sets or stop at RIR 3. Do not count this as a stall.

```yaml
progression:
  method: double_progression
  rep_range: [10, 15]
  sets: 3
  target_rir: 2
  increment_kg: 2.5
  stall_sessions: 3
  on_stall: deload_10_percent
  plan_position: "B#8"
```

## Mateusz's history
Source: `data/raw/2026-10-25_hevy.csv`, only **3 sessions** (2026-07-12, 2026-07-19, 2026-09-13), always 12 reps.
- Pyramids: 5 → 20 → 40 kg; 20 → 40 → 42.5 kg; 30 → 40 → 50 kg (all × 12). Best: **50 kg × 12** (2026-09-13).
- Every set stopped at exactly 12 (the Hevy target), so the real RIR is unknown; the top load is probably below his 15-rep capacity.
- Not logged on 2026-10-18 or 2026-10-25 (skipped or not done): there is not enough data for a trend.
- Suggested next session: **3 × 42.5 kg** as straight sets, aiming for 12–15; after 3 × 15, go up 2.5 kg.

## Equipment and anomaly notes
- Kickback machines differ widely (pad vs. foot plate, lever vs. stack); values from different machines are not comparable.
- The first set of 5 kg (2026-07-12) is a warm-up/learning set: exclude it from stats.

## Jeff Nippard's take
- Nippard ranks the **kickback A-tier ("strongly recommend")**: stable, especially good for the **upper glutes** when kicking **up and out diagonally**, and bracing against the machine/bench helps [N1].
- **Cross-check:** his upper-glute point is a reasonable but mostly anatomical/EMG-based argument. The systematic review of glute EMG ranks step-ups, hip thrusts, deadlifts and lunges highest and does not cover kickbacks [S9]; there is no long-term kickback hypertrophy study in the sources found. Keep it as a low-fatigue finisher, not the main glute driver.

## Sources
- [S1] Schoenfeld BJ et al. (2021). Re-examination of the repetition continuum. *Sports* 9(2):32. https://doaj.org/article/6d51b905504d46f0873bb43d5d84bf21
- [S2] Refalo MC et al. (2023). Proximity-to-failure and hypertrophy: systematic review and meta-analysis. *Sports Med* 53(3):649–665. https://openrepository.aut.ac.nz/items/78679612-6ff4-4d00-95d1-7920d072a760/full
- [S9] Krause Neto W et al. (2020). Gluteus maximus activation during common strength and hypertrophy exercises: a systematic review. *J Sports Sci Med* 19(1):195–203. https://www.jssm.org/jssm-19-195.xml-abst
- [N1] Jeff Nippard, glute exercises ranked (summary): https://fitnessvolt.com/jeff-nippard-rates-glute-exercises/ (video: https://www.youtube.com/watch?v=3ryh7PNhz3E)
- Project methodology: [`../methodology.md`](../methodology.md)
