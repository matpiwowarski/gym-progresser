# Overhead Triceps Extension (Cable)

- slug: `cable-overhead-triceps-extension`
- CSV aliases: `Overhead Triceps Extension (Cable)`
- last updated: 2026-10-28

## Technique
- Face away from the cable (rope or straight bar), staggered stance, torso slightly forward, elbows pointing up/forward, roughly shoulder-width apart (**[convention]**: setup cues, no source).
- Lower the hands behind the head into a **deep stretch** of the long head (the long head crosses the shoulder, so the overhead position stretches it [N1]), then extend fully without moving the upper arms. Note: Maeo trained a 90° elbow range [S7], so "deeper than that" is not tested.
- Controlled tempo (~2 s down). Maeo et al. used 2 s concentric / 2 s eccentric [S7].

## Common mistakes
- Elbows flaring wide or moving forward and back (turns it into a pullover/press).
- Short range at the bottom: the overhead (stretched) arm position is what made it beat pushdowns in [S4].
- Arching the lower back to finish reps.
- Too heavy after bench + dips: the triceps are already pre-fatigued at B#6 (after B#1 bench and B#2b dips, PD-006).

## Alternatives
| Alternative | When to choose it |
|---|---|
| Rope overhead extension | Wrist/elbow comfort; Nippard: A tier, "may be similarly effective" [N1] |
| Dumbbell / EZ-bar overhead extension | No cable station |
| Single Arm Triceps Pushdown (Cable) | Already in workout A; not a replacement for the overhead stretch |

## Rep range and intensity

| | Reps per set | Why |
|---|---|---|
| Minimum | 8 | **[convention]** Below 8: too heavy for an elbow-stressful isolation exercise, reduce it |
| Optimal range | 8–12 | **[convention]**: Hevy's 6–12 narrowed. Growth is similar across a wide spectrum of loads [S1], so dropping 6–7 costs no growth; that low reps add elbow stress is our reasoning, not a sourced finding. Maeo used 5 × 10 [S7]; Nippard's own program 2 × 8–10 [N3] |
| Maximum | 12 | **[convention]** All 3 sets at 12: add weight |
| Target RIR | 1–2 (last set 0–1) | Nippard takes the last set of low-risk exercises to failure [N2]; failure vs. non-failure gives only a trivial hypertrophy advantage (ES 0.19) [S2]. Exact RIR **[convention]** (methodology isolation default) |

- **Hypertrophy only** (triceps size and lockout support for the bench). Strength work for the triceps comes from the flat bench and dips.

## Progression
Double progression:
1. Keep the load until all 3 sets reach **12** reps (last set may be at RIR 0–1).
2. Add **2.5 kg** (the cable stack step seen in his log; ~14% at 17.5 kg) and go back to ~8–9 reps. Maeo's protocol raised the load 5% once all 5 × 10 were completed [S7]; with a 2.5 kg stack step that isn't possible, so expect a bigger rep drop.
3. **Stall:** 3 sessions without added reps: drop 10% and rebuild (**[convention]**, methodology section 6).
4. **Bad day / elbow pain:** keep the load and stop at RIR 2; switch to the rope if the elbows hurt (**[convention]**).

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
- Since moving to Sunday: 17.5 × 7 and 17.5 × 6, i.e. **17.5 kg reps dropped by half**. Likely causes (our interpretation): a 2-month gap after July and pre-fatigue from weighted dips, incline press and overhead press earlier in those Sunday sessions (both presses were later removed: PD-003, PD-004). Probably a context change, not a different machine. Do **not** treat the July best as the Sunday baseline.
- Suggested next session: **3 × 15 kg** as straight sets, aiming for 10–12; go to 17.5 kg after 3 × 12.

## Equipment and anomaly notes
- Cable stack: numbers differ between stations (pulley ratio), and the rope vs. bar attachment also changes the feel. If the station changes, rebase the load ("adjust load ~4% up or down for every rep outside the range", coach rule of thumb [S8]).
- The workout position matters: compare only sessions from the same slot (B#6) for stall logic (**[convention]**).

## Jeff Nippard's take
- Nippard ranks the **cable overhead extension S tier with a straight bar (A tier with a rope)** and calls it the top all-around triceps exercise, "validated as a superior exercise in long-term hypertrophy studies" [N1]. **Correction 2026-10-28:** the "~40%" figure *is* his: in the video he says "this 2023 study found that overhead extensions caused about 40% more triceps growth than press downs" (primary transcript [N4]); it matches Maeo's whole-triceps result (+19.9% vs +13.9%, i.e. ~43% more) [S4]. On the rope (A tier) he adds that he does not think the difference from the bar is huge long term if you push hard and track progress [N4].
- In his own 1-year program: cable overhead triceps extension 2 × 8–10 [N3].
- **Cross-check (agrees):** Maeo et al. found +28.5% vs. +19.6% long-head volume, and +14.6% vs. +10.5% for the lateral/medial heads, overhead vs. pushdown (21 **untrained** adults, 12 weeks, 2×/week, 5 × 10, 90° elbow range) [S4, S7]. His rule of the last set to failure on low-risk exercises [N2] is reflected in the last-set RIR 0–1.

## Sources
- [S1] Schoenfeld BJ et al. (2021). Re-examination of the repetition continuum. *Sports* 9(2):32. https://doaj.org/article/6d51b905504d46f0873bb43d5d84bf21
- [S2] Refalo MC et al. (2023). Proximity-to-failure and hypertrophy: systematic review and meta-analysis. *Sports Med* 53(3):649–665. https://openrepository.aut.ac.nz/items/78679612-6ff4-4d00-95d1-7920d072a760/full
- [S4] Maeo S et al. (2023). Triceps brachii hypertrophy is substantially greater after elbow extension training performed in the overhead versus neutral arm position. *Eur J Sport Sci*. https://doi.org/10.1080/17461391.2022.2100279 (PubMed: https://pubmed.ncbi.nlm.nih.gov/35819335/)
- [S7] Stronger By Science, analysis of [S4]. https://www.strongerbyscience.com/?p=57800
- [S8] Andy Morgan (RippedBody), Progression guide (coach, not research). https://rippedbody.com/progression/
- [N1] Jeff Nippard, "The Best & Worst Triceps Exercises" (summary): https://barbend.com/news/jeff-nippard-ranks-best-and-worst-triceps-exercises/ (video: https://youtu.be/OpRMRhr0Ycc)
- [N4] Jeff Nippard, "The Best & Worst TRICEPS Exercises (Ranked Using Science)" (2024-05-24), video https://www.youtube.com/watch?v=OpRMRhr0Ycc, transcript https://rosetta.to/u/jeffnippard/the-best-worst-triceps-exercises-ranked-using-science (primary; auto-captions). Gives no stance/elbow cues and no reps for this exercise.
- [N2] Jeff Nippard, how hard to train (Fitness Volt summary of his newsletter / Instagram post https://www.instagram.com/p/C5L5TPtu3CA/): https://fitnessvolt.com/jeff-nippard-how-hard-should-you-train/
- [N3] Jeff Nippard, 1-year transformation workout (Fitness Volt summary): https://fitnessvolt.com/jeff-nippard-workout-blueprint-1-year-to-transform-his-physique/
- Project methodology: [`../methodology.md`](../methodology.md)

## Source audit (2026-10-25)
Every claim was checked against the linked page (WebFetch). Maeo protocol details were verified through the SBS analysis [S7] (PubMed was captcha-blocked; abstract read via Europe PMC).

| Claim | Verdict | Change |
|---|---|---|
| Maeo: 2 s / 2 s tempo, 5 × 10, 2×/week, 12 weeks, +5% load rule | supported | Attributed to [S7]; added "untrained" and 90° range |
| Maeo: long head +28.5% vs +19.6%, lateral/medial +14.6% vs +10.5% | supported | – |
| Nippard: straight bar S tier, rope A tier, best all-around [N1] | supported | – |
| "He cites ~40% more growth" | corrected | The figure is BarBend's, not a Nippard quote; matches Maeo's whole-triceps +19.9% vs +13.9% |
| "Low reps add elbow stress without extra growth [S1]" | corrected | [S1] supports "no extra growth" only; elbow stress tagged convention |
| 8–12 range, min 8, max 12, RIR 1–2 | convention | Tagged |
| Failure not required [S2] | supported | Wording: trivial advantage (ES 0.19) |
| Nippard 2 × 8–10 in his program | corrected | New source [N3] |
| 2.5 kg step ≈ 15% at 17.5 kg | corrected | 14% |
| "Pre-fatigued at B#7 after dips + incline" | corrected | Slot is B#6; incline (PD-004) and OHP (PD-003) removed; now after bench + dips |
| Same-slot stall comparison "B#7" | corrected | B#6 |
| ~4% per rep rebase [S8] | supported | Labelled coach rule of thumb |
| History: 5 sessions, 17.5 × 12 best, Sunday 17.5 × 7 / × 6 | supported (from his data) | Causes labelled as interpretation |

## Review 2026-10-28
Second, deeper pass (B#6, after bench 4 × 8 and dips 3 sets on the same day).

| Item | Finding | Change |
|---|---|---|
| "~40% figure is BarBend's, not Nippard's" (2026-10-25 audit) | Wrong: he says it himself in the video [N4] | **Corrected** |
| Bar S tier / rope A tier | Confirmed in the primary transcript [N4] | Source upgraded |
| Setup cues (stance, elbows) | Nippard's ranking gives none [N4]; no other source checked sets them | Stay **[convention]** (standard cable cues) |
| 8–12, RIR 1 (last set 0–1) | Isolation, low risk; Nippard takes the last set of low-risk exercises to failure [N2] | No change |
| Pre-fatigue | Comes after bench + dips (both triceps-heavy). On 2026-10-25 it came after dips, incline and OHP and he still did 15 × 12 | No change |
| 2026-11-01 target 3 × 11 @ 15 kg | 15 × 12 done on 10-25 (before a 17.5 kg set), and the pressing load before it is now smaller (no incline/OHP) | **No change** |
