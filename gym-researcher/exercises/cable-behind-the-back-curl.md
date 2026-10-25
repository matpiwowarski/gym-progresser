# Behind the Back Curl (Cable)

- slug: `cable-behind-the-back-curl`
- CSV aliases: `Behind the Back Curl (Cable)` (exercise note: "Single arm"). Also known as the face-away Bayesian cable curl.
- last updated: 2026-10-25

## Technique
- Performed **single arm**: stand facing away from a low/mid cable, one step forward, staggered stance. The working arm is slightly behind the torso, so the biceps starts stretched.
- Keep the upper arm still (the elbow may drift forward slightly at the top). Curl to full flexion, squeeze, lower slowly (~2 s) back to a full stretch.
- Do both arms with the same load and reps; start with the weaker arm.

## Common mistakes
- Letting the shoulder roll forward and the elbow swing, which turns the curl into a front raise and loses the stretch.
- Cutting the bottom range: the stretched position is the point of this exercise [S5].
- Torso rotation or leaning forward to cheat reps.
- Load jumps that are too big: the cable step (2.5 kg) is ~25% of a 10 kg working load.

## Alternatives
| Alternative | When to choose it |
|---|---|
| Face-away Bayesian curl, both arms at once | Station busy or short on time |
| Incline dumbbell curl | No cable; similar stretched-position biceps work |
| Preacher curl (dumbbell/machine) | Elbows/forearms sore from climbing; a more stable option |

## Rep range and intensity

| | Reps per set | Why |
|---|---|---|
| Minimum | 8 | Below 8: the load is too heavy for this small, high-stretch exercise, reduce it |
| Optimal range | 8–15 | A wide range lets him progress with reps when the 2.5 kg step is too big; light and moderate loads grow muscle similarly [S1] |
| Maximum | 15 | All 3 sets at 15 at RIR 1–2: add weight |
| Target RIR | 2 (last set 1) | Biceps and forearms already get a lot of work from bouldering + rope climbing (R-18); failure gives little extra growth [S2] |

- **Hypertrophy only**: there is no strength goal for this exercise. Its role is to support the muscle-up/pull-ups by building the elbow flexors, without adding much fatigue.

## Progression
Double progression with a **wide rep range** (because of the coarse cable step):
1. Keep the load and add reps until all 3 sets reach **15** at ~1–2 RIR.
2. Then add the smallest step: **1.25 kg** if the gym has an add-on weight, otherwise **2.5 kg**, and go back to ~8–10 reps.
3. Rep progression alone gives similar growth to load progression [S3], so long rep-only progressions are fine here.
4. **Stall:** 3 sessions without added reps: drop 10% and rebuild. Do **not** count sessions within ~24–48 h of a hard climbing day as stalls.
5. **Climbing conflict:** if the forearms/elbows are sore (climber's elbow risk), do 2 sets or stop at RIR 3 instead of pushing.

```yaml
progression:
  method: double_progression
  rep_range: [8, 15]
  sets: 3
  target_rir: 2
  increment_kg: 2.5            # use 1.25 if the gym has an add-on plate
  stall_sessions: 3
  on_stall: deload_10_percent
  plan_position: "B#6"
```

## Mateusz's history
Source: `data/raw/2026-10-25_hevy.csv`, 4 sessions (2026-07-19, 2026-09-13, 2026-10-18, 2026-10-25), single arm.
- Load has been flat at **10 kg** since July, with a 7.5 kg set each session.
- Best: 10 × 10 (several times); 7.5 × 12 (2026-09-13).
- No progress: 10 × 10, 10 × 6/8 every time. The second 10 kg set always drops to 6–8, a typical sign that the load is too heavy for 3 straight sets.
- Suggested next session: **3 × 7.5 kg**, aiming for 12–15 reps; go to 10 kg only after 3 × 15.

## Equipment and anomaly notes
- Cable stack loads differ between gyms and stacks (pulley ratios), so a different cable station can show a different number for the same effort. Flag a session where the reps at the same load change by more than ~30%.
- At 7.5–10 kg, a 2.5 kg step is +25–33%. This is the main reason for the 8–15 range and rep-first progression.

## Jeff Nippard's take
- Nippard ranks the **face-away Bayesian cable curl S-tier and his favourite biceps exercise**: with the arm behind the torso the biceps gets a maximal stretch, and the cable keeps tension even through the range [N1].
- **Cross-check:** research supports the stretched position. Training the initial (stretched) range of the curl gave more distal biceps growth and more full-range strength than the final range [S5]. He gives no rep prescription for this exercise; his general rule is 1–2 RIR, last set to failure on low-risk exercises [N2]. This card uses 2 RIR (last set 1) because of the climbing load.

## Sources
- [S1] Schoenfeld BJ et al. (2021). Re-examination of the repetition continuum. *Sports* 9(2):32. https://doaj.org/article/6d51b905504d46f0873bb43d5d84bf21
- [S2] Refalo MC et al. (2023). Proximity-to-failure and hypertrophy: systematic review and meta-analysis. *Sports Med* 53(3):649–665. https://openrepository.aut.ac.nz/items/78679612-6ff4-4d00-95d1-7920d072a760/full
- [S3] Plotkin D et al. (2022). Progressive overload without progressing load? *PeerJ* 10:e14142. https://peerj.com/articles/14142
- [S5] Pedrosa GF et al. (2023). Training in the initial range of motion promotes greater muscle adaptations than at final in the arm curl. https://doaj.org/article/824ca148bd994cfeb0d59b21d834e8ee
- [N1] Jeff Nippard, "Best and worst biceps exercises" (summary): https://fitnessvolt.com/jeff-nippard-ranks-best-and-worst-bicep-exercises/ (video: https://www.youtube.com/watch?v=GNO4OtYoCYk)
- [N2] Jeff Nippard, how hard to train (summary): https://fitnessvolt.com/jeff-nippard-how-hard-should-you-train/
- Project methodology: [`../methodology.md`](../methodology.md)
