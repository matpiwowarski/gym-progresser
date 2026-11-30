# Behind the Back Curl (Cable)

- slug: `cable-behind-the-back-curl`
- CSV aliases: `Behind the Back Curl (Cable)` (exercise note: "Single arm"). Also known as the face-away Bayesian cable curl.
- last updated: 2026-10-28

## Technique
- Performed **single arm**: set the cable at about hand height and stand facing away from it, one or two steps forward (Nippard, primary video [N4]; he curls both arms together but says "you can always do one arm at a time" [N4]). The working arm is slightly behind the torso, so the biceps starts stretched ("by placing your arms back behind your torso you get maximum stretch on the biceps" [N4]). Staggered stance is **[convention]**.
- Keep the upper arm still (the elbow may drift forward slightly at the top). Curl to full flexion, squeeze, lower slowly (~2 s) back to a full stretch.
- Do both arms with the same load and reps; start with the weaker arm (**[convention]**, common practice, no source).

## Common mistakes
- Letting the shoulder roll forward and the elbow swing, which turns the curl into a front raise and loses the stretch.
- Cutting the bottom range: the stretched position is the point of this exercise [N1]; training the initial (elbow-extended) range of a curl grew the distal biceps more than the final range [S5].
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
| Minimum | 8 | **[convention]** Below 8: the load is too heavy for this small, high-stretch exercise, reduce it |
| Optimal range | 8–15 | **[convention]**: methodology relative-jump rule (the 2.5 kg step is 25% of 10 kg, so the range is extended above the Hevy 8–10). Supported in principle: adaptations occur across a wide spectrum of loading zones [S1]. Nippard's own program uses 2 × 8–10 [N3] |
| Maximum | 15 | **[convention]** All 3 sets at 15 at RIR 1–2: add weight |
| Target RIR | 2 (last set 1) | Biceps and forearms already get a lot of work from bouldering + rope climbing (R-18); failure vs. non-failure gives only a trivial hypertrophy advantage (ES 0.19) [S2]. RIR 2 is a **[convention]** trade-off |

- **Hypertrophy only**: there is no strength goal for this exercise. Its role is to support the muscle-up/pull-ups by building the elbow flexors, without adding much fatigue.

## Progression
Double progression with a **wide rep range** (because of the coarse cable step):
1. Keep the load and add reps until all 3 sets reach **15** at ~1–2 RIR.
2. Then add the smallest step: **1.25 kg** if the gym has an add-on weight, otherwise **2.5 kg**, and go back to ~8–10 reps.
3. Rep progression alone gives similar growth to load progression [S3], so long rep-only progressions are fine here.
4. **Stall:** 3 sessions without added reps: drop 10% and rebuild (**[convention]**, methodology section 6). Do **not** count sessions within ~24–48 h of a hard climbing day as stalls (**[convention]**, methodology section 10).
5. **Climbing conflict:** if the forearms/elbows are sore, do 2 sets or stop at RIR 3 instead of pushing (**[convention]**, a cautious rule; no source links this curl to climber's elbow).

```yaml
progression:
  method: double_progression
  rep_range: [8, 15]
  sets: 3
  target_rir: 2
  increment_kg: 2.5            # use 1.25 if the gym has an add-on plate
  stall_sessions: 3
  on_stall: deload_10_percent
  plan_position: "B#5"
```

## Mateusz's history
Source: `data/raw/2026-10-25_hevy.csv`, 4 sessions (2026-07-19, 2026-09-13, 2026-10-18, 2026-10-25), single arm.
- Load has been flat at **10 kg** since July, with a 7.5 kg set each session.
- Best: 10 × 10 (several times); 7.5 × 12 (2026-09-13).
- No progress: the 10 kg sets were 10 + 8, 10 + 6, 10 + 6 and 8 + 8 (latest). The second 10 kg set drops to 6–8, which suggests (our reading, not a sourced rule) the load is too heavy for 3 straight sets.
- Suggested next session: **3 × 7.5 kg**, aiming for 12–15 reps; go to 10 kg only after 3 × 15.

## Equipment and anomaly notes
- Cable stack loads differ between gyms and stacks (pulley ratios), so a different cable station can show a different number for the same effort. Flag a session where the reps at the same load change by more than ~30% (**[convention]**; the planner rule is methodology section 8).
- At 7.5–10 kg, a 2.5 kg step is +25–33%. This is the main reason for the 8–15 range and rep-first progression.

## Jeff Nippard's take
- Nippard ranks the **face-away Bayesian cable curl S-tier and his favourite biceps exercise**: with the arm behind the torso the biceps gets a maximal stretch, and the cable keeps tension even through the range [N1].
- In his own 1-year program he does the Bayesian curl for **2 × 8–10** [N3] (the ranking video gives no rep prescription).
- **Cross-check:** research partly supports the stretched position. In 19 young women doing preacher curls, training the initial (elbow-extended) range gave more biceps growth at the distal site (70% of humerus length) and more full-range 1RM gain than the final range; growth at mid-arm and summed growth were similar [S5]. No study tests the Bayesian curl itself, whose extra stretch comes from shoulder extension. His general rule is 1–2 RIR, last set to failure on low-risk exercises [N2]. This card uses 2 RIR (last set 1) because of the climbing load.

## Sources
- [S1] Schoenfeld BJ et al. (2021). Re-examination of the repetition continuum. *Sports* 9(2):32. https://doaj.org/article/6d51b905504d46f0873bb43d5d84bf21
- [S2] Refalo MC et al. (2023). Proximity-to-failure and hypertrophy: systematic review and meta-analysis. *Sports Med* 53(3):649–665. https://openrepository.aut.ac.nz/items/78679612-6ff4-4d00-95d1-7920d072a760/full
- [S3] Plotkin D et al. (2022). Progressive overload without progressing load? *PeerJ* 10:e14142. https://peerj.com/articles/14142
- [S5] Pedrosa GF, Simões MG, Figueiredo MOC, Lacerda LT, Schoenfeld BJ, Lima FV, Chagas MH, Diniz RCR (2023). Training in the initial range of motion promotes greater muscle adaptations than at final in the arm curl. Peer-reviewed, open access (journal not shown on the DOAJ record). https://doaj.org/article/824ca148bd994cfeb0d59b21d834e8ee
- [N1] Jeff Nippard, "Best and worst biceps exercises" (summary): https://fitnessvolt.com/jeff-nippard-ranks-best-and-worst-bicep-exercises/ (video: https://www.youtube.com/watch?v=GNO4OtYoCYk)
- [N4] Jeff Nippard, "The Best And Worst Biceps Exercises" (2024-10-19), video https://www.youtube.com/watch?v=GNO4OtYoCYk, transcript https://rosetta.to/u/jeffnippard/the-best-and-worst-biceps-exercises (primary; auto-captions): S tier, cable at hand height, 1–2 steps forward, one arm at a time is fine; no rep prescription.
- [N2] Jeff Nippard, how hard to train (Fitness Volt summary of his newsletter / Instagram post https://www.instagram.com/p/C5L5TPtu3CA/): https://fitnessvolt.com/jeff-nippard-how-hard-should-you-train/
- [N3] Jeff Nippard, 1-year transformation workout (Fitness Volt summary): https://fitnessvolt.com/jeff-nippard-workout-blueprint-1-year-to-transform-his-physique/
- Project methodology: [`../methodology.md`](../methodology.md)

## Source audit (2026-10-25)
Every claim was checked against the linked page (WebFetch).

| Claim | Verdict | Change |
|---|---|---|
| Arm behind torso = maximal stretch; S tier, his favourite biceps exercise [N1] | supported | – |
| Stance, weaker arm first, tempo | convention | Tagged |
| Initial-range training → more distal growth and full-range strength [S5] | corrected | Added limits: preacher curl, 19 women, distal site only, summed growth similar; no Bayesian-curl study |
| 8–15 range, min 8, max 15 | convention | Tagged; tied to the methodology relative-jump rule |
| Wide loading zones [S1] | supported | – |
| "Failure gives little extra growth" [S2] | corrected | Now "trivial advantage (ES 0.19)"; RIR 2 tagged as trade-off |
| "He gives no rep prescription" | corrected | His 1-year program uses Bayesian curl 2 × 8–10 [N3] (added) |
| Rep progression ≈ load progression [S3] | supported | – |
| Stall / climbing no-stall / climber's-elbow rule | convention | Tagged; climber's-elbow link marked unsourced |
| "10 × 10, 10 × 6/8 every time" | corrected | Latest session was 10 × 8, 10 × 8; listed per session (his data) |
| History: 4 sessions, flat at 10 kg, best 7.5 × 12 | supported (from his data) | – |

## Review 2026-10-28
Second, deeper pass (B#5, after three pulling exercises; climbing Mon + Fri loads biceps and forearms).

| Item | Finding | Change |
|---|---|---|
| S tier, stretch rationale (was via Fitness Volt) | Confirmed in the primary transcript [N4] | Source upgraded |
| Setup (cable height, steps forward, single arm) | Now from Nippard [N4]; staggered stance, weaker arm first and 2 s tempo still unsourced | Partly sourced; rest stays **[convention]** (common cues, no source sets them) |
| 8–15 range, RIR 2 | Nippard gives no reps in the ranking; his 1-year program 2 × 8–10 [N3] (secondary). Wide range needed for the 2.5 kg step (25% of 10 kg, methodology §4) | No change |
| Rest 1:30 alternating arms (PD-006) | Each arm rests while the other works (~3 min per arm) | No change |
| Climbing load | Monday climbing is ~24 h after; RIR 2 and only 3 sets keep it moderate | No change |
| 2026-11-01 target 3 × 12 @ 7.5 kg per arm | He did 7.5 × 12 after two 10 kg sets (09-13) and 10 × 10 several times; 3 × 12 at RIR 2 is realistic | **No change** |
