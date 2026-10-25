# Progression methodology

- last updated: 2026-10-25
- scope: the default rules behind every card in `exercises/` and every goal in `goals/`.
  A card may override a default, but it must say so and give its reason.
- status: authoritative for the progression engine (R-01, R-02, R-08, R-10, R-11, R-15, R-18)

Each rule below is marked as either **[evidence]**, backed by the linked research, or **[convention]**,
a project choice that turns the evidence into a deterministic rule the app can run. The research gives
ranges; the app needs exact numbers. The conventions are where we picked them.

---

## 1. Definitions

| Term | Meaning in this project |
|---|---|
| Working set | A set counted by the plan (the plan's fixed set count, R-15). Warm-up sets are not working sets. |
| Warm-up set | A lighter set before the working sets. Hevy can log `set_type = warmup`. **So far Mateusz logs every set as `normal`**, so the engine must infer working sets (section 9). |
| RIR | Reps in reserve: how many more reps were possible with good form. RIR 0 = failure. RPE ≈ 10 − RIR ([Zourdos 2016](https://openrepository.aut.ac.nz/items/efef3b25-6701-4fb5-bb82-55fcd2a26027/full)). |
| Exposure | One session in which the exercise was trained with working sets. This includes off-plan sessions. |
| e1RM | Estimated 1RM, from the Epley formula `w × (1 + reps/30)` on sets of 10 reps or fewer. Prediction equations are most accurate at ≤10 reps to failure ([Mayhew 2008](https://pubmed.ncbi.nlm.nih.gov/18714230/)). It is used only for **trends and anomaly detection**, never as a target by itself. |
| Performance | For a given load: total reps across the working sets. Across loads: compare e1RM of the best working set. |

## 2. Rep ranges: compounds vs. isolations

**[evidence]**
- Strength (1RM) gains are largest with heavy loads (≤8RM). Moderate loads (9–15RM) are close behind. Light loads (>15RM) are clearly worse ([Lopez 2021, network meta-analysis](https://jyx.jyu.fi/handle/123456789/75929)).
- Hypertrophy is similar across a wide range of loads when sets are taken close to failure (same source).
- Progressing by reps and progressing by load gave similar hypertrophy and strength in trained lifters over 8 weeks ([Plotkin 2022](https://peerj.com/articles/14142)). Either one counts as progressive overload.

**[convention] Default ranges** (a card overrides these with exercise-specific reasons):

| Exercise class | Examples in the plan | Default rep range | Max reps before adding weight | Target RIR |
|---|---|---|---|---|
| Heavy barbell compound, strength priority | Bench Press (Barbell) | 5–7 (card decides) | top of range on **all** sets | 1–2, never failure |
| Other free-weight / bodyweight compounds | Incline Bench, Weighted Dips, Weighted Pull-ups | 6–10 | top of range on all sets | 1–2 |
| Machine / cable compounds | Iso-Lateral Row, Lat Pulldown, Leg Press | 8–12 | top of range on all sets | 1 (last set 0–1) |
| Isolations (machine/cable) | Chest Fly, Lateral Raise, Pushdowns, Curls, Rear Kick | 10–15 | top of range on all sets | 0–1 (last set may reach 0) |
| Skill work | Explosive Pull Up (muscle-up prep) | quality-limited | stop when speed drops | ≥2, never grind |

Why this split:
- Heavy barbell sets carry a technique and safety cost near failure, so they stay at RIR 1–2.
  Strength gains are not clearly tied to proximity to failure ([Robinson 2024 meta-regression](https://sportrxiv.org/index.php/server/preprint/view/295)).
- Machine and cable isolations are stable and safe to push closer to failure. Hypertrophy improves as sets get closer to failure (same source).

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

## 4. Increments and rounding

**[convention]** (open question Q-05: which plates and steps are available.)
- Barbell: smallest standard step **2.5 kg** (a 1.25 kg plate per side). With 0.5 / 0.625 kg microplates,
  **1.0–1.25 kg** steps are possible. The card says which to prefer.
- Machines and cables: the step of that machine's stack (from history, e.g. cable steps of 1.25–2.5 kg; plate-loaded machines 2.5 kg).
  Steps differ between gyms, so they are stored per machine (section 8).
- **Relative-jump rule:** if the smallest step is more than ~5% of the current load (typical for isolations,
  e.g. +2.5 kg on a 10 kg cable), extend the range by +2–4 reps above `hi` before jumping, so the new load still lands inside the range.
- Rounding: always **round down** to the nearest achievable load. Never round up past the computed target.

## 5. RIR targets and accuracy

**[evidence]**
- Lifters under-predict RIR by about **1 rep** on average, and are more accurate near failure and on sets of ≤12 reps
  ([Halperin 2022 meta-analysis](https://sportrxiv.org/index.php/server/preprint/view/67);
  [Stronger By Science summary](https://www.strongerbyscience.com/reps-in-reserve)).
- Load chosen by RIR and load chosen by %1RM gave similar results (Helms 2018, summarised in the same SBS article).

**[convention]**
- RPE/RIR is empty in Mateusz's Hevy export (Q-04), so the engine infers effort from reps.
  A set that ends below the previous exposure's reps at the same load is treated as RIR ≈ 0.
- When Mateusz logs RPE in Hevy, `rir = 10 − rpe` overrides the inference.
- Nippard's practical cut-off is a good tie-breaker: *"stop one rep shy of ugly"* ([same program notes](https://www.boostcamp.app/users/XIZgUP-jeff-nippards-min-max-4xweek)).

## 6. Stall detection and response

**[convention]** (the research does not define a "stall"; this is our rule.)
- **Stall** = `stall_sessions` consecutive exposures (default **3**) with neither a load increase nor more total reps
  than the best exposure at the current load. Exposures excluded under sections 7–8 do not count.
- **Response ladder:**
  1. First stall: **reset**. Load −10% (rounded down), then double progression again. This usually passes the old best within 3–5 exposures.
  2. Second stall at the same load within 12 weeks: the card's `on_stall` alternative applies (e.g. change the rep range or set structure),
     plus a note to Mateusz suggesting a volume or frequency change. The plan itself is fixed by Mateusz (R-15), so the app only suggests.
- Before calling a stall, check for gaps (section 7) and concurrent-activity fatigue (section 10). Neither is a true stall.

## 7. Deloads, bad days and gaps

**[evidence]**
- Deload = "a period of reduced training stress designed to mitigate physiological and psychological fatigue"
  ([Bell 2023, international Delphi consensus](https://shura.shu.ac.uk/32417/)).
- A full week **off** in the middle of a 9-week block gave slightly worse strength gains than continuous training, and similar hypertrophy
  ([Coleman 2024](https://peerj.com/articles/16777)). So a deload should reduce stress, not stop training.
- Maximal strength is mostly unaffected by up to ~4 weeks without training; losses accelerate after that
  ([Bosquet 2013 meta-analysis via Stronger By Science](https://www.strongerbyscience.com/detraining/)).

**[convention]**
- **Deload week** (reactive, not scheduled): working sets halved (rounded up), load −10%, RIR 3–4, normal exercise selection.
  Triggered when ≥2 plan exercises stall in the same 2-week window, or when Mateusz reports accumulated fatigue.
  Mateusz trains each lift only 1×/week, so routine scheduled deloads are not needed.
- **Bad day** (one exposure clearly below trend with no other cause): hold the load. A single bad day never triggers a stall or a reduction by itself.
- **Gaps** since the last exposure of that exercise:
  - < 14 days: normal progression.
  - 14–27 days: repeat the last load, with no progression required. A result below `lo` here does not count toward a stall.
  - ≥ 28 days: start at −10% and rebuild.

## 8. Anomalous sessions (different gym / machine) — R-10, R-11

**[convention]** (detection details are open in Q-03.)
- **Detection:** compare the exposure's best-set e1RM with the median of the last 5 non-anomalous exposures.
  A deviation **> 15%** in either direction flags the exposure as an anomaly.
- **Strong anomaly signals:**
  - an exercise-note mentioning another gym (e.g. Mateusz's Apr 2026 note *"Skala KTW fabryka formy (nie wiem ile kg)"*,
    meaning "KTW Fabryka Formy scale, I don't know how many kg");
  - a machine load that jumps by a factor (Chest Fly 20–27.5 kg vs. the usual 55–87.5 kg);
  - non-standard barbell loads (e.g. 64 or 67 kg, which a 20 kg bar with standard plate pairs cannot make).
- **Handling:** an anomalous exposure is stored and shown on the dashboard. It is **excluded** from progression decisions,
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

Mateusz plays football 1×/week, boulders 1×/week and does rope climbing 1×/week, on top of the 2 gym sessions.

**[evidence]**
- Concurrent aerobic and strength training **did not** compromise hypertrophy or maximal strength. It reduced
  explosive-strength gains, more so when both were done in the same session (separating them by ≥3 h removed the effect)
  ([Schumann 2022 meta-analysis](https://sportrxiv.org/index.php/server/preprint/view/37)).
- An older meta-analysis found interference mainly with **running** (not cycling). It grew with endurance frequency and duration
  ([Wilson 2012, JSCR](https://pubmed.ncbi.nlm.nih.gov/22002517/)). Football is intermittent running, so its interference is mostly with the **lower body**.

**[convention]**
- **Muscle overlap decides local fatigue:**
  - Bouldering and rope climbing load the lats, biceps, forearms/grip and rear shoulders. That is the same pattern as Pull Up, Row, Lat Pulldown and curls.
  - Football loads the legs and glutes.
  - **Pressing muscles (pecs, front delts, triceps) are mostly spared**, so bench and dip targets are not reduced because of these sports.
- Count each climbing session as roughly **2–3 indirect sets** of vertical pulling when reading pulling volume. It is real stimulus, not noise.
- **Systemic fatigue still matters:** sleep, total weekly load, and sessions on back-to-back days.
  If a gym session is within 24 h after football or climbing, flag the session as "possibly fatigued".
  A below-trend result there is treated as a bad day, not a stall (section 7).
- Explosive work (the muscle-up oriented Pull Up) is the quality most sensitive to interference (Schumann 2022).
  Do it fresh, at the start of a session and not right after a climbing day where possible.

## 11. Volume and frequency (context for goal docs)

**[evidence]**
- More weekly sets → more hypertrophy, with diminishing returns ([Schoenfeld 2017](https://pubmed.ncbi.nlm.nih.gov/27433992/);
  [Pelland 2026, Sports Medicine](https://pubmed.ncbi.nlm.nih.gov/41343037/), preprint [here](https://sportrxiv.org/index.php/server/preprint/download/460/967/908)).
- Strength also has a graded dose-response to weekly sets ([Ralston 2017](https://pubmed.ncbi.nlm.nih.gov/28755103/)).
  Returns diminish much faster for strength than for hypertrophy (Pelland).
- **Frequency matters more for strength than for size.** Pelland's model predicts ~12.7% strength gain at 1 session/week vs. ~17.3% at 2.
  [Grgic 2018](https://vuir.vu.edu.au/37695/) found higher frequency helped strength, notably for **multi-joint and upper-body** lifts,
  but not when volume was equated.
- For hypertrophy, 2×/week beat 1×/week (ES 0.49 vs 0.30) ([Schoenfeld 2016](https://pubmed.ncbi.nlm.nih.gov/27102172/)).
- Indirect sets (e.g. bench for triceps) are best counted as **half a set** (the "fractional" method, Pelland).
- Longer rest (3 min vs 1 min) gave more strength and hypertrophy in trained men ([Schoenfeld 2016, JSCR](https://www.ncbi.nlm.nih.gov/pubmed/26605807)).
  Heavy compounds therefore keep ≥2–3 min rest.

## 12. Jeff Nippard's general approach (Mateusz's preferred coach)

| Nippard says | Source | Research check |
|---|---|---|
| Double progression: add reps until the top of the range, then add weight | [Min-Max program notes](https://www.boostcamp.app/users/XIZgUP-jeff-nippards-min-max-4xweek) | Agrees ([Plotkin 2022](https://peerj.com/articles/14142)) |
| First sets at RIR 1–2, last set (mostly machines/isolations) to failure | [BarBend summary of his hypertrophy tips video](https://barbend.com/news/jeff-nippard-5-science-backed-tips-for-hypertrophy/) | Agrees for hypertrophy ([Robinson 2024](https://sportrxiv.org/index.php/server/preprint/view/295)). For strength, failure is not required. |
| "Stop one rep shy of ugly"; failure techniques only on the last set | [Min-Max notes](https://www.boostcamp.app/users/XIZgUP-jeff-nippards-min-max-4xweek) | Consistent with keeping barbell work at RIR ≥1 |
| Strength programs: heavy top sets plus RPE and %1RM, main lifts 2–3×/week | [Powerbuilding System](https://jeffnippard.com/products/the-powerbuilding-system), [Bench Press Specialization](https://oldshop.jeffnippard.com/?p=5955) | Agrees on frequency for strength (Pelland, Grgic) |
| Beginner programs: simple linear progression | [Fundamentals Hypertrophy Program](https://jeffnippard.com/products/fundamentals-hypertrophy-program) | Standard for novices; Mateusz is past this stage on bench |
| Machines and cables are low-fatigue and safer to take to failure | [BarBend summary](https://barbend.com/news/jeff-nippard-5-science-backed-tips-for-hypertrophy/) | Practical; matches our RIR 0–1 default for isolations |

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
  are rated strong evidence for strength and power ([McCrary 2015, systematic review, BJSM](https://bjsm.bmj.com/content/49/14/935)),
  although the review's own discussion notes few direct tests.
- **The specific (loaded) warm-up is what matters, and the heavier set matters most.** Before 3 × 6 @ 80% 1RM, one set of
  6 @ 80% of the working load beat one set of 6 @ 40% (squat velocity). For bench, 6 @ 40% + 6 @ 80% of the working load was
  the best of the three protocols ([Ribeiro 2020, IJERPH](https://www.mdpi.com/1660-4601/17/18/6882)). The same two sets raised
  first-set bench velocity compared with no warm-up ([Ribeiro 2021, J Men's Health](https://www.jomh.org/articles/10.31083/jomh.2021.069)).
  One set of 5 @ 80% of 10RM gave more total volume than 15 @ 40% or 10 @ 60% (bench, leg press, lat pulldown)
  ([Viveiros 2024](https://www.sciencedirect.com/science/article/abs/pii/S1360859224004017)).
- **The benefit is small, and more sets add little.** At 10RM loads, 1 set (3–4 @ 75% of 10RM) and 2 sets (55% + 75%) were no
  better than no specific warm-up (Smith bench, leg press; [Enes/Schoenfeld 2025 preprint](https://sportrxiv.org/index.php/server/preprint/view/559)).
  A heavy single set (3 @ 90% 1RM) did not raise multi-set squat volume over a usual light warm-up ([Souza 2024, PeerJ](https://peerj.com/articles/17347)).
  A 2026 scoping review found benefits mainly for 1RM, velocity at heavy loads, and reps at 70–75% 1RM
  ([Neves 2026](https://link.springer.com/article/10.1007/s42978-025-00361-9)).
  So heavy, low-rep work (bench 4 × 6 at ~80% e1RM) justifies a short specific warm-up. Moderate-load machine work hardly needs one.
- **General warm-up (cardio):** findings are inconsistent ([Ribeiro 2021 systematic review, Motricidade](https://revistas.rcaap.pt/motricidade/article/view/21143)).
  Adding cardio helped leg-press 1RM in one study ([Abad 2011, JSCR](https://journals.lww.com/nsca-jscr/fulltext/2011/08000/combination_of_general_and_specific_warm_ups.23.aspx)), not in others
  ([StrengthLog review of the studies](https://www.strengthlog.com/warm-up-before-lifting/)). It is optional.
- **Stronger By Science:** use 1–2 sets and prioritise the heavier one, a lighter set at ~20–50% 1RM is optional, and the heavier set
  at ~50–85% 1RM matters most ([SBS, Heavier warm-ups, 2024](https://www.strongerbyscience.com/heavier-warm-ups/)).
- **Jeff Nippard** ([Min-Max program notes](https://www.boostcamp.app/users/XIZgUP-jeff-nippards-min-max-4xweek)): a general warm-up
  "can be as simple as 5 minutes of light cardio". Warm-up sets by % of **working** weight:
  1 set = ~60% × 6–10; 2 sets = ~50% × 6–10, ~70% × 4–6; 3 sets = ~45% × 6–10, ~65% × 4–6, ~85% × 3–4.
  Each program states the number of sets per exercise. The 1-set option is marked "unless loose and ready to lift", so 0 is allowed.

**[convention] Project protocol** (minimal; percentages of the **working** load, rounded to the nearest 2.5 kg; logged in Hevy as *warm-up*):

| Situation | Warm-up sets | Basis |
|---|---|---|
| General warm-up | Optional: ~5 min light cardio. On Sunday, the muscle-up technique block replaces it. | Nippard; evidence mixed (Ribeiro 2021 review) |
| **First heavy compound of the session** (Bench Press, ≤8 reps) | **2 sets: ~50% × 6–8, then ~75–80% × 3–4.** About 1 min between them, 2–3 min before the first working set. | Ribeiro 2020/2021 (40% + 80% of working load), Nippard's 2-set scheme, SBS. The heavy set uses 3–4 reps instead of Ribeiro's 6 **[convention]**, to stay far from fatigue (Viveiros used 5, Enes 3–4). |
| Later compound, **same muscles already warm** (Weighted Dips after bench) | **1 set** ~60% × ~5, or 0 if it feels ready | Nippard's 1-set option; Enes 2025 (little benefit) |
| Compound, **muscles not yet trained** that session, moderate loads (machine rows, Leg Press) | **1 set** ~60% × 6–8 | Nippard's 1-set option; SBS "heavier set first priority" |
| Bodyweight-based compound (Weighted Pull-up) | **1 set: bodyweight × 3–5.** Bodyweight is already ~90%+ of the working system load, so it plays the role of the heavy set. | **[convention]**, nearest source: SBS/Ribeiro (one heavier set) |
| **Isolations** after compounds (fly, raises, curls, pushdowns, extensions) | **None.** Optional 1 light set (~50% × 10) only if that joint or muscle has not been used yet that session. | Enes 2025 (no benefit at ~10RM loads); **[convention]** for the optional set |
| Skill / explosive work (Explosive Pull Up) | Covered by the technique block | Section 10 |

Why the old bench warm-up was cut: the previous **empty bar × 5–8 + 3 ramp sets** (12–14 reps) had no source. The research
tested 1–2 sets. The empty bar is optional only if the shoulders feel stiff **[convention]**.

## Sources

Research:
- Lopez P. et al. 2021, *Resistance Training Load Effects on Muscle Hypertrophy and Strength Gain: network meta-analysis*, MSSE. https://jyx.jyu.fi/handle/123456789/75929
- Plotkin D. et al. 2022, *Progressive overload without progressing load?*, PeerJ. https://peerj.com/articles/14142
- Robinson Z. P. et al. 2024, *Dose-response between estimated proximity to failure, strength gain, and hypertrophy*. https://sportrxiv.org/index.php/server/preprint/view/295
- Halperin I. et al. 2022, *Accuracy in predicting repetitions to task failure* (meta-analysis). https://sportrxiv.org/index.php/server/preprint/view/67
- Zourdos M. C. et al. 2016, *Novel RT-specific RPE scale measuring RIR*, JSCR. https://openrepository.aut.ac.nz/items/efef3b25-6701-4fb5-bb82-55fcd2a26027/full
- Mayhew J. L. et al. 2008, *Accuracy of prediction equations for 1RM bench press*, JSCR. https://pubmed.ncbi.nlm.nih.gov/18714230/
- Bell L. et al. 2023, *Integrating deloading … Delphi consensus*, Sports Med Open. https://shura.shu.ac.uk/32417/
- Coleman M. et al. 2024, *Gaining more from doing less? One-week deload*, PeerJ. https://peerj.com/articles/16777
- Bosquet L. et al. 2013, training cessation meta-analysis, summarised by Stronger By Science. https://www.strongerbyscience.com/detraining/
- Schumann M. et al. 2022, *Compatibility of concurrent aerobic and strength training*, Sports Med. https://sportrxiv.org/index.php/server/preprint/view/37
- Wilson J. M. et al. 2012, *Concurrent training: a meta-analysis*, JSCR. https://pubmed.ncbi.nlm.nih.gov/22002517/
- Schoenfeld B. J. et al. 2017, *Dose-response of weekly volume and muscle mass*, J Sports Sci. https://pubmed.ncbi.nlm.nih.gov/27433992/
- Ralston G. W. et al. 2017, *Weekly set volume and strength gain*, Sports Med. https://pubmed.ncbi.nlm.nih.gov/28755103/
- Pelland J. C. et al. 2026, *The Resistance Training Dose Response*, Sports Med. https://pubmed.ncbi.nlm.nih.gov/41343037/ (preprint: https://sportrxiv.org/index.php/server/preprint/download/460/967/908)
- Grgic J. et al. 2018, *Effect of RT frequency on gains in muscular strength*, Sports Med. https://vuir.vu.edu.au/37695/
- Schoenfeld B. J. et al. 2016, *Effects of RT frequency on hypertrophy*, Sports Med. https://pubmed.ncbi.nlm.nih.gov/27102172/
- Schoenfeld B. J. et al. 2016, *Longer interset rest periods enhance strength and hypertrophy*, JSCR. https://www.ncbi.nlm.nih.gov/pubmed/26605807
- Fradkin A. J. et al. 2010, *Effects of warming-up on physical performance: a systematic review with meta-analysis*, JSCR 24(1):140–148. https://pubmed.ncbi.nlm.nih.gov/19996770/
- McCrary J. M. et al. 2015, *A systematic review of the effects of upper body warm-up on performance and injury*, BJSM 49(14):935. https://bjsm.bmj.com/content/49/14/935
- Ribeiro B. et al. 2020, *The Role of Specific Warm-up during Bench Press and Squat Exercises: A Novel Approach*, IJERPH 17(18):6882. https://www.mdpi.com/1660-4601/17/18/6882
- Ribeiro B. et al. 2021, *Specific warm-up enhances movement velocity during bench press and squat resistance training*, J Men's Health 17(4):226–233. https://www.jomh.org/articles/10.31083/jomh.2021.069
- Ribeiro B. et al. 2021, *The effect of warm-up in resistance training and strength performance: a systematic review*, Motricidade 17(1):87–94. https://revistas.rcaap.pt/motricidade/article/view/21143
- Viveiros et al. 2024, *High-load and low-volume warm-up increases performance in a resistance training session*. https://www.sciencedirect.com/science/article/abs/pii/S1360859224004017
- Souza et al. 2024, *Effect of warm-up protocols using lower and higher loads on multiple-set back squat volume-load*, PeerJ 12:e17347. https://peerj.com/articles/17347
- Enes A., …, Schoenfeld B. J. 2025, *Warming up to improved performance? Effects of different specific warm-up protocols…* (preprint, not peer-reviewed). https://sportrxiv.org/index.php/server/preprint/view/559
- Neves P. P. et al. 2026, *Acute Effects of Resistance Training Warm-Up and Re-Warm-Up on Dynamic Strength Performance: A Scoping Review*, J Sci Sport Exerc. https://link.springer.com/article/10.1007/s42978-025-00361-9
- Abad C. C. C. et al. 2011, *Combination of general and specific warm-ups improves leg-press 1RM*, JSCR. https://journals.lww.com/nsca-jscr/fulltext/2011/08000/combination_of_general_and_specific_warm_ups.23.aspx

Coaches:
- Stronger By Science, *Reps in reserve*. https://www.strongerbyscience.com/reps-in-reserve
- Stronger By Science (M. Wolf), *Heavier warm-ups are best, new study suggests*, 2024. https://www.strongerbyscience.com/heavier-warm-ups/
- StrengthLog, *How to warm up before lifting* (summary of general-warm-up studies). https://www.strengthlog.com/warm-up-before-lifting/
- Jeff Nippard, Min-Max program notes: general warm-up and warm-up sets by % of working weight. https://www.boostcamp.app/users/XIZgUP-jeff-nippards-min-max-4xweek
- Jeff Nippard: Min-Max program (Boostcamp) https://www.boostcamp.app/users/XIZgUP-jeff-nippards-min-max-4xweek ;
  Powerbuilding System https://jeffnippard.com/products/the-powerbuilding-system ;
  Fundamentals https://jeffnippard.com/products/fundamentals-hypertrophy-program ;
  hypertrophy tips (BarBend) https://barbend.com/news/jeff-nippard-5-science-backed-tips-for-hypertrophy/
