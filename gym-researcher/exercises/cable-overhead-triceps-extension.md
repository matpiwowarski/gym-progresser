# Overhead Triceps Extension (Cable)

- slug: `cable-overhead-triceps-extension`
- CSV aliases: `Overhead Triceps Extension (Cable)`
- last updated: 2026-10-25

## Technique
- Face away from the cable (rope or straight bar), staggered stance, torso slightly forward, elbows pointing up/forward, roughly shoulder-width apart.
- Lower the hands behind the head into a **deep stretch** of the long head, then extend fully without moving the upper arms.
- Controlled tempo (~2 s down). Maeo et al. used 2 s concentric / 2 s eccentric [S4].

## Common mistakes
- Elbows flaring wide or moving forward and back (turns it into a pullover/press).
- Short range at the bottom: the overhead stretch is what makes it better than pushdowns [S4].
- Arching the lower back to finish reps.
- Too heavy after dips + incline: the triceps are already pre-fatigued at B#7.

## Alternatives
| Alternative | When to choose it |
|---|---|
| Rope overhead extension | Wrist/elbow comfort; Nippard: A-tier, probably about as effective |
| Dumbbell / EZ-bar overhead extension | No cable station |
| Single Arm Triceps Pushdown (Cable) | Already in workout A; not a replacement for the overhead stretch |

## Rep range and intensity

| | Reps per set | Why |
|---|---|---|
| Minimum | 8 | Below 8: too heavy for an elbow-stressful isolation exercise, reduce it |
| Optimal range | 8–12 | Hevy's 6–12 narrowed: low reps add elbow stress without extra growth [S1]; Maeo used 10-rep sets [S4] |
| Maximum | 12 | All 3 sets at 12: add weight |
| Target RIR | 1–2 (last set 0–1) | Low-risk cable exercise, so the last set may approach failure [N2]; failure is not required [S2] |

- **Hypertrophy only** (triceps size and lockout support for the bench). Strength work for the triceps comes from the flat bench and dips.

## Progression
Double progression:
1. Keep the load until all 3 sets reach **12** reps (last set may be at RIR 0–1).
2. Add **2.5 kg** (the cable stack step; ~15% at 17.5 kg) and go back to ~8–9 reps. Maeo's protocol raised the load ~5% once all sets were completed [S4]; with a 2.5 kg stack step that isn't possible, so expect a bigger rep drop.
3. **Stall:** 3 sessions without added reps: drop 10% and rebuild.
4. **Bad day / elbow pain:** keep the load and stop at RIR 2; switch to the rope if the elbows hurt.

```yaml
progression:
  method: double_progression
  rep_range: [8, 12]
  sets: 3
  target_rir: 1
  increment_kg: 2.5
  stall_sessions: 3
  on_stall: deload_10_percent
  plan_position: "B#6"
```

## Mateusz's history
Source: `data/raw/2026-10-25_hevy.csv`, 5 sessions. The first three (2026-06-24 to 2026-07-15) were in the Wednesday workout; the last two (2026-09-13, 2026-10-25) were on Sunday.
- Best: **3 × 12 including 17.5 × 12** (2026-07-15, in the Wednesday workout).
- Since moving to Sunday: 17.5 × 7 and 17.5 × 6, i.e. **17.5 kg reps dropped by half**. Likely causes: a 2-month gap after July and pre-fatigue from weighted dips + incline press earlier in workout B. This is a context change, not a different machine. Do **not** treat the July best as the Sunday baseline.
- Suggested next session: **3 × 15 kg** as straight sets, aiming for 10–12; go to 17.5 kg after 3 × 12.

## Equipment and anomaly notes
- Cable stack: numbers differ between stations (pulley ratio), and the rope vs. bar attachment also changes the feel. If the station changes, rebase the load (~4% per rep outside the range, [S8]).
- The workout position matters: compare only sessions from the same slot (B#7) for stall logic.

## Jeff Nippard's take
- Nippard ranks the **cable overhead extension S-tier with a straight bar (A-tier with a rope)** and calls it the best all-around triceps exercise. The long head crosses the shoulder, so only overhead work stretches it fully; he cites ~40% more triceps growth than pushdowns [N1].
- **Cross-check (agrees):** Maeo et al. found +28.5% vs. +19.6% long-head volume, and +14.6% vs. +10.5% for the lateral/medial heads, overhead vs. pushdown (12 weeks, 2×/week, 5×10) [S4, S7]. His rule of the last set to failure on low-risk exercises [N2] is reflected in the last-set RIR 0–1.

## Sources
- [S1] Schoenfeld BJ et al. (2021). Re-examination of the repetition continuum. *Sports* 9(2):32. https://doaj.org/article/6d51b905504d46f0873bb43d5d84bf21
- [S2] Refalo MC et al. (2023). Proximity-to-failure and hypertrophy: systematic review and meta-analysis. *Sports Med* 53(3):649–665. https://openrepository.aut.ac.nz/items/78679612-6ff4-4d00-95d1-7920d072a760/full
- [S4] Maeo S et al. (2023). Triceps brachii hypertrophy is substantially greater after elbow extension training performed in the overhead versus neutral arm position. *Eur J Sport Sci*. https://pubmed.ncbi.nlm.nih.gov/35819335/
- [S7] Stronger By Science, analysis of [S4]. https://www.strongerbyscience.com/?p=57800
- [S8] Andy Morgan (RippedBody), Progression guide. https://rippedbody.com/progression/
- [N1] Jeff Nippard, "The Best & Worst Triceps Exercises" (summary): https://barbend.com/news/jeff-nippard-ranks-best-and-worst-triceps-exercises/ (video: https://youtu.be/OpRMRhr0Ycc)
- [N2] Jeff Nippard, how hard to train (summary): https://fitnessvolt.com/jeff-nippard-how-hard-should-you-train/
- Project methodology: [`../methodology.md`](../methodology.md)
