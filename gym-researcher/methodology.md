# Progression methodology

- last updated: 2026-10-31
- scope: the default rules behind every card in `exercises/` and every goal in `goals/`.
  A card may override a default, but it must say so and give its reason.
- status: authoritative for the planner, Claude with `plan-next-workout` (R-01, R-02, R-08, R-10, R-11, R-15, R-18)

Each rule below is marked as either **[evidence]**, backed by the linked research, or **[convention]**,
a project choice that turns the evidence into a deterministic rule the planner can apply. The research gives
ranges; the planner needs exact numbers. The conventions are where we picked them.

---

## 1. Definitions

| Term | Meaning in this project |
|---|---|
| Working set | A set counted by the plan (the plan's fixed set count, R-15). Warm-up sets are not working sets. |
| Warm-up set | A lighter set before the working sets. Hevy can log `set_type = warmup`. **So far Mateusz logs every set as `normal`**, so the planner must infer working sets (section 9). |
| RIR | Reps in reserve: how many more reps were possible with good form. RIR 0 = failure. RPE ≈ 10 − RIR ([Zourdos 2016](https://openrepository.aut.ac.nz/items/efef3b25-6701-4fb5-bb82-55fcd2a26027/full)). |
| Exposure | One session in which the exercise was trained with working sets. This includes off-plan sessions. |
| e1RM | Estimated 1RM, from the Epley formula `w × (1 + reps/30)` on sets of 10 reps or fewer. Prediction equations were more accurate with <10 reps to fatigue ([Mayhew 2008, JSCR 22(5):1570–1577](https://doi.org/10.1519/JSC.0b013e31817b02ad); bench press, 103 young women). Choosing Epley over other equations is a **[convention]** (common, simple; Mayhew does not single it out). It is used only for **trends and anomaly detection**, never as a target by itself. Sets taken short of failure under-estimate e1RM. |
| Performance | For a given load: total reps across the working sets. Across loads: compare e1RM of the best working set. |

## 2. Rep ranges: compounds vs. isolations

**[evidence]**
- Strength gains: heavy (≤8RM) and moderate (9–15RM) loads both beat light (>15RM) loads. Heavy was slightly better than moderate,
  but not significantly (SMD 0.26–0.28, p = .068). All sets were to failure ([Lopez 2021, network meta-analysis, MSSE](https://jyx.jyu.fi/handle/123456789/75929)).
- Hypertrophy was load-independent across those ranges when sets went to failure (same source).
- Progressing by reps and progressing by load gave similar hypertrophy and strength in trained lifters over 8 weeks ([Plotkin 2022](https://peerj.com/articles/14142)).
  The study tested lower-body exercises only (squat, leg extension, calf raises, 8–12 reps). Either one counts as progressive overload.

**[convention] Default ranges** (a card overrides these with exercise-specific reasons):

| Exercise class | Examples in the plan | Default rep range | Max reps before adding weight | Target RIR |
|---|---|---|---|---|
| Heavy barbell compound, strength priority | Bench Press (Barbell) | 5–7 (card decides) | top of range on **all** sets | 1–2, never failure |
| Other free-weight / bodyweight compounds | Incline Bench, Weighted Dips, Weighted Pull-ups | 6–10 | top of range on all sets | 1–2 |
| Machine / cable compounds | Iso-Lateral Row, Lat Pulldown, Leg Press | 8–12 | top of range on all sets | 1 (last set 0–1) |
| Isolations (machine/cable) | Chest Fly, Lateral Raise, Pushdowns, Curls, Rear Kick | 10–15 | top of range on all sets | 0–1 (last set may reach 0) |
| Skill work | Explosive Pull Up (muscle-up prep) | quality-limited | stop when speed drops | ≥2, never grind |

Why this split:
- Heavy barbell sets carry a technique and safety cost near failure, so they stay at RIR 1–2 (**[convention]**, practical reasoning, no direct study).
  This costs little: strength gains were similar across a wide range of RIR ([Robinson 2024 meta-regressions, Sports Med 54(9):2209–2231](https://doi.org/10.1007/s40279-024-02069-2); preprint [here](https://sportrxiv.org/index.php/server/preprint/view/295)).
  RIR was estimated from protocols, not measured, and the authors call the analysis exploratory.
- Machine and cable isolations are stable and safe to push closer to failure (Nippard says this too, section 12). Hypertrophy improved as sets got closer to failure (same source).

## 3. Double progression: when to add reps vs. weight

**[evidence]** Double progression is valid overload ([Plotkin 2022](https://peerj.com/articles/14142)).
It is also Jeff Nippard's default rule: *"Add reps each week, once at the top of the rep range — add weight"*
([Nippard Min-Max program notes](https://www.boostcamp.app/users/XIZgUP-jeff-nippards-min-max-4xweek)).

**[convention] Algorithm** (per exercise, per exposure). `rep_range = [lo, hi]`, `sets = N`.

1. **Add weight** when **every** working set reached `hi` at the target RIR (or easier). The next load is
   `current + increment_kg`, rounded per section 4. The target for the next exposure is `lo`–`lo+1` reps on every set.
2. **Add reps** in every other case: keep the load and aim for total reps > last exposure's total reps.
   Add +1 rep to the earliest set(s) that are below `hi`. Do not chase more than +2 total reps per exposure.
3. **Hold** when total reps fell but every set is still ≥ `lo`: same load, same targets (a bad day, section 7).
4. **Reduce** when any of the first `N−1` sets falls below `lo` on two exposures in a row at the same load:
   load −5%, rounded down.
5. After a weight increase, a drop of 1–2 reps per set is expected and is **not** a regression.

Card override (2026-10-31): `barbell-bench-press` gates the +2 cap in step 2 by logged RIR (+4 at RIR ≥3, +1 at RIR 0; **[convention]**).
Other cards keep the +2 default until RPE is logged.

## 4. Increments and rounding

**[convention]** (open question Q-05: which plates and steps are available.)
- Barbell: smallest standard step **2.5 kg** (a 1.25 kg plate per side). With 0.5 / 0.625 kg microplates,
  **1.0–1.25 kg** steps are possible. The card says which to prefer.
- Machines and cables: the step of that machine's stack (from history, e.g. cable steps of 1.25–2.5 kg; plate-loaded machines 2.5 kg).
  Steps differ between gyms, so they are stored per machine (section 8).
- **Relative-jump rule:** if the smallest step is more than ~5% of the current load (typical for isolations,
  e.g. +2.5 kg on a 10 kg cable), extend the range by +2–4 reps above `hi` before jumping, so the new load still lands inside the range.
- Rounding: always **round down** to the nearest achievable load. Never round up past the computed target.
- **[evidence]** Small increments: on bench, 0.22–0.44 kg steps were "as effective" as ≥1.1 kg steps over 8 weeks and allowed ~4× more frequent load increases
  ([Hostler 2001, JSCR 15(1):86–91](https://paulogentil.com/pdf/H8.pdf); short-term-trained college students, 9–10 per group). Supports, but does not prove better, microplates.

## 5. RIR targets and accuracy

**[evidence]**
- Lifters under-predict the reps they have left by about **1 rep** on average (0.95, 95% CI 0.17–1.73, very high heterogeneity).
  Accuracy is slightly better near failure and on sets of ≤12 reps
  ([Halperin 2022 meta-analysis, Sports Med](https://doi.org/10.1007/s40279-021-01559-x), preprint [here](https://sportrxiv.org/index.php/server/preprint/view/67);
  [Stronger By Science summary](https://www.strongerbyscience.com/reps-in-reserve)).
- Load chosen by RPE/RIR and load chosen by %1RM gave no significant difference in strength or muscle thickness over 8 weeks in 21 trained men
  (Helms 2018, summarised in the same SBS article). Primary: bench 1RM +10.70 kg (RPE) vs +9.64 kg (%1RM), ES 0.28 ± 0.73 (90% CL);
  squat +17.05 vs +13.91 kg; squat then bench 3×/week, daily undulating ([Helms 2018, Front Physiol](https://www.frontiersin.org/articles/10.3389/fphys.2018.00247/text)).
- RIR-based load selection beat fixed %1RM loading for front and back squat 1RM over 12 weeks (back squat +10.8% vs +7.1%, p = 0.006; 31 trained men, 2×/week;
  bench not tested) ([Graham & Cleather 2021, JSCR 35(9):2451–2456](https://research.stmarys.ac.uk/3067/3/Graham-Cleather-Autoregulation-Repetitions-in-Reserve.pdf)).
- APRE beat linear periodization for bench and squat 1RM over 6 weeks in 23 college football players
  ([Mann 2010, JSCR 24(7):1718–1723](https://read.qxmd.com/read/20543732/the-effect-of-autoregulatory-progressive-resistance-exercise-vs-linear-periodization-on-strength-improvement-in-college-athletes)).
- Pooled: autoregulated vs standardized load, 1RM MD 2.07 kg (95% CI −0.32 to 4.46, p = 0.09), "similar improvements"; no difference for bench or squat analysed separately
  ([Hickmott 2022 meta-analysis, Sports Med Open](https://link.springer.com/article/10.1186/s40798-021-00404-9)).
  So autoregulation gives at most a small edge; it is used here to size progression steps when RPE is logged, not as the main method.

**[convention]**
- RPE/RIR is empty in Mateusz's Hevy export (Q-04), so the planner infers effort from reps.
  A set that ends below the previous exposure's reps at the same load is treated as RIR ≈ 0.
- When Mateusz logs RPE in Hevy, `rir = 10 − rpe` overrides the inference.
- Nippard's practical cut-off is a good tie-breaker: *"stop one rep shy of ugly"* ([same program notes](https://www.boostcamp.app/users/XIZgUP-jeff-nippards-min-max-4xweek)).

## 6. Stall detection and response

**[convention]** (the research does not define a "stall"; this is our rule.)
- **Stall** = `stall_sessions` consecutive exposures (default **3**) with neither a load increase nor more total reps
  than the best exposure at the current load. Exposures excluded under sections 7–8 do not count.
- **Response ladder:**
  1. First stall: **reset**. Load −10% (rounded down), then double progression again. The expectation that this passes the old best within
     about 3–5 exposures is a **[convention]** (a planning assumption, not a measured result). The checkpoint rule in each card tests it.
  2. Second stall at the same load within 12 weeks: the card's `on_stall` alternative applies (e.g. change the rep range or set structure),
     plus a note to Mateusz suggesting a volume or frequency change. The plan itself is fixed by Mateusz (R-15), so the planner only suggests.
- Before calling a stall, check for gaps (section 7) and concurrent-activity fatigue (section 10). Neither is a true stall.

## 7. Deloads, bad days and gaps

**[evidence]**
- Deload = "a period of reduced training stress designed to mitigate physiological and psychological fatigue"
  ([Bell 2023, international Delphi consensus](https://shura.shu.ac.uk/32417/)).
- A full week **off** (week 5 of a 9-week block) gave slightly worse strength gains than continuous training (squat 1RM, isometric knee extension;
  probability favouring continuous training 0.85–0.92, credible intervals overlapping zero) and similar hypertrophy
  ([Coleman 2024, PeerJ](https://peerj.com/articles/16777)). So a deload should reduce stress, not stop training (inference; reduced-load deloads were not tested).
- Maximal strength is mostly unaffected by up to 28 days without training; losses accelerate after that
  ([Bosquet 2013 meta-analysis, Scand J Med Sci Sports](https://doi.org/10.1111/sms.12047), as summarised by
  [Stronger By Science](https://www.strongerbyscience.com/detraining/)).

**[convention]**
- **Deload week** (reactive, not scheduled): working sets halved (rounded up), load −10%, RIR 3–4, normal exercise selection.
  Triggered when ≥2 plan exercises stall in the same 2-week window, or when Mateusz reports accumulated fatigue.
  Mateusz trains most lifts 1×/week (bench 2×/week since PD-004, with only one heavy day), so routine scheduled deloads are not needed.
  The numbers (½ sets, −10%, RIR 3–4) are **[convention]**: the Delphi consensus (Bell 2023) defines a deload but gives no exact doses.
- **Bad day** (one exposure clearly below trend with no other cause): hold the load, but the target is still last result + reps (PD-018). A single bad day never triggers a stall or a reduction by itself.
- **Gaps** since the last exposure of that exercise:
  - < 14 days: normal progression.
  - 14–27 days: ~~repeat the last load~~ normal progression (PD-018: every target must beat the last result). A result below `lo` here does not count toward a stall.
  - ≥ 28 days: start at −10% and rebuild.
  - The 28-day cut-off follows Bosquet 2013. The 14-day step and the −10% size are **[convention]** (cautious, since
    a gap usually also means missed sessions of the other lifts and the sports).

## 8. Anomalous sessions (different gym / machine) — R-10, R-11

**[convention]** (detection details are open in Q-03.)
- **Detection:** compare the exposure's best-set e1RM with the median of the last 5 non-anomalous exposures.
  A deviation **> 15%** in either direction flags the exposure as an anomaly.
- **Strong anomaly signals:**
  - an exercise-note mentioning another gym (e.g. Mateusz's Apr 2026 note *"Skala KTW fabryka formy (nie wiem ile kg)"*,
    meaning "KTW Fabryka Formy scale, I don't know how many kg");
  - a machine load that jumps by a factor (Chest Fly 15–27.5 kg vs. the usual 55–87.5 kg, from his data);
  - non-standard barbell loads (e.g. 64 or 67 kg). A 20 kg bar with standard plate pairs (smallest 1.25 kg) only makes multiples of 2.5 kg,
    and 0.625 kg microplates only multiples of 1.25 kg. 64 and 67 kg need 1 kg or 0.5 kg plates, or a bar that is not 20 kg.
- **Handling:** an anomalous exposure is kept in the data and mentioned in the plan. It is **excluded** from progression decisions,
  stall counting and anomaly baselines. The next target is computed from the last normal exposure.
- **Equipment risk by type:** a barbell (20 kg bar, calibrated plates) transfers across gyms. Machines and cables do **not**:
  different leverage and stack scales. For machines, keep a per-location baseline once locations are known (Q-03).
- Off-plan sessions (trainer sessions, "Szybki trening", "Evening workout"): count as normal exposures when the exercise
  and its working-set structure match. Otherwise treat as anomalies (Q-08 stays open).

## 9. Inferring working sets from Hevy data

**[convention]** Until warm-ups are logged as `warmup`:
1. Drop sets below 50% of the session's heaviest load for that exercise (bar-only and empty warm-ups).
2. Of the rest, the **N heaviest sets** (N = plan sets) are the working sets. Ties go to the later set.
3. Recommend that Mateusz logs warm-ups with Hevy's warm-up set type. That makes this inference unnecessary.

## 10. Concurrent activity (R-18): football, bouldering, rope climbing

Mateusz plays football 1×/week (Tuesday), boulders 1×/week and does rope climbing 1×/week (Monday and Friday), on top of the 2 gym sessions (Wednesday, Sunday).

**[evidence]**
- Concurrent aerobic and strength training **did not** compromise hypertrophy (SMD −0.01) or maximal strength (SMD −0.06). It reduced
  explosive-strength gains (SMD −0.28), more so when both were done in the same session. With sessions separated by ≥3 h the attenuation was not significant
  ([Schumann 2022 meta-analysis, Sports Med](https://sportrxiv.org/index.php/server/preprint/view/37)).
- An older meta-analysis found that running, but not cycling, reduced hypertrophy and strength gains, and interference grew with endurance frequency and duration
  ([Wilson 2012, JSCR 26(8):2293–2307](https://doi.org/10.1519/JSC.0b013e31823a3e2d)). Football is intermittent running, so we expect its interference to be mostly with the
  **lower body** (**[convention]**, inference: neither meta-analysis studied football or upper-body outcomes separately).

**[convention]**
- **Muscle overlap decides local fatigue:**
  - Bouldering and rope climbing load the lats, biceps, forearms/grip and rear shoulders. That is the same pattern as Pull Up, Row, Lat Pulldown and curls.
  - Football loads the legs and glutes.
  - **Pressing muscles (pecs, front delts, triceps) are mostly spared**, so bench and dip targets are not reduced because of these sports.
- Count each climbing session as roughly **2–3 indirect sets** of vertical pulling when reading pulling volume. It is real stimulus, not noise.
  The number is a rough estimate with no study behind it; it is used only for reading volume, never for load targets.
- **Systemic fatigue still matters:** sleep, total weekly load, and sessions on back-to-back days.
  If a gym session is within 24 h after football or climbing, flag the session as "possibly fatigued".
  A below-trend result there is treated as a bad day, not a stall (section 7).
- Explosive work (the muscle-up oriented Pull Up) is the quality most sensitive to interference (Schumann 2022).
  Do it fresh, at the start of a session and not right after a climbing day where possible.

## 11. Volume and frequency (context for goal docs)

**[evidence]**
- More weekly sets → more hypertrophy, with diminishing returns ([Schoenfeld 2017, J Sports Sci](https://doi.org/10.1080/02640414.2016.1210197): +0.37% per extra weekly set;
  [Pelland 2026, Sports Med 56(2):481–505](https://pubmed.ncbi.nlm.nih.gov/41343037/), 67 studies; preprint [here](https://sportrxiv.org/index.php/server/preprint/download/460/967/908)).
- Strength also has a graded dose-response to weekly sets ([Ralston 2017, Sports Med](https://doi.org/10.1007/s40279-017-0762-7); the high- vs low-volume difference on 1RM tests alone was marginal, p = 0.06).
  Returns diminish more strongly for strength than for hypertrophy, with a functional plateau (Pelland).
- **Frequency matters more for strength than for size.** In Pelland's model, frequency had a consistent effect only on strength, and its effect on hypertrophy was compatible with negligible.
  The preprint's model predicts **12.72% strength gain at 1 session/week vs. 17.32% at 2** (fractional frequency, control-adjusted), with sharply diminishing returns beyond 2.
  [Grgic 2018, Sports Med](https://doi.org/10.1007/s40279-018-0872-x) ([accepted manuscript](https://vuir.vu.edu.au/37695/)) found higher frequency helped strength
  for **multi-joint** (p < 0.001) and **upper-body** (p = 0.004) lifts, but **not when volume was equated** (p = 0.42). Its benefit seems to work largely through more weekly volume.
- For hypertrophy, higher frequency beat lower frequency in volume-equated studies (ES 0.49 vs 0.30), i.e. 2×/week beat 1×/week ([Schoenfeld 2016, Sports Med](https://pubmed.ncbi.nlm.nih.gov/27102172/)).
  (Pelland 2026, with more studies, found the frequency effect on size negligible; the newer, larger analysis takes priority.)
- Indirect sets (e.g. bench for triceps) are best counted as **half a set** (the "fractional" method had the strongest support in Pelland; the authors note it is a simplification).
- Longer rest (3 min vs 1 min) gave significantly more strength (bench and squat 1RM) and some hypertrophy (anterior thigh; triceps p = 0.06) in 21 trained men over 8 weeks, training 3 × 8–12RM
  ([Schoenfeld 2016, JSCR](https://pubmed.ncbi.nlm.nih.gov/26605807/); group numbers from the [Brookbush Institute review](https://brookbushinstitute.com/article/longer-interset-rest-periods-enhance-muscle-strength-hypertrophy-resistance-trained-men):
  3-min group bench 1RM 93.4 → 105.2 kg, +12.7%; squat +15.2% vs +7.6%). Heavy compounds therefore keep ≥2–3 min rest (**[convention]** extension to heavier, lower-rep work).

## 12. Jeff Nippard's general approach (Mateusz's preferred coach)

| Nippard says | Source | Research check |
|---|---|---|
| Double progression: add reps until the top of the range, then add weight | [Min-Max program notes](https://www.boostcamp.app/users/XIZgUP-jeff-nippards-min-max-4xweek) | Agrees ([Plotkin 2022](https://peerj.com/articles/14142)) |
| Hypertrophy: 2–3 sets on most exercises, first two sets at RIR 1–2, last set to failure | Video [How To Train For Pure Muscle Growth](https://www.youtube.com/watch?v=71op1DQ2gyo) (2023), via [BarBend summary](https://barbend.com/news/jeff-nippard-5-science-backed-tips-for-hypertrophy/) | Agrees for hypertrophy ([Robinson 2024](https://doi.org/10.1007/s40279-024-02069-2)). For strength, failure is not required. |
| Intermediates: most working sets at 1–2 RIR; final set to failure only on **low-risk** exercises (not squats/deadlifts) | [Fitness Volt summary, "how hard should you train"](https://fitnessvolt.com/jeff-nippard-how-hard-should-you-train/) (secondary) | Consistent with keeping barbell work at RIR ≥1 |
| "If in doubt, stop one rep shy of ugly"; last set ~1 rep shy of failure, intensity techniques only on the last set | [Min-Max program notes](https://www.boostcamp.app/users/XIZgUP-jeff-nippards-min-max-4xweek) | Consistent with keeping barbell work at RIR ≥1 |
| Strength programs: high-effort top sets, RPE + %1RM programming | [Powerbuilding System](https://jeffnippard.com/products/the-powerbuilding-system) (product page; it does not state per-lift frequency) | — |
| Bench-focused program: bench **3×/week** (block 1), **2×/week** (block 2) | [Bench Press Specialization](https://oldshop.jeffnippard.com/?p=5955) | Agrees on frequency for strength (Pelland, Grgic) |
| Progressive overload = more weight **or** more reps; "two for two" rule for adding weight | Video [Fundamentals ch. 1](https://rosetta.to/u/jeffnippard/training-basics-theory-chapter-1-the-fundamentals-series) (transcript, primary) | Agrees ([Plotkin 2022](https://peerj.com/articles/14142), lower body only) |
| Beginners: fixed rep count, add weight; not getting stronger every workout = intermediate | Video [The Smartest Way to Program for Powerlifting](https://rosetta.to/u/jeffnippard/the-smartest-way-to-program-for-powerlifting-science-explained?t=0) (transcript, primary) | No trial compares this with double progression in intermediates |
| Beginner programs: "a simple, linear progression" | [Fundamentals Hypertrophy Program](https://jeffnippard.com/products/fundamentals-hypertrophy-program) | Standard for novices; Mateusz is past this stage on bench |
| Machines and cables give less fatigue than free weights and are safer to take to failure | Same video, via [BarBend summary](https://barbend.com/news/jeff-nippard-5-science-backed-tips-for-hypertrophy/) | Practical; matches our RIR 0–1 default for isolations |

## 13. Default YAML values

Cards copy this block and change what the exercise needs:

```yaml
progression:
  method: double_progression
  rep_range: [8, 12]
  sets: 3
  target_rir: 1
  increment_kg: 2.5
  stall_sessions: 3
  on_stall: deload_10_percent
  plan_position: "X#n"
```

## 14. Warm-up

**[evidence]**
- Warming up helps more often than not and is rarely harmful: it improved performance in 79% of the criteria examined
  ([Fradkin 2010, meta-analysis, JSCR](https://pubmed.ncbi.nlm.nih.gov/19996770/)). For the upper body, high-load dynamic warm-ups
  are rated strong (Level 1) evidence for strength and power ([McCrary 2015, systematic review, BJSM](https://bjsm.bmj.com/content/49/14/935)),
  although only one included study tested it on the bench press, and that one found no strength or power benefit.
- **The specific (loaded) warm-up is what matters, and a heavier set matters most.** Before 3 × 6 @ 80% 1RM (Smith machine, 40 trained men), one set of
  6 @ 80% of the working load beat one set of 6 @ 40% (squat velocity, sets 2–3). For **bench**, the two-set protocol 6 @ 40% + 6 @ 80% of the working load was
  the best of the three (shorter time to peak velocity, more total work than 40% alone); a single 80% set was not shown to beat it
  ([Ribeiro 2020, IJERPH](https://www.mdpi.com/1660-4601/17/18/6882)). The same two sets raised
  first-set bench velocity compared with no warm-up (0.52 vs 0.47 m/s; [Ribeiro 2021, J Men's Health](https://www.jomh.org/articles/10.31083/jomh.2021.069)).
  One set of 5 @ 80% of 10RM gave more total volume than 15 @ 40% or 10 @ 60% (bench, incline leg press, lat pulldown; recreationally trained)
  (Viveiros 2024, J Bodyw Mov Ther, [abstract](https://www.sciencedirect.com/science/article/abs/pii/S1360859224004017); verified via the
  [SBS review](https://www.strongerbyscience.com/heavier-warm-ups/), the publisher page blocks automated access).
- **The benefit is small, and more sets add little.** At 10RM loads, 1 set (3–4 @ 75% of 10RM) and 2 sets (55% + 75%) were no
  better than no specific warm-up (Smith bench, leg press; [Enes/Schoenfeld 2025 preprint](https://sportrxiv.org/index.php/server/preprint/view/559)).
  A heavy single set (3 @ 90% 1RM) did not raise total multi-set squat volume over a usual light warm-up (8 @ 45%); only first-set volume was higher ([Souza 2024, PeerJ](https://peerj.com/articles/17347)).
  A 2026 scoping review found benefits mainly for 1RM, velocity at heavy loads, and reps at 70–75% 1RM
  ([Neves 2026](https://link.springer.com/article/10.1007/s42978-025-00361-9)).
  So heavy, low-rep work (bench 4 × 6 at ~80% e1RM) justifies a short specific warm-up. Moderate-load machine work hardly needs one.
- **General warm-up (cardio):** findings are inconsistent ([Ribeiro 2021 systematic review, Motricidade](https://revistas.rcaap.pt/motricidade/article/view/21143)).
  Adding cardio helped leg-press 1RM by >8% in one study ([Abad 2011, JSCR](https://journals.lww.com/nsca-jscr/fulltext/2011/08000/combination_of_general_and_specific_warm_ups.23.aspx); figure via StrengthLog, the journal page could not be read), not in others
  (squat, bench, curl, high pull; [StrengthLog review of the studies](https://www.strengthlog.com/warm-up-before-lifting/)). It is optional.
- **Stronger By Science:** use 1–2 sets and prioritise the heavier one, a lighter set at ~20–50% 1RM is optional, and the heavier set
  at ~50–85% 1RM matters most ([SBS, Heavier warm-ups, 2024](https://www.strongerbyscience.com/heavier-warm-ups/)).
- **Jeff Nippard** ([Min-Max program notes](https://www.boostcamp.app/users/XIZgUP-jeff-nippards-min-max-4xweek)): a general warm-up
  "can be as simple as 5 minutes of light cardio". Warm-up sets by % of **working** weight:
  1 set = ~60% × 6–10; 2 sets = ~50% × 6–10, ~70% × 4–6; 3 sets = ~45% × 6–10, ~65% × 4–6, ~85% × 3–4.
  Each program states the number of sets per exercise. The 1-set option is marked "unless loose and ready to lift", so 0 is allowed.

**[convention] Project protocol: ONE warm-up set per compound, the heavier one** (decided by Mateusz,
[PD-008](../docs/product/decisions/PD-008-single-warm-up-set.md); percentages of the **working** load, rounded to the nearest 2.5 kg; logged in Hevy as *warm-up*).
Why one heavy set is a reasonable default: when only one set is done, the heavier one beat the lighter one (Ribeiro 2020 squat; Viveiros 2024),
SBS ranks the heavier set as the priority, and the total benefit of extra warm-up sets is small (Enes 2025, Souza 2024).
Honest caveat: for the **bench** specifically, Ribeiro 2020's best protocol was the 2-set one (40% + 80%); a single 80% set was not tested
against it on bench in a way that showed it equal. The cost of dropping the light set is judged small (PD-008).

| Situation | Warm-up sets | Basis |
|---|---|---|
| General warm-up | Optional: ~5 min light cardio. On Sunday, the muscle-up technique block replaces it. | Nippard (Min-Max: 5–10 min, 5 min is fine); evidence mixed (Ribeiro 2021 review, StrengthLog) |
| **Heavy barbell compound** (Bench Press) | **1 set: ~75–80% × ~5**, then 2–3 min before the first working set. Wednesday (65 kg): **50 kg × 5**. Sunday (60 kg): **47.5 kg × 5**. | PD-008. Load from Ribeiro 2020 (80% of working load) and SBS (heavier set ~50–85% 1RM); 5 reps as in Viveiros 2024 (5 @ 80% of 10RM). Ribeiro used 6 reps; ~5 is **[convention]** to limit fatigue. |
| *Alternative, if the first working set feels poor or the shoulders are stiff* | 2 sets: ~50% × 6–8, then ~75–80% × 3–5 | Ribeiro 2020/2021 (40% + 80%, best for bench), Nippard's 2-set scheme (~50% × 6–10, ~70% × 4–6) |
| Later compound, **same muscles already warm** (Weighted Dips after bench) | **1 set** ~60–75% × ~5, or 0 if it feels ready | Nippard's 1-set option (~60% × 6–10, "unless loose and ready"); Enes 2025 (little benefit) |
| Compound, **muscles not yet trained** that session, moderate loads (machine rows, Leg Press) | **1 set** ~60–75% × ~5–8 | PD-008; Nippard's 1-set option; SBS "heavier set first priority" |
| Bodyweight-based compound (Weighted Pull-up) | **1 set: bodyweight × 3–5.** At +5–10 kg added and a typical adult bodyweight, bodyweight is roughly 85–95% of the working system load (his bodyweight is not in the CSV), so it plays the role of the heavy set. | PD-008; **[convention]**, nearest source: SBS/Ribeiro (one heavier set) |
| **Isolations** after compounds (fly, raises, curls, pushdowns, extensions) | **None.** Optional 1 light set (~50% × 10) only if that joint or muscle has not been used yet that session. | PD-008; Enes 2025 (no benefit at ~10RM loads); **[convention]** for the optional set |
| Skill / explosive work (Explosive Pull Up) | Covered by the technique block | Section 10 |

Why the old bench warm-up was cut: the previous **empty bar × 5–8 + 3 ramp sets** (12–14 reps) had no source. The research
tested 1–2 sets. The empty bar is optional only if the shoulders feel stiff **[convention]**.

## 15. Set structure (straight sets vs pyramids)

Terms: **straight sets** = the same load on every working set. **Ascending (crescent) pyramid** = load rises and reps fall
set to set (Mateusz's usual bench, e.g. 60/65/70/67 kg). **Reverse (decrescent) pyramid** = heaviest set first, then lighter.
**Top set + back-off sets** = one heavy set, then a few lighter sets at a fixed drop.

**[evidence]**
- **Pyramids are not better than straight sets.** In 32 trained men (6.4 ± 2.0 years of training), one leg did traditional sets
  (3–5 × 6–12 @ 75% 1RM) and the other a crescent pyramid (3–5 sets of 6–15 @ 65–85% 1RM) or drop sets, with **equal total training volume**,
  for 12 weeks. Quadriceps CSA (CP 7.5%, TRAD 7.6%), leg press 1RM (25.9% both) and leg extension 1RM (16.4% vs 16.6%) rose similarly
  ([Angleri 2017, Eur J Appl Physiol 117(2):359–369](https://doi.org/10.1007/s00421-016-3529-1); figures from the abstract as quoted in the
  [Science for Sport research alert](https://www.scienceforsport.com/wp-content/uploads/2017/07/Research-Alerts-Issue-5-February-17.pdf) and the
  [UFSCar repository](https://repositorio.ufscar.br/handle/20.500.14289/10131); PubMed and Springer block automated reading).
  Limits: leg press and leg extension only (no bench), within-subject design, volume equated.
- Same result in 25 older women, crossover: 3 × 8–12RM at a constant load vs 12/10/8RM ascending, 8 weeks each. Strength
  (chest press 12.4% vs 11.5%) and muscle mass (3.6% vs 2.4%) did not differ significantly
  ([Ribeiro 2017, JSCR 31(7):1888–1896](https://search.pedro.org.au/search-results/record-detail/50464)). Limit: older women only.
- Reviews agree: pyramids work, but no better than traditional sets
  ([Stronger By Science, *Does pyramid training actually work?*, 2024](https://www.strongerbyscience.com/?p=61312), summarising Cardozo et al.'s review of 15 studies;
  [Cattan 2021, Encyclopedia](https://www.mdpi.com/2673-8392/1/2/35)). Most studies tested ascending pyramids; reverse pyramids are rarely studied.
  Cattan notes that in an ascending pyramid "the first sets appear to be warm-up sets because they are not conducted to fatigue".
- **Why this matters for Mateusz's ramp:** hypertrophy increases as sets are taken closer to failure, while strength gains were similar across
  a wide range of RIR ([Robinson 2024](https://doi.org/10.1007/s40279-024-02069-2); RIR was estimated from study descriptions). Training to
  set failure gave only a trivial hypertrophy edge over non-failure (ES 0.19), suggesting a non-linear relationship
  ([Refalo 2023, Sports Med 53(3):649–665](https://doi.org/10.1007/s40279-022-01784-y)). So stopping 1–2 reps short is fine, but the light
  early sets of a ramp, if far from failure, give less hypertrophy stimulus than the same set count at RIR 1–2. How much less is not
  quantified for sets at RIR 4+; that reading is an inference **[convention]**, not a measured number.
- **Jeff Nippard uses both structures.** His Powerbuilding System "uses high effort top sets to drive maximum strength"
  ([product page](https://jeffnippard.com/products/the-powerbuilding-system)); a user-uploaded copy shows week-1 bench as 1 × 3 @ 83% then
  2 × 10 @ 67.5% ([Boostcamp, user upload](https://www.boostcamp.app/users/vqyooY-jeff-nippard-powerbuilding-system-10), secondary). In his
  [2023 leg-day video](https://www.youtube.com/watch?v=H6mRkx1x77k) the squat is a top set of 2–4 @ ~85–90% 1RM at RPE 8–9, then 2 × 5 paused back-off sets at ~75% of the top-set load
  ([Fitness Volt summary](https://fitnessvolt.com/jeff-nippard-leg-day-workout/), secondary). His hypertrophy programs (Min-Max) list the same rep range on every set of an exercise,
  close to straight sets, but the load per set is not stated ([Min-Max notes](https://www.boostcamp.app/users/XIZgUP-jeff-nippards-min-max-4xweek)).
  None of the Nippard material checked here programs an ascending ramp of working sets (warm-ups aside).

**[convention] Project default: straight sets.** Reasons:
1. **Clear double-progression trigger** (section 3): "every working set reached `hi` at one load" is only defined when the load is the same.
   With a ramp, it is unclear which set's reps should move the weight.
2. **Every set counts.** All working sets sit at the target RIR (1–2 on barbell work), so none is a disguised warm-up. The specific warm-up
   (section 14) does the ramping job.
3. **Comparable exposures.** Total reps at one load is a clean performance number (section 1) for stall and anomaly detection.
4. The evidence says nothing is lost: pyramids were equal, not better (Angleri 2017, Ribeiro 2017).

**[convention] Equally valid alternative: top set + back-off sets** (for a strength-focused compound such as the bench, if Mateusz prefers
a heavy set). One top set at RIR 1–2 in the low end of the range, then 2–3 back-off sets at a fixed drop (about 10–15% lighter, our choice
within the 67.5/83 ≈ 81% and 75% examples above) for more reps. Progression runs on the **top set** (double progression); back-off loads follow it.
It is a valid choice because the top set gives heavy practice and every back-off set is still near failure. What is **not** recommended:
a ramp whose first sets are far from failure counted as working sets.

**Verdict:** Yes, straight sets are fine and are the project default; pyramids are not better (equal at best), and a top set + back-off sets is the only alternative worth switching to.

### 15.1 Rep targets across straight sets (2026-11-04)
Question from Mateusz: equal reps on every set (e.g. 9, 9, 9) or +1 rep on the last set (e.g. 10, 10, 8)?
- No study compares these two target styles directly.
- What matters is effort per set: hypertrophy rises as sets get closer to failure ([Robinson 2024](https://doi.org/10.1007/s40279-024-02069-2)),
  and stopping 1–2 reps short gives almost the same result ([Refalo 2023](https://doi.org/10.1007/s40279-022-01784-y)). Adding reps is valid overload ([Plotkin 2022](https://peerj.com/articles/14142)).
- Nippard: on machines/cables, first sets at RIR 1–2, last set to failure (section 12).
- **Project rule for isolations:** sets before the last at RIR 1–2, last set to failure; at a fixed load the last set naturally has fewer reps,
  so its target is only a guide (last result +1, **[convention]**). Equal-rep targets are not used, because they would make early sets too easy.


## Sources

Research:
- Lopez P. et al. 2021, *Resistance Training Load Effects on Muscle Hypertrophy and Strength Gain: network meta-analysis*, MSSE. https://jyx.jyu.fi/handle/123456789/75929
- Plotkin D. et al. 2022, *Progressive overload without progressing load?*, PeerJ. https://peerj.com/articles/14142
- Helms E. R. et al. 2018, *RPE vs. percentage 1RM loading in periodized programs matched for sets and repetitions*, Front Physiol 9:247. https://www.frontiersin.org/articles/10.3389/fphys.2018.00247/text
- Graham T., Cleather D. J. 2021, *Autoregulation by "repetitions in reserve" leads to greater improvements in strength over a 12-week training program than fixed loading*, JSCR 35(9):2451–2456. https://research.stmarys.ac.uk/3067/3/Graham-Cleather-Autoregulation-Repetitions-in-Reserve.pdf
- Hickmott L. M. et al. 2022, *The effect of load and volume autoregulation on muscular strength and hypertrophy*, Sports Med Open. https://link.springer.com/article/10.1186/s40798-021-00404-9
- Mann J. B. et al. 2010, *The effect of APRE vs. linear periodization on strength improvement in college athletes*, JSCR 24(7):1718–1723. https://doi.org/10.1519/JSC.0b013e3181def4a6
- Hostler D. et al. 2001, *The effectiveness of 0.5-lb increments in progressive resistance exercise*, JSCR 15(1):86–91. https://paulogentil.com/pdf/H8.pdf
- Robinson Z. P. et al. 2024, *Exploring the dose-response relationship between estimated RT proximity to failure, strength gain, and muscle hypertrophy: a series of meta-regressions*, Sports Med 54(9):2209–2231. https://doi.org/10.1007/s40279-024-02069-2 (preprint: https://sportrxiv.org/index.php/server/preprint/view/295)
- Halperin I. et al. 2022, *Accuracy in predicting repetitions to task failure in resistance exercise: a scoping review and exploratory meta-analysis*, Sports Med. https://doi.org/10.1007/s40279-021-01559-x (preprint: https://sportrxiv.org/index.php/server/preprint/view/67)
- Zourdos M. C. et al. 2016, *Novel RT-specific RPE scale measuring RIR*, JSCR. https://openrepository.aut.ac.nz/items/efef3b25-6701-4fb5-bb82-55fcd2a26027/full
- Mayhew J. L. et al. 2008, *Accuracy of prediction equations for determining 1RM bench press in women before and after resistance training*, JSCR 22(5):1570–1577. https://doi.org/10.1519/JSC.0b013e31817b02ad (PubMed 18714230)
- Bell L. et al. 2023, *Integrating deloading … Delphi consensus*, Sports Med Open. https://shura.shu.ac.uk/32417/
- Coleman M. et al. 2024, *Gaining more from doing less? One-week deload*, PeerJ. https://peerj.com/articles/16777
- Bosquet L. et al. 2013, *Effect of training cessation on muscular performance: a meta-analysis*, Scand J Med Sci Sports 23(3). https://doi.org/10.1111/sms.12047 ; summarised by Stronger By Science: https://www.strongerbyscience.com/detraining/
- Schumann M. et al. 2022, *Compatibility of concurrent aerobic and strength training*, Sports Med. https://sportrxiv.org/index.php/server/preprint/view/37
- Wilson J. M. et al. 2012, *Concurrent training: a meta-analysis examining interference of aerobic and resistance exercises*, JSCR 26(8):2293–2307. https://doi.org/10.1519/JSC.0b013e31823a3e2d
- Schoenfeld B. J. et al. 2017, *Dose-response relationship between weekly RT volume and increases in muscle mass*, J Sports Sci 35(11):1073–1082. https://doi.org/10.1080/02640414.2016.1210197
- Ralston G. W. et al. 2017, *The effect of weekly set volume on strength gain: a meta-analysis*, Sports Med 47(12):2585–2601. https://doi.org/10.1007/s40279-017-0762-7
- Pelland J. C. et al. 2026, *The resistance training dose response: meta-regressions exploring the effects of weekly volume and frequency on muscle hypertrophy and strength gains*, Sports Med 56(2):481–505. https://pubmed.ncbi.nlm.nih.gov/41343037/ (record: https://sponet.de/sponet/Record/4097139?lng=en) (preprint: https://sportrxiv.org/index.php/server/preprint/download/460/967/908)
- Grgic J. et al. 2018, *Effect of RT frequency on gains in muscular strength: a systematic review and meta-analysis*, Sports Med 48(5):1207–1220. https://doi.org/10.1007/s40279-018-0872-x (accepted manuscript: https://vuir.vu.edu.au/37695/)
- Schoenfeld B. J. et al. 2016, *Effects of RT frequency on hypertrophy*, Sports Med. https://pubmed.ncbi.nlm.nih.gov/27102172/
- Schoenfeld B. J. et al. 2016, *Longer interset rest periods enhance muscle strength and hypertrophy in resistance-trained men*, JSCR. https://pubmed.ncbi.nlm.nih.gov/26605807/ ; group percentages from the Brookbush Institute review: https://brookbushinstitute.com/article/longer-interset-rest-periods-enhance-muscle-strength-hypertrophy-resistance-trained-men
- Fradkin A. J. et al. 2010, *Effects of warming-up on physical performance: a systematic review with meta-analysis*, JSCR 24(1):140–148. https://pubmed.ncbi.nlm.nih.gov/19996770/
- McCrary J. M. et al. 2015, *A systematic review of the effects of upper body warm-up on performance and injury*, BJSM 49(14):935. https://bjsm.bmj.com/content/49/14/935
- Ribeiro B. et al. 2020, *The Role of Specific Warm-up during Bench Press and Squat Exercises: A Novel Approach*, IJERPH 17(18):6882. https://www.mdpi.com/1660-4601/17/18/6882
- Ribeiro B. et al. 2021, *Specific warm-up enhances movement velocity during bench press and squat resistance training*, J Men's Health 17(4):226–233. https://www.jomh.org/articles/10.31083/jomh.2021.069
- Ribeiro B. et al. 2021, *The effect of warm-up in resistance training and strength performance: a systematic review*, Motricidade 17(1):87–94. https://revistas.rcaap.pt/motricidade/article/view/21143
- Viveiros et al. 2024, *High-load and low-volume warm-up increases performance in a resistance training session*, J Bodyw Mov Ther (abstract page blocks automated reading; protocol verified via SBS). https://www.sciencedirect.com/science/article/abs/pii/S1360859224004017
- Souza et al. 2024, *Effect of warm-up protocols using lower and higher loads on multiple-set back squat volume-load*, PeerJ 12:e17347. https://peerj.com/articles/17347
- Enes A., …, Schoenfeld B. J. 2025, *Warming up to improved performance? Effects of different specific warm-up protocols…* (preprint, not peer-reviewed). https://sportrxiv.org/index.php/server/preprint/view/559
- Neves P. P. et al. 2026, *Acute Effects of Resistance Training Warm-Up and Re-Warm-Up on Dynamic Strength Performance: A Scoping Review*, J Sci Sport Exerc. https://link.springer.com/article/10.1007/s42978-025-00361-9
- Abad C. C. C. et al. 2011, *Combination of general and specific warm-ups improves leg-press 1RM*, JSCR. https://journals.lww.com/nsca-jscr/fulltext/2011/08000/combination_of_general_and_specific_warm_ups.23.aspx
- Angleri V., Ugrinowitsch C., Libardi C. A. 2017, *Crescent pyramid and drop-set systems do not promote greater strength gains, muscle hypertrophy, and changes on muscle architecture compared with traditional resistance training in well-trained men*, Eur J Appl Physiol 117(2):359–369. https://doi.org/10.1007/s00421-016-3529-1 (abstract: https://repositorio.ufscar.br/handle/20.500.14289/10131 ; figures quoted in https://www.scienceforsport.com/wp-content/uploads/2017/07/Research-Alerts-Issue-5-February-17.pdf)
- Ribeiro A. S., Schoenfeld B. J. et al. 2017, *Effects of traditional and pyramidal resistance training systems on muscular strength, muscle mass, and hormonal responses in older women: a randomized crossover trial*, JSCR 31(7):1888–1896. https://doi.org/10.1519/JSC.0000000000001653 (PEDro record: https://search.pedro.org.au/search-results/record-detail/50464)
- Refalo M. C. et al. 2023, *Influence of resistance training proximity-to-failure on skeletal muscle hypertrophy: a systematic review with meta-analysis*, Sports Med 53(3):649–665. https://doi.org/10.1007/s40279-022-01784-y (accepted manuscript: https://openrepository.aut.ac.nz/items/78679612-6ff4-4d00-95d1-7920d072a760/full)
- Cattan G. H. 2021, *Pyramidal Systems in Resistance Training*, Encyclopedia 1(2):423–432 (encyclopedia entry, not a systematic review). https://doi.org/10.3390/encyclopedia1020035

Coaches:
- Stronger By Science, *Reps in reserve*. https://www.strongerbyscience.com/reps-in-reserve
- Stronger By Science (M. Wolf), *Heavier warm-ups are best, new study suggests*, 2024. https://www.strongerbyscience.com/heavier-warm-ups/
- StrengthLog, *How to warm up before lifting* (summary of general-warm-up studies). https://www.strengthlog.com/warm-up-before-lifting/
- Jeff Nippard, Min-Max program notes: general warm-up and warm-up sets by % of working weight. https://www.boostcamp.app/users/XIZgUP-jeff-nippards-min-max-4xweek
- Jeff Nippard: Min-Max program (Boostcamp) https://www.boostcamp.app/users/XIZgUP-jeff-nippards-min-max-4xweek ;
  Powerbuilding System https://jeffnippard.com/products/the-powerbuilding-system ;
  Fundamentals https://jeffnippard.com/products/fundamentals-hypertrophy-program ;
  *How To Train For Pure Muscle Growth* (video, 2023) https://www.youtube.com/watch?v=71op1DQ2gyo , summary (BarBend) https://barbend.com/news/jeff-nippard-5-science-backed-tips-for-hypertrophy/ ;
  Bench Press Specialization https://oldshop.jeffnippard.com/?p=5955 ;
  how hard to train (Fitness Volt summary) https://fitnessvolt.com/jeff-nippard-how-hard-should-you-train/
- Stronger By Science (P. Androulakis-Korakakis), *Does pyramid training actually work?*, 2024 (summarises Cardozo et al.'s review). https://www.strongerbyscience.com/?p=61312
- Jeff Nippard, set structure: Powerbuilding System "high effort top sets" https://jeffnippard.com/products/the-powerbuilding-system ;
  Powerbuilding 1.0 week 1 (user upload, secondary) https://www.boostcamp.app/users/vqyooY-jeff-nippard-powerbuilding-system-10 ;
  *The Ultimate Science-Based Leg Day For Muscle Growth* (video, 2023) https://www.youtube.com/watch?v=H6mRkx1x77k , summary (Fitness Volt) https://fitnessvolt.com/jeff-nippard-leg-day-workout/

## Source audit (2026-10-25)

Every source below was opened (abstract, publisher/repository page, preprint, or a named summary when the primary page was blocked).
Verdicts: **supported** = the source says it; **corrected** = the claim was changed to match the source; **convention** = tagged as a project choice; **removed** = dropped.

| § | Claim checked | Verdict | What changed |
|---|---|---|---|
| 1 | RPE ≈ 10 − RIR (Zourdos 2016) | supported | — |
| 1 | Prediction equations accurate at ≤10 reps (Mayhew 2008) | corrected | Study was in women; "<10 reps to fatigue"; Epley choice tagged convention; DOI added |
| 2 | Heavy loads best for strength, moderate close behind (Lopez 2021) | corrected | Heavy vs moderate not significant (p = .068); all sets to failure |
| 2 | Hypertrophy similar across loads (Lopez 2021) | supported | — |
| 2 | Rep vs load progression similar (Plotkin 2022) | supported | Added: lower body only, 8–12 reps |
| 2 | Strength not tied to proximity to failure; hypertrophy is (Robinson 2024) | supported | Cited published Sports Med version; caveat that RIR was estimated |
| 2 | Barbell RIR 1–2 for safety | convention | Tagged |
| 3 | Nippard "Add reps each week… add weight" (Min-Max) | supported | Quote verified on Boostcamp program page |
| 3–4 | Algorithm, −5% reduce, +2 reps cap, increments, rounding, 5% relative-jump rule | convention | Already tagged |
| 5 | Under-predict by ~1 rep, better ≤12 reps (Halperin) | supported | Added CI, heterogeneity, Sports Med DOI |
| 5 | RIR vs %1RM similar (Helms 2018 via SBS) | supported | Made precise (no significant difference, 21 men, 8 wk) |
| 5 | "Stop one rep shy of ugly" (Min-Max) | supported | — |
| 6 | Reset −10% "usually passes old best within 3–5 exposures" | convention | Was an unsourced factual claim; now tagged as a planning assumption |
| 7 | Deload definition (Bell 2023) | supported | — |
| 7 | Week off → slightly worse strength, similar size (Coleman 2024) | supported | Added that the evidence was suggestive (CIs overlap zero) and that it was full cessation |
| 7 | Strength kept ~4 weeks (Bosquet 2013 via SBS) | supported | Wording "28 days"; primary DOI added |
| 7 | Deload doses; 14/28-day gap rules | convention | Tagged; noted bench is now 2×/week (PD-004) |
| 8 | 15% anomaly threshold; strong signals | convention | Fly range corrected to 15–27.5 kg (data); plate arithmetic for 64/67 kg made exact |
| 9 | Working-set inference | convention | — |
| 10 | No interference with size/max strength; explosive reduced; ≥3 h (Schumann 2022) | supported | Added SMDs; "≥3 h removed the effect" softened to "not significant" |
| 10 | Running not cycling, frequency/duration (Wilson 2012) | supported | DOI added |
| 10 | Football interferes mostly with lower body | convention | Was presented as evidence; now tagged inference |
| 10 | Climbing = 2–3 indirect sets; 24 h fatigue flag | convention | Tagged as estimate |
| 11 | Volume dose-response (Schoenfeld 2017, Pelland 2026) | supported | Pelland 2026 Sports Med 56(2):481–505 confirmed to exist |
| 11 | Strength dose-response (Ralston 2017) | supported | Added: 1RM-only difference marginal (p = 0.06) |
| 11 | Pelland 12.7% at 1×/wk vs 17.3% at 2× | supported | Verified in preprint text (12.72% / 17.32%) |
| 11 | Grgic: multi-joint, upper body, not when volume-equated | supported | Added p-values and the "works through volume" caveat |
| 11 | Hypertrophy 2× > 1× (ES 0.49 vs 0.30) | supported | Added that Pelland 2026 finds the frequency effect on size negligible |
| 11 | Indirect sets = ½ set (Pelland) | supported | — |
| 11 | 3 vs 1 min rest → more strength and size (Schoenfeld 2016) | supported | Added 8–12RM protocol, bench +12.7% (via Brookbush review); ≥2–3 min for heavy work tagged convention |
| 12 | Nippard: last set to failure "mostly machines/isolations" | corrected | Source says "last set to failure"; the low-risk-exercise limit comes from his "how hard" advice; primary video linked |
| 12 | Nippard Powerbuilding: main lifts 2–3×/week | corrected | The product page states no per-lift frequency; the 2–3× claim now rests on Bench Press Specialization (3×, then 2×) |
| 12 | Fundamentals = linear progression; machines safer to failure | supported | — |
| 14 | Fradkin 79%; McCrary Level 1 | supported | McCrary caveat made exact (only bench study found no benefit) |
| 14 | Ribeiro 2020 protocols and results | corrected | Added Smith machine; for bench the 2-set protocol was best (matters for PD-008) |
| 14 | Ribeiro 2021 velocity; Enes 2025; Souza 2024; Neves 2026; Ribeiro review; SBS; Nippard % scheme | supported | Small precision edits |
| 14 | Viveiros 2024; Abad 2011 | supported | Primary pages blocked; verified via SBS and StrengthLog summaries (marked) |
| 14 | Protocol | convention | Rewritten to PD-008 (one heavier set ~75–80% × ~5 default; 2-set option kept as an alternative); "~90%+ of system load" for pull-ups corrected to 85–95% estimate |
| 15 | Angleri 2017: crescent pyramid = traditional for CSA and 1RM, volume equated, trained men | supported | Abstract checked (repository + quoted figures); limits stated (legs only, within-subject) |
| 15 | Ribeiro 2017; SBS/Cardozo; Cattan 2021 | supported | Older women limit stated; Cattan marked as encyclopedia entry |
| 15 | Refalo 2023 trivial failure advantage; Robinson 2024 RIR vs size/strength | supported | Ramp-set "contributes less" tagged as inference |
| 15 | Nippard top set + back-off | supported | Primary product page says "top sets"; load numbers from secondary sources (marked) |
| 15 | Straight-set default; 10–15% back-off drop | convention | Tagged |
