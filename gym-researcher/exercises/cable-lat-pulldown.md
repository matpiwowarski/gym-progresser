# Lat Pulldown (Cable)

- slug: `cable-lat-pulldown`
- CSV aliases: `Lat Pulldown (Cable)`. Do **not** merge with `Lat Pulldown (Machine)` (a different machine with a different load scale: 35–72.5 kg there vs. 35–60 kg on the cable). One `Lat Pulldown (Machine)` session (2026-07-29) carries the note "Muscle up"; its meaning is unknown (open question), it is not part of this card.
- last updated: 2026-10-28

## Technique
- Thigh pads snug. Before the first rep lift the chest (upper back extended) and depress the shoulder blades; a moderate lean back is fine if it feels natural, but the cable should still travel in a fairly straight line seen from the side (Nippard, primary video [N5]). The earlier "~10–20°" angle had no source and is dropped.
- Grip: medium double-overhand, about 1–1.5× shoulder width (Nippard [N5]); a wide pronated bar or close neutral handle are both top tier in his ranking [N1].
- Pull the elbows **down and in** (not just the hands): seen from above, the elbows move forward only ~10–15°; ~45° shifts the work towards shoulder extension (Nippard [N5]). Pull until the bar lightly touches the upper sternum [N5].
- Resist the negative so the lats stretch at the top, then lift the chest and depress the shoulder blades again before the next rep [N5]. Pause and ~2 s eccentric: **[convention]** (Nippard gives no tempo numbers).
- Pull until the upper arm is aligned with the body; pulling further back, behind the torso, costs the lats leverage (Nippard cue for the one-arm pulldown, via Fitness Volt) [N2].

## Common mistakes
- Leaning far back and rowing the bar (turns into a row, uses momentum).
- Cutting the top stretch short (stretch and tension are Nippard's main criteria [N1]).
- Grinding to failure: this is the last pulling exercise of Workout B after pull-ups and rows, and climbing adds two more pulling sessions per week (R-18).

## Alternatives
| Alternative | When to choose it |
|---|---|
| Close neutral-grip pulldown | Elbow/wrist comfort; same top tier for Nippard [N1] |
| Half-kneeling one-arm cable pulldown | Unilateral focus, longer stretch; Nippard programs it 3 × 12–15 [N2] |
| Lat Pulldown (Machine) | Cable station busy (log it under its own name, different scale) |
| Pull-ups | No cable; less precise loading |

## Rep range and intensity

| | Reps per set | Why |
|---|---|---|
| Minimum | 8 | **[convention]** Fewer than 8 on the first set: load too heavy (or a different stack), reduce one increment |
| Optimal range | 8–12 | Nippard calls moderate weight for about 8–12 reps the sweet spot for pulldowns (primary video [N5]); adaptations occur across a wide spectrum of loading zones [S2]; his beginner program has 3 × 10 @8 [N3]. (Kinder to elbows already loaded by climbing: our reasoning, not sourced.) |
| Maximum | 12 | **[convention]** All 3 sets at 12 at target RIR: add weight |
| Target RIR | 2 (last set 1) | Failure vs. non-failure: trivial hypertrophy advantage (ES 0.19) [S3b], although hypertrophy improves somewhat closer to failure (Robinson 2024, methodology). RIR 2 is a **[convention]** because of climbing fatigue; it overrides the methodology default (RIR 1) |

- **Hypertrophy (this card's goal):** 8–12 reps, 1–2 RIR.
- **Strength:** heavier loads (>60% 1RM) give larger 1RM gains [S1] (the "4–6 reps" translation is **[convention]**), but pulling strength is trained by A#2 weighted pull-ups.
- **Weekly volume context:** Pull Up (Weighted) 4 + Pull Up 4 + Iso-Lateral Row 3 + this 3 = **14 direct back sets/week**, plus bouldering and rope climbing (indirect, not in the CSV). Weekly-volume meta-regressions show diminishing returns per added set [S5]; not adding pulldown sets is our conclusion from that (**[convention]**). The 14-set count is from the plan; climbing as ~2–3 indirect sets per session is a methodology convention.

## Progression
Double progression on straight sets:
1. Keep the load, add reps until **all 3 sets reach 12** at ~2 RIR.
2. Add **2.5 kg** (the log shows 2.5 kg steps on this stack, e.g. 42.5 kg) and return to ~8–9 reps.
3. **Stall:** 3 sessions without a rep or load increase: drop the load 10% and rebuild (**[convention]**, methodology section 6).
4. **Climbing fatigue:** if there was hard climbing in the previous 24–48 h, accept fewer reps and do not count the session as a stall. [S7] reports reduced climbing readiness 48 h after a bouldering **competition**; applying it to normal sessions is an extrapolation.

```yaml
progression:
  method: double_progression
  rep_range: [8, 12]
  sets: 3
  target_rir: 2
  increment_kg: 5              # Mateusz's lat pulldown stack moves in 5 kg steps (40, 45, 50, 55...); other machines allow 2.5 kg (2026-10-31)
  stall_sessions: 3
  on_stall: deload_10_percent
  plan_position: "B#4"
```

## Mateusz's history
Source: `data/raw/2026-10-25_hevy.csv`, 11 sessions of `Lat Pulldown (Cable)` (2026-04-08 to 2026-10-18).
- April–May: low-rep pyramids (e.g. 50×6, 60×3/60×4, 55×4–6).
- Since late June: higher reps, ramped sets: 42.5×12, 50×10, 60×4 (07-05); 45×12, 45×8, 45×10 (07-19); 45×12, 50×8, 50×8 (08-23); latest **45×10, 50×8, 50×8** (2026-10-18).
- Best sets: 60 × 4 (07-05), **50 × 10** (07-05), 45 × 12 (07-19, 08-23).
- Trend: flat since July (50 kg × 8–10). Not logged on 2026-10-25.
- Suggested next session (review 2026-10-28): **3 × 9 @ 47.5 kg**. Reason: his ramp sets suggest ~10–11 reps to failure at 47.5 kg (50 × 8 twice on 10-18, 50 × 10 once on 07-05; RIR not logged), the pulldown is now the third pulling exercise after pull-ups and rows, and the gap since 10-18 is 14 days (methodology §7: repeat, no progression required). 3 × 10 is possible on set 1 but would put sets 2–3 near failure. Then double progression to 3 × 12 → 50 kg.

## Equipment and anomaly notes
- Cable stacks differ between gyms (pulley ratios, stack plate size), so the same number is not comparable across gyms (R-11). If reps jump/drop >~30% at the same load, suspect a different station (**[convention]**; the planner's actual rule is the >15% e1RM deviation in methodology section 8).
- `Lat Pulldown (Machine)` (2026-04-22 to 08-15) is a separate exercise with heavier numbers (up to 72.5 kg): never merge, or it looks like a huge PR/regression.
- 2026-09-10 (a Wednesday session: 50×6, 55×6, 45×10) is a different workout context; usable but low-rep.

## Jeff Nippard's take
- In his back ranking (video 2024-02-05) **all pulldown variations are top tier** (wide-grip, neutral-grip, half-kneeling one-arm), on his criteria stretch & tension, "feels good", simple progression; pull-ups are placed lower (tier 2 in the Fitness Volt summary) [N1].
- Prescriptions found: lat pulldown 3 × 10 @8 in his beginner Fundamentals program [N3]; half-kneeling one-arm pulldown 3 × 12–15, pull until the upper arm is aligned with the body [N2]. Most sets at 1–2 RIR for lifters with >1 year of training [N4].
- **Cross-check:** the 8–12 range and 2 RIR are consistent with his prescriptions and the research [S2][S3b]; neither sets these exact numbers.

## Sources
Research:
- [S1] Schoenfeld BJ et al. (2017). Low- vs. high-load resistance training meta-analysis. *JSCR* 31(12):3508–3523. https://doi.org/10.1519/JSC.0000000000002200
- [S2] Schoenfeld BJ et al. (2021). Loading recommendations ... repetition continuum. *Sports* 9(2):32. https://doaj.org/article/6d51b905504d46f0873bb43d5d84bf21
- [S3b] Refalo MC et al. (2023). Proximity-to-failure and hypertrophy meta-analysis. *Sports Med* 53(3):649–665. https://openrepository.aut.ac.nz/items/78679612-6ff4-4d00-95d1-7920d072a760/full
- [S5] Pelland JC et al. (2026). The resistance training dose response: meta-regressions exploring the effects of weekly volume and frequency on muscle hypertrophy and strength gains. *Sports Med* 56(2):481–505. https://pubmed.ncbi.nlm.nih.gov/41343037/ (record: https://sponet.de/sponet/Record/4097139?lng=en; preprint: https://sportrxiv.org/index.php/server/preprint/download/460/967/908)
- [S7] Saeterbakken AH et al. (2024). Editorial: Injuries, injury prevention and training in climbing. *Front Sports Act Living* 6:1390338. https://www.frontiersin.org/journals/sports-and-active-living/articles/10.3389/fspor.2024.1390338/full
Jeff Nippard:
- [N1] Back exercise ranking (summaries): https://barbend.com/jeff-nippard-ranks-best-and-worst-back-exercises, https://fitnessvolt.com/jeff-nippard-best-and-worst-back-exercises (video: https://www.youtube.com/watch?v=jLvqKgW-_G8)
- [N2] Back & biceps workout: https://fitnessvolt.com/jeff-nippard-back-and-biceps-workout-backed-by-science/ (video: https://www.youtube.com/watch?v=DXL18E7QRbk)
- [N3] Fundamentals Hypertrophy Program (Boostcamp listing): https://www.boostcamp.app/users/vmY3Wd-jeff-nippard-lu-fundamentals-hypertrophy-program
- [N5] Jeff Nippard, "How To Build A V-Tapered Back: Lat Training Dos and Don'ts" (2019-09-17), video https://www.youtube.com/watch?v=O94yEoGXtBY, transcript https://rosetta.to/u/jeffnippard/how-to-build-a-v-tapered-back-lat-training-dos-and-don-ts (primary; auto-captions)
- [N4] How hard to train (Fitness Volt summary of his newsletter / Instagram post https://www.instagram.com/p/C5L5TPtu3CA/): https://fitnessvolt.com/jeff-nippard-how-hard-should-you-train/
- Project methodology: [`../methodology.md`](../methodology.md)

## Source audit (2026-10-25)
Every claim was checked against the linked page (WebFetch).

| Claim | Verdict | Change |
|---|---|---|
| 10–20° lean, pause, 2 s eccentric | convention | Tagged (no source for the numbers) |
| Wide and neutral grips both top tier; stretch criterion [N1] | supported | – |
| Upper arm to torso line cue [N2] | supported | Wording matched ("aligned with the body") |
| One-arm pulldown 3 × 12–15 [N2]; pulldown 3 × 10 @8 [N3] | supported | Clarified that [N3] is a beginner program |
| Pulldowns ranked above pull-ups [N1] | supported | Tiers stated per summary |
| Wide loading zones [S2] | supported | – |
| 8–12 range, min 8, max 12 | convention | Tagged; elbow-stress reason marked as unsourced |
| "Close-to-failure gives only a trivial benefit" [S3b] | corrected | Added Robinson 2024 (hypertrophy improves closer to failure); RIR 2 tagged as climbing trade-off |
| "4–6 reps bias strength [S1]" | corrected | [S1] compares >60% vs ≤60% 1RM; rep numbers tagged convention |
| Diminishing returns per weekly set [S5] | supported | Source upgraded from preprint to Sports Med 2026 |
| "No case for adding pulldown sets" | convention | Tagged as our conclusion |
| Climbing 24–48 h no-stall rule [S7] | corrected | Flagged as extrapolated from a competition study |
| 2.5 kg stack steps; 10% stall drop; >30% rep jump = other station | convention | Tagged; steps confirmed in his data |
| History: 11 sessions, ramps, best sets, flat since July | supported (from his data) | – |

## Review 2026-10-28
Second, deeper pass (pulldown is B#4: after pull-ups and the row; climbing Mon + Fri).

| Item | Finding | Change |
|---|---|---|
| Lean "~10–20°" (convention) | Nippard: moderate lean is fine if natural, cable path fairly vertical [N5]; no source gives an angle | Angle dropped, Nippard's cue used |
| Elbow path, bar height, grip, scapular depression | All stated in a primary Nippard video [N5] | Cues added with source |
| 8–12 range (convention) | Nippard: about 8–12 reps is the sweet spot for pulldowns [N5] | **Convention tag replaced** |
| Tempo / pause numbers | Not in any source found | Stays **[convention]** |
| Pulling volume | Third pulling exercise on Sunday + climbing Monday ~24 h later; RIR 2 keeps it moderate; adding sets is not supported (diminishing returns, Pelland 2026) | No change |
| 2026-11-01 target 3 × 10 @ 47.5 kg | ~10–11 RM estimate, 14-day gap, after two other pulls → sets 2–3 would be ~RIR 0 | **RECOMMENDED PLAN CHANGE: 3 × 9 @ 47.5 kg** (small) |
