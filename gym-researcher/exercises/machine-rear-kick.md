# Rear Kick (Machine)

- slug: `machine-rear-kick`
- CSV aliases: `Rear Kick (Machine)` (glute kickback machine)
- last updated: 2026-10-28

## Technique
- Brace the torso on the machine pad/handles (Nippard: kickbacks are "very stable if you brace against the machine" [N1]), hips square, working foot on the plate/pad.
- Torso leaned forward about 45–60° gives a more consistent tension curve (Nippard, kickback technique video [N2], filmed on a cable).
- Extend the hip by squeezing the glute; think **swing, not kick**: the leg moves back and up in an arc (more "kick" shifts work to the quads) [N2]. A slightly diagonal, up-and-out path biases the upper glutes ("great for the upper glutes especially if you kick up and out diagonally" [N1]). Do not arch the lower back (**[convention]**: neither video addresses it).
- Same speed on the last rep as on the first, and lower under control as a resisted negative [N2]. The ~1 s pause at the top is **[convention]** (Nippard mentions no pause).
- Do both legs with the same load and reps.

## Common mistakes
- Lumbar hyperextension at the top (the back does the work, not the glute).
- Swinging the leg using momentum; no control at the bottom.
- Rotating the pelvis open to get more range.
- Going to failure after football: the legs/glutes are already loaded once a week (R-18; **[convention]** caution).

## Alternatives
| Alternative | When to choose it |
|---|---|
| Cable glute kickback | Machine missing; same pattern with an ankle strap (**[convention]**) |
| Hip thrust / glute bridge | Barbell and band hip thrust variants are in the review's "very high" (>60% MVIC) activation group [S9]; kickbacks are not among the exercises it lists. Glute bridge is not in that group. More systemic fatigue (**[convention]**) |
| Step-up | Step-up variations showed the highest glute EMG in the review [S9]; less suitable as a light finisher |

## Rep range and intensity

| | Reps per set | Why |
|---|---|---|
| Minimum | 12 | Below 12: too heavy, reduce it (low end of Nippard's range [N2]) |
| Optimal range | 12–20 | Changed 2026-10-28 (was 10–15, a convention). Nippard recommends a higher rep range of about 12–20 for kickbacks [N2]; adaptations occur across a wide spectrum of loading zones [S1]. The higher top also suits the stack step (methodology §4) |
| Maximum | 20 | All 3 sets at 20 at RIR 2: add weight (top of [N2]) |
| Target RIR | 2 | Football adds leg/glute load (R-18); failure vs. non-failure gives only a trivial hypertrophy advantage (ES 0.19) [S2]. RIR 2 is **[convention]**; it overrides the isolation default (0–1) for the football reason |

- **Hypertrophy / joint-friendly glute work.** No strength goal; this is the last exercise of workout B (B#7).

## Progression
Double progression:
1. Keep the load until all 3 sets reach **20** at ~2 RIR.
2. Add **2.5 kg** (the smallest step seen in the log: 42.5 kg) and go back to ~12–14 reps.
3. **Stall:** 3 sessions without added reps: drop 10% (**[convention]**, methodology section 6).
4. **Football:** if there was a match/training within ~48 h and the hamstrings/glutes are sore, keep the load and do 2 sets or stop at RIR 3. Do not count this as a stall (**[convention]**, no source for the 48 h window).

```yaml
progression:
  method: double_progression
  rep_range: [12, 20]          # was [10, 15]; changed 2026-10-28 (Nippard 12-20)
  sets: 3
  target_rir: 2
  increment_kg: 2.5
  stall_sessions: 3
  on_stall: deload_10_percent
  plan_position: "B#7"
```

## Mateusz's history
Source: `data/raw/2026-10-25_hevy.csv`, only **3 sessions** (2026-07-12, 2026-07-19, 2026-09-13), always 12 reps.
- Pyramids: 5 → 20 → 40 kg; 20 → 40 → 42.5 kg; 30 → 40 → 50 kg (all × 12). Best: **50 kg × 12** (2026-09-13).
- Every set stopped at exactly 12 (the Hevy target), so the real RIR is unknown; the top load is probably below his 15-rep capacity.
- Not logged on 2026-10-18 or 2026-10-25 (skipped or not done): there is not enough data for a trend.
- Suggested next session (review 2026-10-28): **3 × 15 @ 42.5 kg** as straight sets. 50 × 12 was his top set (RIR unknown, every set stopped at the Hevy target 12) and the gap since 09-13 is ~7 weeks (methodology §7: ≥28 days → −10% ≈ 45 kg; 42.5 kg is one step lower for the first straight-set session). Then add reps to 3 × 20 → 45 kg.

## Equipment and anomaly notes
- Kickback machines differ widely (pad vs. foot plate, lever vs. stack); values from different machines are not comparable.
- The first set of 5 kg (2026-07-12) is a warm-up/learning set: exclude it from stats.

## Jeff Nippard's take
- Nippard ranks the **kickback low A tier** (transcript wording): "great for the upper glutes especially if you kick up and out diagonally" and "very stable if you brace against the machine" [N1] (quotes now checked against a transcript of the video [N1]). In his kickback technique video he uses 12–20 reps, a 45–60° torso lean and a swing-not-kick cue, and prefers a cable with an ankle strap over machine variants [N2].
- **Cross-check:** his upper-glute point is not tested by the sources found. The systematic review of glute EMG puts step-ups, deadlifts, hip thrusts, belt squats, split squats and lunges in the "very high" group and does not list kickbacks [S9]; there is no long-term kickback hypertrophy study in the sources found. Keep it as a low-fatigue finisher, not the main glute driver.

## Sources
- [S1] Schoenfeld BJ et al. (2021). Re-examination of the repetition continuum. *Sports* 9(2):32. https://doaj.org/article/6d51b905504d46f0873bb43d5d84bf21
- [S2] Refalo MC et al. (2023). Proximity-to-failure and hypertrophy: systematic review and meta-analysis. *Sports Med* 53(3):649–665. https://openrepository.aut.ac.nz/items/78679612-6ff4-4d00-95d1-7920d072a760/full
- [S9] Krause Neto W et al. (2020). Gluteus maximus activation during common strength and hypertrophy exercises: a systematic review. *J Sports Sci Med* 19(1):195–203. https://www.jssm.org/jssm-19-195.xml-abst
- [N1] Jeff Nippard, glute exercises ranked (summary): https://fitnessvolt.com/jeff-nippard-rates-glute-exercises/ (video: https://www.youtube.com/watch?v=3ryh7PNhz3E; quotes verified 2026-10-28 in the transcript https://tubescript.cc/transcript/3ryh7PNhz3E: "low A tier", no rep advice)
- [N2] Jeff Nippard, "Build Bigger Glutes With Perfect Training Technique ft. Stephanie Buttermore (Glute Kickback)" (2019-01-22), video https://www.youtube.com/watch?v=dJa_Nf4zdik, transcript https://rosetta.to/u/jeffnippard/build-bigger-glutes-with-perfect-training-technique-ft-stephanie-buttermore-glut (primary; auto-captions; cable kickback, prefers cable + ankle strap)
- Project methodology: [`../methodology.md`](../methodology.md)

## Source audit (2026-10-25)
Every claim was checked against the linked page (WebFetch).

| Claim | Verdict | Change |
|---|---|---|
| Kickback A tier; upper glutes with diagonal kick; brace on the machine [N1] | supported | Exact quotes added; removed the unverified "strongly recommend" wording |
| Pause, tempo, cable alternative, football caution | convention | Tagged |
| Hip thrust "among the highest" EMG; step-up highest [S9] | supported | Clarified: glute bridge not in the very-high group; kickbacks not listed |
| Wide loading zones [S1] | supported | – |
| 10–15 range, min 10, max 15, RIR 2 | convention | Tagged |
| "Failure adds little growth" [S2] | corrected | Now "trivial advantage (ES 0.19)" |
| "Last exercise of workout B (B#8)" | corrected | B#7 (plan and YAML agree) |
| 48 h football rule, 10% stall drop | convention | Tagged |
| 2.5 kg step (42.5 kg in log) | supported (from his data) | – |
| History: 3 sessions, all × 12, best 50 × 12; 5 kg first set = warm-up | supported (from his data) | Warm-up exclusion follows methodology section 9 (50% rule) |

## Review 2026-10-28
Second, deeper pass (B#7, last exercise; football is on Tuesday, 5 days before Sunday).

| Item | Finding | Change |
|---|---|---|
| Nippard quotes (were via Fitness Volt only) | Verified in a transcript; tier is "low A" [N1] | Wording fixed |
| Technique | Primary kickback video: 45–60° torso lean, swing back-and-up arc, steady tempo, resisted negative [N2] | Cues added; pause and lumbar cue stay **[convention]** |
| Range 10–15 (convention) | Nippard: ~12–20 reps for kickbacks [N2] | **Range changed to 12–20** (min 12, max 20) |
| RIR 2 / football rule | Football is Tuesday, so the 48 h rule does not apply on Sunday; RIR 2 kept as a low-fatigue finisher | No change |
| Machine vs cable | Nippard prefers cable + ankle strap [N2]; the plan's machine is fixed by Mateusz | No change |
| 2026-11-01 target 3 × 12 @ 42.5 kg | Likely ≥RIR 4 (top set 50 × 12) and now at the bottom of the new range | **RECOMMENDED PLAN CHANGE: 3 × 15 @ 42.5 kg** (small) |
