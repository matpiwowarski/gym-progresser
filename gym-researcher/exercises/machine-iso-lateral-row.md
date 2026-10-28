# Iso-Lateral Row (Machine)

- slug: `machine-iso-lateral-row`
- CSV aliases: `Iso-Lateral Row (Machine)`. Do **not** merge with `Iso-Lateral Low Row` or `Seated Row (Machine)`: these are different machines (different load scales) that appear in other sessions.
- last updated: 2026-10-28

## Technique
**[convention]** The setup and tempo cues below are standard coaching cues with no specific source, except: the "full stretch" emphasis follows Nippard's ranking criteria [N1], and the shoulder-blade squeeze is Nippard's cue for a chest-supported machine row ("actively squeezing our shoulder blades together", primary video [N3]).
- Chest firmly on the pad, feet planted; set the seat so the handles sit at lower-chest height.
- Start each rep from a full stretch (arms long, shoulder blades protracted), then drive the elbows back and squeeze the shoulder blades together. Pause ~1 s at the back, lower under control (~2 s).
- Pull with both arms together (stable) or alternate arms; keep the torso still on the pad.

## Common mistakes
- Peeling the chest off the pad and leaning back to finish the rep (turns it into a momentum row).
- Cutting the stretch short at the front: stretch and tension are Nippard's main criteria for row selection (see below).
- Shrugging the shoulders to the ears instead of pulling the elbows back.
- Grinding to failure: with two climbing sessions a week (bouldering + rope climbing) the back already gets a lot of pulling (R-18).

## Alternatives
| Alternative | When to choose it |
|---|---|
| Chest-supported row (T-bar / dumbbell on incline bench) | Machine taken or not available; S tier in Nippard's ranking [N1] |
| Seated cable row | Machine missing; S tier for Nippard [N1]; smaller increments on most stacks (**[convention]**) |
| Meadows row | Unilateral, free-weight option; S tier for Nippard [N1] |

## Rep range and intensity

| | Reps per set | Why |
|---|---|---|
| Minimum | 6 | **[convention]** Below 6 at the working load: the load is too heavy (or a different machine), reduce it |
| Optimal range | 8–12 | Nippard programs a chest-supported machine row at **3 × 10–12** (primary video [N3]), inside this range. Adaptations occur "across a wide spectrum of loading zones" [S1], so any moderate range works; 8–12 itself is **[convention]** (methodology default for machine compounds). The earlier claim that RippedBody [S8] calls 8–12 "the traditional range" was not in that source and is removed. |
| Maximum | 12 | **[convention]** All 3 sets at 12 at RIR 2: add weight next session |
| Target RIR | 2 (last set 1–2) | Failure vs. non-failure: trivial hypertrophy advantage (ES 0.19) [S2], though hypertrophy improves somewhat as sets end closer to failure (Robinson 2024, see methodology). RIR 2 is a **[convention]** because climbing adds back/grip fatigue (R-18). Overrides the methodology default (RIR 1) for that reason. |

- **Hypertrophy (Mateusz's goal for this exercise):** 8–12 reps, 1–2 RIR (**[convention]**).
- **Strength:** heavier loads (>60% 1RM) give larger 1RM gains, hypertrophy similar [S9]; "4–8 reps" is our translation, **[convention]**. The row is an accessory here: it should support pull-ups/muscle-up and balance bench pressing, not compete with them.

## Progression
Double progression on **straight sets** (same load for all 3 sets):
1. Hold the load and add reps until all 3 sets hit **12** at ~2 RIR.
2. Then add **2.5 kg** (smallest step seen in the log, e.g. 72.5 kg) and go back to ~8–9 reps.
3. Rep progression and load progression give similar hypertrophy [S3], so adding reps between weight jumps is real progress.
4. **Stall:** 3 sessions with no added rep or load: drop the load 10% and build back up (**[convention]**, methodology section 6). If there was a hard bouldering/rope session in the 24–48 h before, treat a weak session as fatigue, not a stall (do not count it). The 48 h window is extrapolated from a bouldering-competition study (climbing readiness still reduced at 48 h [S7]).
5. **Bad day:** keep the load, accept fewer reps, do not chase failure.

```yaml
progression:
  method: double_progression
  rep_range: [8, 12]
  sets: 3
  target_rir: 2
  increment_kg: 2.5
  stall_sessions: 3
  on_stall: deload_10_percent
  plan_position: "B#3"
```

## Mateusz's history
Source: `data/raw/2026-10-25_hevy.csv`, 12 sessions (2026-04-12 to 2026-10-25). All sets are logged as `normal`, but he usually **ramps** (light first set, heavy middle set, back-off set), e.g. 60×10, 70×10, 65×10.
- Trend: from 60×6 (Apr) to a plateau at **70 kg × 10** (best sets: 2026-07-12, 2026-07-19, 2026-09-13). Since July the top load has stayed at 70 kg.
- 2026-10-25: 70×8, 65×8, 60×8: reps capped at 8 because Hevy's target is "8", not a regression. Under this card he should keep going to 10–12.
- 2026-04-29 (Wednesday session): 80×4, the heaviest load ever, but a one-off low-rep top set.
- Suggested next session: **3 × 65 kg**, aiming for 10–12 reps, then 70 kg once 3×12 is done (straight sets, not a pyramid).

## Equipment and anomaly notes
- Plate-loaded machine: the weight is what was loaded, not the actual resistance, and lever ratios differ between brands. The same number on a different machine is not comparable.
- **Anomaly 2026-08-15:** 50×8, 45×8, 40×10, about 30–40% below the usual ~70 kg. That session also used `Lat Pulldown (Machine)` instead of `Lat Pulldown (Cable)`, bodyweight instead of weighted dips, and a different exercise order. So this was most likely **a different gym/machine** (R-11): exclude it from trend and stall logic. On 2026-08-23 he was back to 70×8.
- On a new machine, find the load from the reps achieved: "if unsure, adjust load ~4% up or down for every rep outside the range" (Andy Morgan, coaching rule of thumb, not research) [S8].
- Open question: is the logged weight total or per side? The log only shows that it is internally consistent.

## Jeff Nippard's take
- In his back ranking (video 2024-02-05) the **chest-supported row is S tier**; horizontal cable rows and the Meadows row are also S tier. His three criteria: stretch & tension, "feels good", simple progression [N1]. A machine row is not ranked separately; that a chest-supported iso-lateral machine row fits these criteria is our inference (**[convention]**).
- His general intensity rule (lifters with >1 year of training): most sets at 1–2 RIR, last set of low-risk exercises to failure [N2].
- **Cross-check:** research shows only a trivial hypertrophy advantage for failure over non-failure [S2]. Because of climbing (R-18), this card keeps **all sets at ~2 RIR** and does not use Nippard's last-set-to-failure rule for the row.

## Sources
- [S1] Schoenfeld BJ, Grgic J, Van Every DW, Plotkin DL (2021). Loading recommendations for muscle strength, hypertrophy, and local endurance: a re-examination of the repetition continuum. *Sports* 9(2):32. https://doaj.org/article/6d51b905504d46f0873bb43d5d84bf21 (full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC7927075)
- [S2] Refalo MC et al. (2023). Influence of resistance training proximity-to-failure on skeletal muscle hypertrophy: a systematic review with meta-analysis. *Sports Med* 53(3):649–665. https://openrepository.aut.ac.nz/items/78679612-6ff4-4d00-95d1-7920d072a760/full
- [S3] Plotkin D et al. (2022). Progressive overload without progressing load? *PeerJ* 10:e14142. https://peerj.com/articles/14142
- [S7] Saeterbakken AH et al. (2024). Editorial: Injuries, injury prevention and training in climbing. *Front Sports Act Living* 6:1390338. https://www.frontiersin.org/journals/sports-and-active-living/articles/10.3389/fspor.2024.1390338/full
- [S8] Andy Morgan (RippedBody), Progression guide (coach, not research): autoregulated double progression, "adjust load ~4% up or down for every rep outside the range". https://rippedbody.com/progression/
- [S9] Schoenfeld BJ, Grgic J, Ogborn D, Krieger JW (2017). Strength and hypertrophy adaptations between low- vs. high-load resistance training: a systematic review and meta-analysis. *JSCR* 31(12):3508–3523. https://doi.org/10.1519/JSC.0000000000002200
- [N1] Jeff Nippard, "The Best And Worst Back Exercises (Ranked By Science)" (BarBend summary): https://barbend.com/news/jeff-nippard-ranks-best-and-worst-back-exercises/ (video: https://www.youtube.com/watch?v=jLvqKgW-_G8; the previously linked video 664VPfta8bA is a Maui Athletics clip embedded in the article, not Nippard's ranking)
- [N3] Jeff Nippard, "The Ultimate PULL Workout For Muscle Growth [Back, Biceps, Rear Delts] (2023)" (2023-02-12), video https://www.youtube.com/watch?v=spKGN0XzErU, transcript https://rosetta.to/u/jeffnippard/the-ultimate-pull-workout-for-muscle-growth-back-biceps-rear-delts-2023 (primary; auto-captions): chest-supported machine row 3 × 10–12, a different grip each set, squeeze the shoulder blades.
- [N2] Jeff Nippard, how hard to train (Fitness Volt summary of his newsletter / Instagram post https://www.instagram.com/p/C5L5TPtu3CA/): https://fitnessvolt.com/jeff-nippard-how-hard-should-you-train/
- Project methodology: [`../methodology.md`](../methodology.md)

## Source audit (2026-10-25)
Every claim was checked against the linked page (WebFetch).

| Claim | Verdict | Change |
|---|---|---|
| Setup, 1 s pause, 2 s eccentric, elbows back | convention | Tagged (standard cues, no source) |
| Wide loading zones work for hypertrophy [S1] | supported | – |
| "8–12 is the traditional range used in practice [S8]" | removed | Not in RippedBody; 8–12 now tagged convention |
| Min 6 / max 12 / straight sets | convention | Tagged |
| "Failure gives little or no extra growth" [S2] | corrected | Refalo: trivial advantage (ES 0.19); RIR 2 tagged as a climbing-fatigue trade-off |
| "4–8 reps bias strength [S1]" | corrected | Heavy loads favour 1RM ([S9] Schoenfeld 2017, added); the rep numbers tagged convention |
| ~4% load change per rep [S8] | supported | Exact quote; labelled coaching rule of thumb |
| 24–48 h climbing-fatigue window | corrected | Source [S7] added (it was missing); flagged as extrapolated from a competition study |
| Chest-supported, cable and Meadows rows S tier; criteria [N1] | supported | "Best all-around back exercise" quote removed (not found); "iso-lateral" Meadows row removed |
| Nippard video link | corrected | Was a Maui Athletics clip (664VPfta8bA); now the ranking video jLvqKgW-_G8 |
| Machine row fits his criteria | convention | Tagged as inference |
| Nippard 1–2 RIR, last set to failure [N2] | supported | Secondary; primary Instagram link added |
| Rep progression ≈ load progression [S3] | supported | – |
| History: 12 sessions, 70 × 10 plateau, 80 × 4, anomaly 2026-08-15 | supported (from his data) | – |

## Review 2026-10-28
Second, deeper pass (row is B#3, right after the pull-up/dip superset; climbing Mon + Fri).

| Item | Finding | Change |
|---|---|---|
| Technique cues | Shoulder-blade squeeze now sourced to a primary Nippard video [N3]; seat height, 1 s pause, 2 s eccentric still unsourced | Partly sourced; rest stays **[convention]** (standard machine-row cues, no source found that sets the numbers) |
| Range 8–12, RIR 2 | Nippard uses 3 × 10–12 on a chest-supported machine row [N3]; RIR 2 kept for climbing (R-18) | No change |
| Warm-up | None in the plan: the back is already warm from 4 pull-up sets (methodology §14, "same muscles already warm") | No change |
| Position after explosive pull-ups | Pull-ups are at ~RIR 3 and short, so little carry-over fatigue; on 2026-10-25 the row also came after pull-ups (70×8, 65×8, 60×8, reps capped by the Hevy target 8) | No change |
| Weekly pulling volume | ~14 direct back sets/week + 2 climbing days; diminishing returns per extra set (Pelland 2026, methodology §11) argue against adding sets, not for removing them | No change |
| 2026-11-01 target 3 × 10 @ 65 kg | He has done 70 × 10 (07-12, 07-19, 09-13) and 65 × 10; 65 kg × 10 at RIR 2 is realistic | **No change** |
