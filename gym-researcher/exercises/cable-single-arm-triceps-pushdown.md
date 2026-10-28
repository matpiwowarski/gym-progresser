# Single Arm Triceps Pushdown (Cable)

- slug: `cable-single-arm-triceps-pushdown`
- CSV aliases: `Single Arm Triceps Pushdown (Cable)` (Hevy). Different exercise: `Triceps Rope Pushdown`.
- last updated: 2026-10-28
- general rules: [methodology.md](../methodology.md)

## Technique
*Cues are coaching practice **[convention]** unless linked; the ~90° return matches the range Maeo 2022 trained.*
- High pulley, single handle; upper arm pinned to the side, slight forward lean.
- Extend the elbow fully, pause briefly, control the return to ~90° or a bit more of elbow flexion.
  The lockout matters: Nippard calls "the second half of the press down … the hardest part of that exercise"
  ([*The Ultimate Push Workout* 2023](https://www.youtube.com/watch?v=c3pbe3qzatQ), via [transcript](https://rosetta.to/u/jeffnippard/the-ultimate-push-workout-for-muscle-growth-chest-shoulders-triceps-2023)).
  He uses second-half partials there only as a superset finisher; this card keeps full range (full ROM ≥ partial on average, [Wolf 2023](https://journal.iusca.org/index.php/Journal/article/view/182)).
- Elbows "comfortably tucked in and locked into place" and the shoulder kept still is Nippard's cue for skull crushers
  ([*How To Build Huge Triceps*](https://www.youtube.com/watch?v=popGXI-qs98), 2018, via [transcript](https://rosetta.to/u/jeffnippard/how-to-build-huge-triceps-with-optimal-training-technique));
  it applies to any elbow extension, but no primary Nippard cue for the single-arm pushdown itself was found.
- Weaker arm first, match reps on the other arm. Same handle and pulley every session.

## Common mistakes
- Elbow drifting forward/back, so the shoulder and body weight help.
- Partial lockout under heavy loads.
- Jumping 2.5 kg at once (10 → 12.5 kg is +25%; history shows reps crash to 3–4).

## Alternatives
| Alternative | When to choose it |
|---|---|
| Straight-bar pushdown (both arms) | Nippard A tier ([BarBend](https://barbend.com/news/jeff-nippard-ranks-best-and-worst-triceps-exercises/)); more stable and time-efficient **[convention]** |
| Rope pushdown | Nippard B tier: "ropes involve too much forearm stabilization" ([BarBend](https://barbend.com/news/jeff-nippard-ranks-best-and-worst-triceps-exercises/)) |
| Overhead cable extension | More long-head growth ([Maeo 2022](https://www.strongerbyscience.com/?p=57800)); already in Workout B (B#6) |

## Rep range and intensity

| | Reps per set | Why |
|---|---|---|
| Minimum | 8 | below 8: drop one step **[convention]** |
| Optimal range | 8–15 | hypertrophy accessory; Maeo 2022 grew the triceps with 5 × 10 reps 2×/week (untrained subjects, 12 wk); growth similar across loads when sets are hard ([Schoenfeld 2017](https://vuir.vu.edu.au/42281/)). Nippard advises "moderate weight somewhere in the 8 to 20 rep zone" for skull crushers to spare the elbows (same triceps video; a different exercise, context only) |
| Maximum | 15 | all 3 sets at 15 → +1.25 kg **[convention]**: overrides the methodology's 10–15 default downwards (8) so heavier straight sets fit |
| Target RIR | 1 (last set 0) | low-risk isolation; hypertrophy improves closer to failure ([Robinson 2024](https://lida.sport-iat.de/ta/Record/4089104?lng=en)) |

Strength vs. hypertrophy: this is a lockout/triceps-size accessory for the bench press. Triceps are already loaded by bench (A#1, B#1)
and dips (B#2b). The 3 sets are fixed by Mateusz (R-15). Per-session volume has diminishing returns, but the no-detectable-benefit
point is ~11 fractional sets per session ([Remmert/Pelland 2025 preprint](https://sportrxiv.org/index.php/server/preprint/view/537)),
so the research does not say 3 is "enough"; it is a plan constraint. The wider range (8–15) absorbs the
12–14% jump of each 1.25 kg step **[convention]**.

**Rest 1:30** (plan, PD-006): each arm rests while the other works; no appreciable extra hypertrophy beyond 90 s
([Singer 2024](https://frontiersin.org/journals/sports-and-active-living/articles/10.3389/fspor.2024.1429789/abstract)).

## Progression
Double progression with straight sets (thresholds **[convention]**, methodology §3):
1. Add reps until all 3 sets (each arm) reach 15 → +1.25 kg, aim 8+.
2. First set below 8 after the increase → back to the previous weight.
3. Do not mix loads in one session (current pattern 8.75 / 11.25 / 8.75). Rep progression is valid progress ([Plotkin 2022](https://peerj.com/articles/14142)).

Start point **[convention]**, from his data (2026-10-20: 8.75×10, 11.25×6, 8.75×12): **3 × 10 kg**, aim 10+ (10×12 and 10×10 done before).

```yaml
progression:
  method: double_progression
  rep_range: [8, 15]
  sets: 3                      # per arm
  target_rir: 1
  increment_kg: 1.25           # stack steps seen: 7.5, 8.75, 10, 11.25, 12.5
  stall_sessions: 3            # [convention] methodology §6
  on_stall: deload_10_percent  # [convention]; round down to the nearest stack step
  plan_position: "A#5"
```

## Mateusz's history
Source: `data/raw/2026-10-25_hevy.csv`, 6 sessions, 18 sets (2026-07-22 to 2026-10-20), all `normal`.
- Pattern: medium set, heavy set, back-off set (e.g. 10×10, 12.5×4, 7.5×15).
- Best: 10×12 (2026-07-29), 12.5×4 (2026-08-19). The heavy middle set (11.25–12.5 kg) lands at 3–6 reps, below any useful range.
- No real progress in 3 months: the load bounces between 7.5 and 12.5 kg with no rule. Straight sets should make progress readable (expectation, not a measured effect).
- 2026-10-20 was an off-plan "Szybki trening" (Q-08); loads match the normal sessions, so no anomaly.

## Equipment and anomaly notes
- Cable stack in 1.25 kg steps (per Hevy). Different gyms/pulleys can have 2:1 ratios: a sudden ~2× load change means a different
  machine, not progress (R-11) **[convention]**.
- Use add-on weights if available for smaller jumps (practical tip: [Triage Method coach article](https://triagemethod.com/how-to-use-micro-progressions-in-the-gym/), cites no research).

## Jeff Nippard's take
- Ranks the overhand straight-bar pushdown **A tier** (would be S if it hit the long head more), rope **B tier**, and cable overhead
  extensions **S tier** with a straight bar (A tier with a rope); single-arm pushdowns are not rated separately
  ([video "The Best & Worst TRICEPS Exercises"](https://youtu.be/OpRMRhr0Ycc); [BarBend summary](https://barbend.com/news/jeff-nippard-ranks-best-and-worst-triceps-exercises/)): *"If not for underwhelming long-head activity, bar press downs would be S-tier."*
- Min-Max, week 1: rope pushdown 2 × 6–8 @9/@10 ([Boostcamp](https://www.boostcamp.app/users/p1xXzM-jeff-nippards-min-max)).
- Research check: agrees with Maeo 2022 (overhead +28.5% vs. pushdown +19.6% long-head volume; both grew; untrained subjects, so effect sizes may be smaller for Mateusz). Keeping the pushdown in
  A is fine because Workout B already has the overhead extension. We use 8–15 instead of 6–8 for the stack-jump reason above.

## Sources
- Maeo S et al. 2022, Eur J Sport Sci, doi:10.1080/17461391.2022.2100279 (PubMed https://pubmed.ncbi.nlm.nih.gov/35819335/); summary https://www.strongerbyscience.com/?p=57800
- Schoenfeld BJ et al. 2017, JSCR: low vs. high load. https://vuir.vu.edu.au/42281/
- Robinson ZP et al. 2024, Sports Medicine: proximity to failure. https://lida.sport-iat.de/ta/Record/4089104?lng=en
- Plotkin D et al. 2022, PeerJ: load vs. rep progression. https://peerj.com/articles/14142
- Remmert JF, Pelland JC et al. 2025, SportRxiv preprint: per-session volume. https://sportrxiv.org/index.php/server/preprint/view/537
- Micro-progressions (coach article, no research cited; practical tip only): https://triagemethod.com/how-to-use-micro-progressions-in-the-gym/
- Wolf M et al. 2023, IJSC 3(1): partial vs full ROM meta-analysis. https://doi.org/10.47206/ijsc.v3i1.182
- Singer A et al. 2024, Front Sports Act Living: inter-set rest and hypertrophy. https://frontiersin.org/journals/sports-and-active-living/articles/10.3389/fspor.2024.1429789/abstract
- Jeff Nippard: push workout 2023 https://www.youtube.com/watch?v=c3pbe3qzatQ (transcript https://rosetta.to/u/jeffnippard/the-ultimate-push-workout-for-muscle-growth-chest-shoulders-triceps-2023) ; triceps technique 2018 https://www.youtube.com/watch?v=popGXI-qs98 (transcript https://rosetta.to/u/jeffnippard/how-to-build-huge-triceps-with-optimal-training-technique) ; triceps ranking https://youtu.be/OpRMRhr0Ycc ; Min-Max https://www.boostcamp.app/users/p1xXzM-jeff-nippards-min-max

## Source audit (2026-10-25)
Each source was opened and checked against the claim.

| Claim | Verdict | Change |
|---|---|---|
| Maeo 2022: overhead +28.5% vs. pushdown +19.6% long-head volume | supported | added: untrained, 21 subjects, 5×10, 2×/wk, 12 wk |
| Schoenfeld 2017, Robinson 2024, Plotkin 2022 | supported | none |
| "3 sets is enough; more per-session volume gives diminishing returns" (Remmert/Pelland 2025) | corrected | preprint's threshold is ~11 fractional sets/session; 3 sets restated as a plan constraint (R-15) |
| Nippard: bar pushdown A, rope B, overhead S; single-arm not rated | supported | added his quote and the rope/straight-bar overhead split |
| Rope = more forearm involvement | supported | Nippard quote added |
| Straight-bar "more stable, time-efficient" | convention | tagged |
| Nippard Min-Max rope pushdown 6–8 @9/@10 | supported | none |
| "Load bounces between 8.75 and 12.5 kg" | corrected | his data shows 7.5–12.5 kg |
| Plan references "dips (B#2)", "overhead extension (#7)" | corrected | current plan: dips B#2b, overhead extension B#6, bench also B#1 |
| Range 8–15, +1.25 kg, stall 3, deload 10%, start 3×10 kg, 2× load = different machine | convention | tagged |
| Micro-progression tip (Triage Method) | weak, kept | marked as practical tip only |
| History: 6 sessions/18 sets, best 10×12, heavy set at 3–6 reps | supported (his data) | re-counted |

## Review 2026-10-28

Second, deeper pass (`../audits/2026-10-28-review-wednesday.md`).

| Area | Finding | Change |
|---|---|---|
| Technique | All cues were [convention] | Lockout emphasis now from Nippard (2023 push workout); elbow/shoulder cue from his skull-crusher video, flagged as a transfer. No primary Nippard single-arm pushdown cue exists that we could find; pulley/handle and ~90° return stay [convention] |
| ROM | No source | Wolf 2023 (full ROM); his second-half partials are a finisher, not used here |
| Rep range | 8–15 | Context from Nippard's 8–20 for another elbow-extension exercise; kept |
| Rest | 1:30 had no source | Singer 2024 |
| Order / interference | After bench (triceps pre-fatigued, intended); sports do not load triceps | No change |
| Next target | Skipped on 2026-10-28; 15 days since 2026-10-20 (gap rule: repeat the load) | Carries over: **3 × 8–15 @ 10 kg** per arm, RIR 1 |
| RIR, increment, stall rules | Still sensible | No change |
