# Chest Dip (Weighted)

- slug: `weighted-chest-dip`
- CSV aliases: `Chest Dip (Weighted)` (`weight_kg` = added load; empty = bodyweight). `Chest Dip` = bodyweight version of the same movement (count as added load 0). Do **not** merge `Triceps Dip` / `Triceps Dip (Weighted)` (April–June 2026: upright torso, different emphasis) or any assisted dip.
- last updated: 2026-10-25
- related: bench press is priority #1 (R-13); muscle-up goal [`../goals/muscle-up.md`](../goals/muscle-up.md)

## Technique
- Parallel bars, grip about shoulder width; dip belt with the plate hanging between the legs.
- Start locked out at the top, shoulders depressed (not shrugged).
- **Slight forward lean** and controlled descent to bias the chest: a quote **attributed** to Nippard by BoxRox with no link to where he said it [N2]; treat it as coaching opinion. No study found that measures chest activation vs. torso lean. Elbows travel back and slightly out (**[convention]**, common cue, no source).
- Depth: go down until the upper arm is about parallel to the floor / a strong stretch in the chest, without forcing extra shoulder extension. On a bar dip the shoulder already reaches ~88% (±10%) of the lifter's own maximal extension range on average [S6]. That deeper reps add shoulder stress without extra chest work is **[convention]**: a reasonable inference from [S6], which did not test depth.
- Drive up to full elbow lockout (the lockout is the muscle-up's final phase, see goal doc).

## Common mistakes
- Bouncing out of the bottom or diving deeper than shoulder mobility allows (the shoulder is near end range [S6]).
- Shrugging / rolling the shoulders forward at the bottom.
- Pyramiding load every set (10/15/20/20 kg): makes progress hard to track. Use straight sets.
- Partial lockout at the top.

## Alternatives
| Alternative | When to choose it |
|---|---|
| Bodyweight dips, high reps | No belt; or a deload week |
| Ring dips | Advanced: more pec, lats and biceps peak activation than bar dips (triceps and front delt similar), less shoulder extension (~69% vs ~88% of max) [S6]; closer to ring muscle-up |
| Straight-bar dips | Muscle-up specific (same bar as the transition); see goal doc |
| Decline / flat dumbbell press | Shoulder pain on dips; similar chest + triceps role |
| Bench dips | **Avoid**: lowest muscle activation and the largest shoulder extension (~101% of maximal range) [S6] |

## Rep range and intensity

| | Reps per set | Why |
|---|---|---|
| Minimum | 6 | **[convention]** Fewer than 6 on the first working set: load too heavy, remove one increment |
| Optimal range | 6–10 | Hevy target 5–10. Heavier loads (>60% 1RM) gave larger 1RM gains, hypertrophy was similar [S1]; adaptations occur "across a wide spectrum of loading zones" [S2]. The exact 6–10 window is **[convention]** (methodology default for weighted dips). |
| Maximum | 10 | **[convention]** All 3 sets at 10 reps at target RIR: add weight |
| Target RIR | 2 (last set 1) | Failure vs. non-failure: only a trivial hypertrophy advantage (ES 0.19) [S3b]; but a meta-regression finds hypertrophy improves as sets end closer to failure while strength is similar across RIR [S3]. RIR 2 is a **[convention]** trade-off (bench priority, shoulder stress). |

- **Hypertrophy:** a wide range of loads works when sets are close to failure [S2][S3]; "6–12+ reps, 0–2 RIR" is our summary, **[convention]**.
- **Strength / bench carry-over:** the bar dip strongly activates the pectoralis major, anterior deltoid and triceps [S6], the same prime movers as the bench press, so it is a reasonable bench accessory. No study was found that measures direct transfer from dips to the bench-press 1RM; treat the carry-over as plausible, not proven.
- **Recommendation for Mateusz:** 6–10 reps at 2 RIR, straight sets.

## Progression
Double progression on **straight sets** (same added load on all 3 sets). **[convention]** Warm-up: one bodyweight set, not counted as a working set. No source here sets a dip warm-up; it mirrors his logs (most sessions start with a bodyweight set) and methodology section 9.
1. Keep the load and add reps until **all 3 sets reach 10** at ~2 RIR.
2. Add **2.5 kg** and go back to ~6–7 reps. If only 5 kg plates are available (the log shows only 5 kg steps), add 5 kg.
3. Rep and load progression give similar outcomes [S4], so added reps count as progress.
4. **Stall:** 3 sessions with no extra rep/load: drop one increment and rebuild (**[convention]**: methodology default; one increment instead of −10% because −10% of a +15 kg added load is not loadable).
5. **Bench priority:** since PD-006 the Sunday bench volume day (B#1) comes **before** the dips, and Wednesday's heavy bench is 3 days later. If shoulders or the next bench session suffer, keep the dip load and hold RIR 3 rather than progressing (bench comes first, R-13; **[convention]**). PD-006 also expects dips to lose 1–2 reps in the first sessions after the reorder: not a stall.
6. **Bad day:** keep the load, accept fewer reps.

```yaml
progression:
  method: double_progression
  rep_range: [6, 10]
  sets: 3                     # was 4, changed by PD-007
  target_rir: 2
  increment_kg: 2.5            # 5.0 if only 5 kg plates are available
  stall_sessions: 3
  on_stall: drop_one_increment
  load_type: added_weight      # weight_kg = external load; empty = 0
  plan_position: "B#2b"
```

## Mateusz's history
Source: `data/raw/2026-10-25_hevy.csv`: 9 sessions of `Chest Dip (Weighted)` (2026-05-27 to 2026-10-25) and 3 sessions of bodyweight `Chest Dip` (2026-07-08, 08-12, 08-15).
- Always a ramp: e.g. 2026-07-19: bw×10, 10×8, 20×6, 15×8; latest 2026-10-25: **10×10, 15×6, 20×5, 20×5**.
- Best sets: **+25 kg × 3** (2026-09-13), **+20 kg × 6** (07-19, 09-13), +15 kg × 8 (07-19), +10 kg × 10 (10-25). Bodyweight: **12 reps** (2026-08-15).
- Trend: top sets stuck around +20 kg × 4–6 since July; 2026-10-25 had two sets at +20 kg (more volume at top load than before).
- Suggested next session: **3 × +15 kg**, aim 6–10 (he has done 15×6–8); move to 17.5/20 kg once 3×10 is done.

## Equipment and anomaly notes
- Added load is exact, so gym/machine anomalies (R-11) mostly do not apply; bodyweight changes and bar width do. Narrow vs. wide dip stations change difficulty noticeably; note a different station in Hevy.
- 2026-08-12 and 08-15 were bodyweight `Chest Dip` sessions (08-15 is also flagged as a likely different gym in the Iso-Lateral Row card): treat as added load 0, not a regression.
- Bodyweight is not in the CSV, so relative strength (added load / bodyweight) cannot be computed yet.

## Jeff Nippard's take
- In his chest-exercise ranking (video 2024-03-11) dips are **A tier** ("great"; A-tier movements should make up "the bulk of a hypertrophy-focused chest workout"), judged on stretch/tension, feel (no pain, smooth resistance) and simple progression [N1]. The summary gives no dip-specific reasoning.
- A slight forward lean and controlled descent to bias the chest, and scaling from assisted to weighted dips, are attributed to him in a secondary article without a source [N2]: **weak, unverified**.
- In his Fundamentals program (beginner) the Day 4 dip is **Dip (Assisted) 3 × 10 @7** [N3]; for lifters with >1 year of training his rule is most sets at 1–2 RIR [N4].
- **Cross-check:** consistent with EMG data showing higher pec/triceps/front-delt activation on bar dips than bench dips [S6] and with the near-failure evidence [S3][S3b]. This card uses a slightly heavier range (6–10) than his 10-rep prescription because dips also serve bench strength (R-13) and the muscle-up lockout.

## Sources
Research:
- [S1] Schoenfeld BJ, Grgic J, Ogborn D, Krieger JW (2017). Strength and hypertrophy adaptations between low- vs. high-load resistance training. *JSCR* 31(12):3508–3523. https://doi.org/10.1519/JSC.0000000000002200
- [S2] Schoenfeld BJ et al. (2021). Loading recommendations ... repetition continuum. *Sports* 9(2):32. https://doaj.org/article/6d51b905504d46f0873bb43d5d84bf21
- [S3] Robinson ZP et al. (2024). Proximity to failure, strength and hypertrophy: meta-regressions. *Sports Med* 54(9):2209–2231. https://doi.org/10.1007/s40279-024-02069-2
- [S3b] Refalo MC et al. (2023). Proximity-to-failure and hypertrophy: systematic review with meta-analysis. *Sports Med* 53(3):649–665. https://openrepository.aut.ac.nz/items/78679612-6ff4-4d00-95d1-7920d072a760/full
- [S4] Plotkin D et al. (2022). Progressive overload without progressing load? *PeerJ* 10:e14142. https://peerj.com/articles/14142
- [S6] McKenzie A, Crowley-McHattan Z, Meir R, Whitting J, Volschenk W (2022). Bench, bar, and ring dips: do kinematics and muscle activity differ? *IJERPH* 19(20):13211. https://www.mdpi.com/1660-4601/19/20/13211
Jeff Nippard:
- [N1] Chest exercise ranking (summaries): https://barbend.com/jeff-nippard-ranks-chest-exercises-for-hypertrophy, https://fitnessvolt.com/jeff-nippard-best-and-worst-chest-exercises (video: https://www.youtube.com/watch?v=fGm-ef-4PVk)
- [N2] BoxRox, dips for chest and shoulders (Nippard quotes, embedded video): https://www.boxrox.com/?p=201304
- [N3] Fundamentals Hypertrophy Program (Boostcamp listing): https://www.boostcamp.app/users/vmY3Wd-jeff-nippard-lu-fundamentals-hypertrophy-program
- [N4] How hard to train (Fitness Volt summary of his newsletter / Instagram post https://www.instagram.com/p/C5L5TPtu3CA/): https://fitnessvolt.com/jeff-nippard-how-hard-should-you-train/
- Project methodology: [`../methodology.md`](../methodology.md)

## Source audit (2026-10-25)
Every claim was checked against the linked page (WebFetch). Sets stay at 3 (PD-007).

| Claim | Verdict | Change |
|---|---|---|
| Bar dip shoulder extension ~88% of max; bench dip ~101%; bench dip lowest activation [S6] | supported | – |
| Ring dips: more pec/lat/biceps than bar dips, less shoulder extension [S6] | corrected | Added that triceps and front delt were not different; ~69% vs ~88% |
| "Going deeper adds shoulder stress, not chest work" | convention | [S6] did not test depth; tagged as inference |
| Forward lean biases the chest (Nippard via BoxRox [N2]) | corrected | Quote has no source in the article: labelled weak/unverified; no study found |
| Elbows back and slightly out; straight sets instead of pyramids | convention | Tagged |
| Heavy loads favour 1RM, hypertrophy similar [S1]; wide loading zones [S2] | supported | Wording matched to abstracts |
| 6–10 range, min 6, max 10 | convention | Tagged (methodology default) |
| "Near-failure gives little or no extra hypertrophy" [S3b] | corrected | Refalo: trivial advantage (ES 0.19); Robinson: hypertrophy improves closer to failure. RIR 2 tagged as a trade-off |
| "Strength gains driven mostly by load [S3]" | corrected | [S3] says strength similar across RIR; wording fixed |
| One bodyweight warm-up set | convention | No source; now tagged and linked to his logs and methodology section 9 |
| +2.5 kg / 5 kg steps; log shows 5 kg steps | supported (from his data) | – |
| Stall: drop one increment | convention | Tagged with reason |
| "Dips come three days after the bench press on A" | corrected | Outdated since PD-006 (Sunday bench comes first); rewritten |
| Plotkin: rep and load progression similar [S4] | supported | – |
| Nippard: dips A tier, March 2024 [N1] | supported | Removed "behind the S-tier presses" detail and criteria wording matched |
| Nippard Fundamentals 3 × 10 @7 [N3] | supported | Clarified it is the **assisted** dip in a beginner program |
| Nippard 1–2 RIR [N4] | supported | Applies to >1 year of training; primary Instagram link added |
| History numbers (sessions, best sets, 12 bw reps) | supported (from his data) | – |
| No study on dip → bench 1RM transfer | supported | Kept as stated |
