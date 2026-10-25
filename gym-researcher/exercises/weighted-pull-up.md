# Pull Up (Weighted)

- slug: `weighted-pull-up`
- CSV aliases: `Pull Up (Weighted)`. Sets logged under this name with an **empty `weight_kg`** are bodyweight sets (added load = 0), not missing data. Do **not** merge with `Pull Up` (B#1, explosive bodyweight), `Pull Up (Band)` / `Pull Up (Assisted)` / `Chin Up (Assisted)` (there `weight_kg` is *assistance*, so a higher number is easier).
- last updated: 2026-10-25
- related goal: [`../goals/muscle-up.md`](../goals/muscle-up.md)

## Technique
- Pronated grip about **1.5× shoulder width** (Nippard's setup [N2]); a slightly narrower grip is fine if the elbows complain.
- Load with a dip belt (plate hanging between the legs) or a dumbbell between the feet; same setup every session so loads are comparable.
- Start each rep from a **full dead hang** with active shoulders, initiate by pulling the shoulder blades down, then drive the elbows down to the ribs until the chin is clearly over the bar [S9].
- Concentric as fast as possible with control; lower in ~2 s. Fast intent matters for the muscle-up goal [S9].
- Legs still (no kip); a slight hollow body is fine.

## Common mistakes
- Half reps (not reaching dead hang or not clearing the bar). A rep only counts with full range; otherwise the engine's progression is fake.
- Pyramiding the load every set (5 kg, 10 kg, 5 kg ...): makes progress hard to read. Use straight sets (see Progression).
- Grinding to failure: with bouldering + rope climbing every week (R-18) the elbow flexors and fingers are already heavily loaded; bouldering is a listed overuse-injury risk factor [S7].
- Training pull-ups right before climbing: Lattice advises against starting a climbing session pre-fatigued [S10].

## Alternatives
| Alternative | When to choose it |
|---|---|
| Weighted neutral-grip pull-up | Elbow/wrist irritation with pronated grip; Nippard ranks close neutral-grip pull-ups in the same tier as regular pull-ups [N1] |
| Weighted chin-up | Same purpose, more biceps; less specific to the muscle-up (pronated grip) |
| Heavy lat pulldown (4–6 reps) | No belt available, or a fatigue day after hard climbing |
| Slow negatives (3–5 s) with load | Stuck at the bottom of the range; Lattice uses 4–5 × 3–4 negatives for strength [S10] |

## Rep range and intensity

| | Reps per set | Why |
|---|---|---|
| Minimum | 4 | Below 4 on the first working set the added load is too heavy (or fatigue from climbing): remove one increment |
| Optimal range | 4–6 | Strength focus for the muscle-up: heavy loads (> ~60% 1RM, low reps) give larger 1RM gains [S1]; muscle-up and climbing coaches prescribe 3–5 reps for weighted pull-ups (StrengthLog 4–5 × 3–5 [S11], Lattice 4–5 × 3–4 [S10], CrossFit 3–5 × 3–5 [S12]) |
| Maximum | 6 | All 4 sets at 6 reps at target RIR: add weight next session |
| Target RIR | 2 (last set 1) | Strength gains depend mostly on load, not proximity to failure [S3]; stopping short keeps quality high and leaves capacity for climbing (R-18) |

- **Strength (this card's goal):** 4–6 reps, 1–2 RIR. Weighted pull-ups are the "max strength" slot of the week for the muscle-up (see goal doc).
- **Hypertrophy:** 6–12 reps at 0–3 RIR would also work [S2], but lat hypertrophy is covered by B#5 (Lat Pulldown) and the Iso-Lateral Row, so this slot stays heavy.

## Progression
Double progression on **straight sets** (same added load on all 4 sets, after **1 warm-up set: bodyweight × 3–5**, not counted. Bodyweight is already ~90%+ of the working system load, so it acts as the single heavier warm-up set; the exact set and reps are a [convention], see `../methodology.md` §14):
1. Keep the added load and add reps until **all 4 sets reach 6** at ~2 RIR.
2. Then add **2.5 kg** and return to 4 reps. If the gym only has 5 kg plates (the log only shows 5 kg steps), add 5 kg and allow the range to restart at 3–4 reps for one or two sessions.
3. Adding reps at a fixed load is real progression: load- and rep-progression gave similar strength and hypertrophy outcomes in trained lifters [S4].
4. **Stall:** 3 sessions with no extra rep or load: drop one increment (2.5 kg) and rebuild. A 10% deload of *added* load is too small to matter, so the step is one increment.
5. **Climbing fatigue / bad day:** if hard bouldering or rope climbing happened in the previous 24–48 h, climbing readiness and forearm capacity can still be reduced [S7]. Keep the load, accept fewer reps, and do **not** count the session as a stall.
6. **Bodyweight change:** the system load is bodyweight + added load. Bodyweight is not in the CSV; if Mateusz gains weight, matching last week's reps is already progress (Nippard's rule for bodyweight pulling [N2]).

```yaml
progression:
  method: double_progression
  rep_range: [4, 6]
  sets: 4
  target_rir: 2
  increment_kg: 2.5            # added load; 5.0 if only 5 kg plates are available
  stall_sessions: 3
  on_stall: drop_one_increment # added-load exercise: -2.5 kg, not -10%
  load_type: added_weight      # weight_kg = external load; empty = 0 (bodyweight)
  plan_position: "A#2"
```

## Mateusz's history
Source: `data/raw/2026-10-25_hevy.csv`, 10 sessions logged as `Pull Up (Weighted)` (2026-04-01 to 2026-09-10).
- Pattern: almost always a **pyramid** of bodyweight × 5–6, then 5–10 kg, then a bodyweight/5 kg back-off set, e.g. 2026-07-22: bw×5, 5×5, 10×3, 5×5.
- Best sets: **+10 kg × 4** (2026-07-01), +10 kg × 3 several times, **+5 kg × 5** repeatedly (07-22, 07-29, 08-19). Bodyweight: up to 8 reps (2026-04-01), 7 reps (2026-08-05).
- Trend: flat since July (5×5 / 10×3 every session) = a stall under the old pyramid scheme.
- Last session with added load: **2026-08-19**. 2026-08-05 and 2026-09-10 are all bodyweight (empty weight) under this name. Workout A has not been logged with pull-ups since 2026-09-10 (about 6 weeks).
- Suggested restart (after the break): **4 × 5 kg**, aim 4–6 reps; then 7.5 kg (or 10 kg) once 4×6 is done.

## Equipment and anomaly notes
- Added load is exact (plates/dumbbells), so machine-scale anomalies (R-11) do not apply. The variable that changes is **bodyweight**, which the CSV does not hold: a sudden rep jump/drop may be bodyweight or climbing fatigue (R-18), not a gym change.
- Empty `weight_kg` under this exercise name = 0 kg added. The engine must not drop or impute these rows.
- Grip width, belt vs. dumbbell, and bar thickness change difficulty; keep them constant.

## Jeff Nippard's take
- In his back-exercise ranking, Nippard puts regular and close neutral-grip pull-ups in the second tier (pulldowns in the top tier), because pull-ups are hardest at the top and easiest at the bottom (uneven resistance profile), while pulldowns are easier to progress [N1]. He does not rank *weighted* pull-ups separately.
- In his pull-workout video he uses ~1.5× shoulder-width grip and progresses pull-ups by **adding reps every week**; on a bulk, matching last week's reps can be enough because bodyweight rises [N2]. In his 1-year transformation program he used pull-ups for 3 × 6–8 [N3].
- His effort rule for intermediate/advanced lifters: most sets at 1–2 RIR [N4].
- **Cross-check:** for *hypertrophy* his tier ranking matches the research view that stretch/tension and easy progression matter; for this card's *strength/muscle-up* purpose, the research (load drives strength [S1][S3]) and skill coaches [S10][S11][S12] support keeping pull-ups heavy and low-rep. His 1–2 RIR rule matches the target here; his last-set-to-failure habit is not used because of climbing load (R-18).
- No Jeff Nippard material specifically on weighted pull-ups for the muscle-up was found.

## Sources
Research:
- [S1] Schoenfeld BJ, Grgic J, Ogborn D, Krieger JW (2017). Strength and hypertrophy adaptations between low- vs. high-load resistance training: a systematic review and meta-analysis. *JSCR* 31(12):3508–3523. https://doi.org/10.1519/JSC.0000000000002200 (record: https://vuir.vu.edu.au/42281/)
- [S2] Schoenfeld BJ et al. (2021). Loading recommendations for muscle strength, hypertrophy, and local endurance: a re-examination of the repetition continuum. *Sports* 9(2):32. https://doaj.org/article/6d51b905504d46f0873bb43d5d84bf21
- [S3] Robinson ZP et al. (2024). Exploring the dose-response relationship between estimated resistance training proximity to failure, strength gain, and muscle hypertrophy: a series of meta-regressions. *Sports Med* 54(9):2209–2231. https://doi.org/10.1007/s40279-024-02069-2 (record: https://lida.sport-iat.de/ta/Record/4089104?lng=en)
- [S4] Plotkin D et al. (2022). Progressive overload without progressing load? *PeerJ* 10:e14142. https://peerj.com/articles/14142
- [S7] Saeterbakken AH, Schöffl VR, Schweizer A, Grønhaug G (2024). Editorial: Injuries, injury prevention and training in climbing. *Front Sports Act Living* 6:1390338. https://www.frontiersin.org/journals/sports-and-active-living/articles/10.3389/fspor.2024.1390338/full
Coaches:
- [S9] Antranik Kizirian, chest-to-bar pull-up guide (explosive concentric, scapular initiation). https://antranik.org/chest-to-bar/
- [S10] Lattice Training, pull-up session for climbers (max strength 4–5 × 3–4 at ~RPE 9; don't pull before climbing). https://latticetraining.com/blog/pull-up-workout-session-upper-body-strength-for-climbing.md
- [S11] StrengthLog, Bar muscle-up: weighted strict pull-ups 4–5 × 3–5 twice a week. https://www.strengthlog.com/bar-muscle-up/
- [S12] CrossFit, Developing a muscle-up (strict progression 3–5 × 3–5). https://crossfit.com/pro-coach/developing-a-muscle-up
Jeff Nippard:
- [N1] Back exercise ranking (summaries): https://fitnessvolt.com/jeff-nippard-best-and-worst-back-exercises, https://barbend.com/jeff-nippard-ranks-best-and-worst-back-exercises (video: https://www.youtube.com/watch?v=jLvqKgW-_G8)
- [N2] Back & biceps (pull) workout: https://fitnessvolt.com/jeff-nippard-back-and-biceps-workout-backed-by-science/ (video: https://www.youtube.com/watch?v=DXL18E7QRbk)
- [N3] 1-year transformation workout blueprint: https://fitnessvolt.com/jeff-nippard-workout-blueprint-1-year-to-transform-his-physique/
- [N4] How hard to train: https://fitnessvolt.com/jeff-nippard-how-hard-should-you-train/
- Project methodology: [`../methodology.md`](../methodology.md)
