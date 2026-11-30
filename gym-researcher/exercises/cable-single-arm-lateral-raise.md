# Single Arm Lateral Raise (Cable)

- slug: `cable-single-arm-lateral-raise`
- CSV aliases: `Single Arm Lateral Raise (Cable)` (Hevy)
- last updated: 2026-10-28
- general rules: [methodology.md](../methodology.md)

## Technique
*Cues are coaching practice **[convention]** unless linked.*
- Cable at about hand height (Nippard: *"as long as you set the cable around hand height"*, [Fitness Volt](https://fitnessvolt.com/jeff-nippard-ranks-best-worst-shoulder-exercises/)), handle in the far hand, cable crossing in front of or behind the body; stand side-on, slight lean is fine.
- Raise in the **scapular plane, ~15–30° in front of the body** (not a front raise), "leaning out and up with your elbow", arms "soft" (slight fixed bend),
  and stop "once your elbow reaches shoulder height" (Nippard, [*How To Build Capped Shoulders*](https://www.youtube.com/watch?v=v_ZkxWzYnMc), 2019-01-29, via its auto-generated
  [transcript](https://rosetta.to/u/jeffnippard/how-to-build-capped-shoulders-optimal-training-explained-side-delts)).
- Lower under control (his "controlled reversal of the positive", same video) into the stretch across the body; 2 s is a **[convention]**.
  Full range rather than top-half partials: full ROM is slightly better on average and only long-length partials might add anything
  ([Wolf 2023](https://journal.iusca.org/index.php/Journal/article/view/182)); no lateral-raise ROM trial was found.
- A set is over when the arm can no longer reach the same height with the same posture (Nippard, same video). That is the practical meaning of RIR 0 here.
- Do all reps on the weaker side first, match reps on the other side. Same pulley height every session.

## Common mistakes
- Shrugging / swinging the torso to finish the rep (traps and momentum take over).
- Jumping 1.25 kg when the stack is this light: 2.5 → 3.75 kg is +50% (see Equipment).
- Unequal reps per side, or logging only one side.

## Alternatives
| Alternative | When to choose it |
|---|---|
| Behind-the-back cuffed cable lateral raise | Both arms at once; Nippard S tier, "twice as time-efficient" ([Fitness Volt](https://fitnessvolt.com/jeff-nippard-ranks-best-worst-shoulder-exercises/), [video](https://www.youtube.com/watch?v=SgyUoY0IZ7A)) |
| Lean-in dumbbell lateral raise | No cable free; Nippard A tier (same source) |
| Standing dumbbell lateral raise | Hypertrophy similar to cable in trained lifters (24 completers, 8 wk; [Larsen 2025](https://www.frontiersin.org/journals/physiology/articles/10.3389/fphys.2025.1611468/full)) |

## Rep range and intensity

| | Reps per set | Why |
|---|---|---|
| Minimum | 12 | below 12: weight too heavy, go back one step (Larsen 2025 used the same lower bound) |
| Optimal range | 12–20 | Larsen 2025 grew side delts (+3–5% thickness) with 12–16RM sets to failure, 5 sets/arm, 2×/week, double progression in 0.25 kg steps ([Frontiers](https://www.frontiersin.org/journals/physiology/articles/10.3389/fphys.2025.1611468/full)); light loads grow muscle when sets are hard ([Schoenfeld 2017](https://vuir.vu.edu.au/42281/), [SBS](https://www.strongerbyscience.com/?p=57109)). The upper bound 20 matches Nippard's side-delt advice: light weights for "something around 10 to 20 or even as high as 30 reps" ([video](https://www.youtube.com/watch?v=v_ZkxWzYnMc)); it is also needed because his stack steps are 33–50% |
| Maximum | 20 | all 3 sets at 20 → add the smallest weight step **[convention]** |
| Target RIR | 0–1 | small, low-risk isolation; hypertrophy improves closer to failure ([Robinson 2024](https://lida.sport-iat.de/ta/Record/4089104?lng=en)); for light loads the evidence *leans* toward failure or near it, but SBS calls the conclusion premature ([SBS on Lasevicius](https://www.strongerbyscience.com/?p=57109)) |

Strength vs. hypertrophy: purely a hypertrophy exercise (shoulder health and appearance). It adds little fatigue for the bench press
or muscle-up, so it can be trained hard. The range is wider than usual (12–20) because each weight step is a big relative jump.

## Progression
Double progression with straight sets, **reps first** (thresholds **[convention]**, methodology §3; Larsen 2025 used the same double-progression logic):
1. Keep the weight until all 3 sets (each side) reach 20 at RIR 0–1 → next session +1.25 kg, aim for 12+.
2. If any set drops below 12 after the increase → return to the previous weight.
3. Rep progression is as effective as load progression for hypertrophy ([Plotkin 2022](https://peerj.com/articles/14142)),
   so many sessions at the same weight are expected here (Plotkin tested lower-body lifts; transfer to lateral raises is an assumption).

Start point **[convention]**, from his data (2026-10-13: 1.25×15, 3.75×10, 3.75×10; earlier 3.75×15 twice): **3 × 3.75 kg**, aim 12–15 reps.

**Re-entry rule [convention]:** the last result (3.75 × 10, 10 on 2026-10-13, after a 55-day gap) is below the minimum of 12. On the first exposure after a gap of ≥14 days,
sets of 10–11 at 3.75 kg are accepted and do not trigger "too heavy" (methodology §7: results below `lo` after a gap do not count). Drop to 2.5 kg only if set 1 is below 10.
Going down now would be a −33% step to a load he did for 15 easy reps in July. Expect 10–13 reps per set on 2026-11-04 (22 days since the last session).

**Rest 1:30** (plan). Single-arm work: each arm rests while the other works. Rest beyond 90 s showed no appreciable extra hypertrophy
([Singer 2024](https://frontiersin.org/journals/sports-and-active-living/articles/10.3389/fspor.2024.1429789/abstract)).

```yaml
progression:
  method: double_progression
  rep_range: [12, 20]
  sets: 3                      # per side
  target_rir: 1
  increment_kg: 1.25           # smallest step seen in history (1.25, 2.5, 3.75, 5)
  stall_sessions: 3            # [convention] methodology §6
  on_stall: deload_10_percent  # [convention]; round down to the nearest stack step (= one step back)
  plan_position: "A#4"
```

## Mateusz's history
Source: `data/raw/2026-10-25_hevy.csv`, 9 sessions, 27 sets (2026-04-01 to 2026-10-13), all `normal`, pyramid loading.
- Typical: 1.25–2.5×15 (warm-up-like first set), 3.75×10–15, 5×6–10.
- Best: 3.75×15 (2026-07-22, 2026-08-19), 5×10 (2026-08-19). 2026-10-13 (3.75×10 ×2) is lower after an ~8-week (55-day) gap
  in this exercise (sessions on 08-26 and 09-10 skipped it): likely detraining, not a scale anomaly (interpretation).
- The first set is usually much lighter: it behaves like a warm-up, but Hevy logs it as `normal`. The planner should not count it
  as a working set if it is ≥ 1 step below the others **[convention]**, methodology §9.
- No scale anomalies found.

## Equipment and anomaly notes
- Cable stack, Hevy shows 1.25 kg steps. On ~3.75 kg each step is +33–50%; if the gym has add-on magnet weights or a
  pulley with a different ratio, use them (practical tip, no numbers taken from it: [Triage Method coach article](https://triagemethod.com/how-to-use-micro-progressions-in-the-gym/), cites no research).
- A different cable station (different pulley ratio) can halve or double the felt weight: treat a sudden ±50% change as a
  different machine, not progress (R-11) **[convention]**.

## Jeff Nippard's take
- Ranks the **cable lateral raise S tier**, his #1 for side delts: "nice even tension on your side delts throughout the range of motion",
  cable at about hand height ([video "The Best And Worst Shoulder Exercises"](https://www.youtube.com/watch?v=SgyUoY0IZ7A); [Fitness Volt summary](https://fitnessvolt.com/jeff-nippard-ranks-best-worst-shoulder-exercises/)).
- Min-Max program, week 1: cable lateral raise 2 × 8–10 @9/@10 (Day 3), machine lateral raise 2 × 8–10 @9/@10 (Day 5) ([Boostcamp](https://www.boostcamp.app/users/p1xXzM-jeff-nippards-min-max)).
- He prefers the cable for its "more consistent resistance curve" than the dumbbell ([video IdNOahFD450](https://rosetta.to/u/jeffnippard/the-lateral-raise-is-the-only-must-do-exercise-my-response), transcript).
- Research check: Larsen 2025 found cable and dumbbell raises equally effective, so the cable is a good choice, not a must.
  We go higher than his 8–10 (12–20) because Mateusz's stack forces 33–50% jumps; Larsen used 12–16 successfully.

## Sources
- Larsen S et al. 2025, Frontiers in Physiology 16:1611468: dumbbell vs. cable lateral raise. https://www.frontiersin.org/journals/physiology/articles/10.3389/fphys.2025.1611468/full
- Schoenfeld BJ et al. 2017, JSCR: low vs. high load. https://vuir.vu.edu.au/42281/ ; summary incl. Lasevicius: https://www.strongerbyscience.com/?p=57109
- Robinson ZP et al. 2024, Sports Medicine: proximity to failure. https://lida.sport-iat.de/ta/Record/4089104?lng=en
- Plotkin D et al. 2022, PeerJ: load vs. rep progression. https://peerj.com/articles/14142
- Micro-progressions (coach article, no research cited; practical tip only): https://triagemethod.com/how-to-use-micro-progressions-in-the-gym/
- Wolf M et al. 2023, IJSC 3(1): partial vs full ROM meta-analysis. https://doi.org/10.47206/ijsc.v3i1.182
- Singer A et al. 2024, Front Sports Act Living: inter-set rest and hypertrophy. https://frontiersin.org/journals/sports-and-active-living/articles/10.3389/fspor.2024.1429789/abstract
- Jeff Nippard: side-delt technique https://www.youtube.com/watch?v=v_ZkxWzYnMc (transcript https://rosetta.to/u/jeffnippard/how-to-build-capped-shoulders-optimal-training-explained-side-delts) ; cable vs dumbbell resistance curve https://rosetta.to/u/jeffnippard/the-lateral-raise-is-the-only-must-do-exercise-my-response ; shoulder ranking https://www.youtube.com/watch?v=SgyUoY0IZ7A ; Min-Max https://www.boostcamp.app/users/p1xXzM-jeff-nippards-min-max

## Source audit (2026-10-25)
Each source was opened and checked against the claim.

| Claim | Verdict | Change |
|---|---|---|
| Cable ≈ dumbbell lateral raise for side-delt growth in trained lifters (Larsen 2025) | supported | added sample/duration |
| Larsen used 12–16 reps to failure, 2×/week | supported | added: 5 sets/arm, 0.25 kg double progression |
| Range 12–20, min 12, max 20 | corrected / convention | lower bound matches Larsen; 20 tagged as convention (stack-step reason) |
| "With light loads closeness to failure matters most" (SBS on Lasevicius) | corrected | SBS says the evidence only *leans* that way and calls it premature |
| Robinson 2024, Schoenfeld 2017, Plotkin 2022 | supported | Plotkin transfer to lateral raises flagged as assumption |
| Nippard: cable lateral raise S tier, #1, hand height | supported | primary video title verified, his quote added |
| Nippard: behind-the-back cuffed S tier, both arms, twice as time-efficient | supported | link added (claim had none) |
| Nippard: lean-in DB A tier | supported | link added |
| Nippard Min-Max 8–10 @9/@10 | supported | split cable (Day 3) and machine (Day 5) |
| "~7-week gap" before 2026-10-13 | corrected | 55 days (~8 weeks) per his data |
| Micro-progression tip (Triage Method) | weak, kept | coach article with no research; marked as practical tip only |
| Increment 1.25 kg, stall 3, deload 10%, first-set-as-warm-up rule, ±50% = different machine | convention | tagged |
| History counts, bests, pyramid pattern | supported (his data) | re-counted from `data/raw/2026-10-25_hevy.csv` |

## Review 2026-10-28

Second, deeper pass (`../audits/2026-10-28-review-wednesday.md`).

| Area | Finding | Change |
|---|---|---|
| Technique | Arc, height and lean cues were [convention] | Now from Nippard's side-delt video (scapular plane 15–30° forward, lead with the elbow, stop at elbow-shoulder height, soft arms, set ends when height drops). 2 s eccentric stays [convention] |
| ROM | No source | Wolf 2023: full ROM; no lateral-raise-specific ROM trial |
| Rep range | Upper bound 20 was [convention] | Now supported by Nippard's 10–20 (up to 30) |
| **Next target** | Plan says 3 × 12–20 @ 3.75 kg, but the last result was 3.75 × 10, 10 | Re-entry rule added: 10–11 reps accepted on the first exposure after a ≥14-day gap; drop to 2.5 kg only if set 1 < 10. Plan wording should say "aim 10–15 this time" (plan change, minor) |
| Rest | 1:30 had no source | Singer 2024 |
| Order / interference | After pressing; delts lightly pre-fatigued, sports barely load them | No change |
| RIR, increment, stall rules | Still sensible | No change |
