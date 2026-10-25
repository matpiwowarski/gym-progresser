# Pull Up (explosive, "Dynamic & high")

- slug: `pull-up`
- CSV aliases: `Pull Up` (bodyweight, `weight_kg` empty). Related but **not merged**: `Pull Up (Weighted)` (A#2, see [`weighted-pull-up.md`](weighted-pull-up.md)), `High Pull Up With Swing` (kipping high-pull drill, 2026-06-10), `Pull Up (Band)` / `Pull Up (Assisted)` / `Chin Up (Assisted)` (`weight_kg` = assistance).
- last updated: 2026-10-25
- related goal: [`../goals/muscle-up.md`](../goals/muscle-up.md)

## Technique
This slot is the **power / height** pull of the week (Hevy note "Dynamic & high"), the most muscle-up-specific exercise in the plan.
- Pronated grip, about shoulder width to 1.5× shoulder width; full dead hang between reps.
- Start with the scapular pull (shoulders down, away from the ears), then pull **as fast as possible**: slow reps train slow pulling [S9].
- Pull the bar towards the **chest, then lower sternum**, not just chin over bar. Pulling to mid-sternum is the intermediate goal on the way to the muscle-up [S9]; the muscle-up needs the bar driven towards the stomach [S11].
- Optional: thumb over the bar / firmer pinky-ring grip for an active hang [S9]; this also prepares the false-grip / hand-slide transition (see goal doc).
- Lower under control (~2 s), reset, next rep. Strict (no kip) unless doing the separate kip drill.

## Common mistakes
- Grinding slow reps at the end of a set: once speed or height drops, the set is over (velocity-loss logic [S5]).
- Counting "chin barely over" reps as dynamic & high reps.
- Swinging/kipping inside the strict sets (kip is a separate skill drill, goal doc).
- Doing this after a hard bouldering day without adjusting: forearm/grip fatigue lasts ~24 h, climbing readiness can still be reduced at 48 h [S7].

## Alternatives
| Alternative | When to choose it |
|---|---|
| Band-assisted explosive pull-up | Speed/height drops below chest level on rep 1–2, or deep climbing fatigue; keeps the speed stimulus |
| Chest-to-bar pull-up, strict | Default standard once chest contact is consistent |
| Ring rows to chest | Very fatigued from climbing; Antranik rates them a good chest-to-bar builder [S9] |
| Lat pulldown, explosive | No bar / elbow pain; less specific (open chain) |

## Rep range and intensity

| | Reps per set | Why |
|---|---|---|
| Minimum | 3 | Fewer than 3 fast, chest-high reps: use a light band for the rest of the sets |
| Optimal range | 5–8 | Hevy target is 5–6; Lattice "power pull-ups" use 2–4 reps stopping when velocity drops [S10]; for a bodyweight exercise at Mateusz's level (max ~7) 5–8 keeps sets short and fast |
| Maximum | 8 | All 4 sets at 8 fast reps: raise the **height standard** (chest → lower sternum), not the load |
| Target RIR | 3 (stop at visible slowdown) | Low velocity-loss training gave the best explosive (jump) outcomes in a network meta-analysis [S5]; strength gains depend little on proximity to failure [S3] |

- **Power / skill (this card's goal):** short, fast sets far from failure, every rep at the height standard.
- **Strength:** handled by A#2 weighted pull-ups (4–6 reps).
- **Hypertrophy:** handled by B#5 pulldown and the row; this slot is not meant to be a hypertrophy set.

## Progression
Two-step progression, reps first, then **height** (range of motion), not load:
1. Standard for a counted rep: dead hang → fast pull → **chest to bar (or within ~5 cm)**.
2. Add reps until **all 4 sets reach 8** fast reps at the current standard.
3. Then raise the standard: **lower-sternum / "high pull-up"**, and go back to 5 reps. Next level after that: kipping pull to waist / banded muscle-ups (goal doc, stage 3).
4. Do **not** add load here: added-load strength is trained on A#2. Mixing would break the speed focus.
5. **Stall:** 3 sessions without a rep or standard increase: keep the standard, use a light band for 2 weeks to rebuild speed, re-test. Sessions within 24–48 h after hard bouldering/rope climbing do not count towards a stall (R-18, [S7]).
6. Bodyweight change: if bodyweight rises, equal reps = progress.

```yaml
progression:
  method: double_progression
  rep_range: [5, 8]
  sets: 4
  target_rir: 3                # stop when speed/height drops
  increment_kg: 0              # no added load in this slot
  on_top_of_range: raise_rom_standard   # chest -> lower sternum -> kipping waist pull
  stall_sessions: 3
  on_stall: band_assist_2_weeks
  load_type: bodyweight
  plan_position: "B#2a"
```

## Mateusz's history
Source: `data/raw/2026-10-25_hevy.csv`, 11 sessions of `Pull Up` (2026-06-14 to 2026-10-25), all bodyweight, no RPE logged.
- Progress: 3 × 4 (06-14) → 3 × 5 (06-29) → 5, 6, 7 (07-12) → since August a steady **4 sets of 5–6** (total 20–22 reps): 5,6,5,6 (08-26, 09-13), latest **6, 6, 5, 5** (2026-10-25, 22 reps).
- Best single set: **7** (2026-07-12; also 7 under `Pull Up (Weighted)` at bodyweight on 2026-08-05).
- Interpretation: reps are capped by the Hevy target (5–6), so the plateau is partly self-imposed; the CSV holds no height/RIR info, so it is unknown how many of these reps were chest-to-bar.
- Before 2026-06: band/assisted pull-ups (assistance 15–45 kg), i.e. strict bodyweight pull-ups are a ~5-month-old ability.
- Suggested next session: 4 sets, aim **6–7 fast chest-height reps**, stop each set when a rep slows or misses the chest.

## Equipment and anomaly notes
- Bodyweight only, so no machine-scale anomalies (R-11). Changes come from bodyweight, fatigue from climbing (R-18), or a different rep standard.
- Bar thickness/height and grip (thumb over vs. under) change difficulty; note it in Hevy if a different bar is used.
- Proposed logging convention (open question for Mateusz): add the height standard in the Hevy note (e.g. "C2B", "sternum") so the engine can tell a standard change from regression.

## Jeff Nippard's take
- Pull-ups sit in the second tier of his back ranking; he notes their uneven resistance profile (hard at the top) and prefers pulldowns for pure hypertrophy [N1].
- For bodyweight pull-ups he progresses by adding reps weekly (AMRAP set), grip ~1.5× shoulder width [N2]; in his own 1-year program, 3 × 6–8 [N3].
- **Cross-check:** Nippard's material is hypertrophy-oriented and does not cover explosive / muscle-up-oriented pull-ups (no such Nippard video or article found). For this slot the card follows velocity/power research [S5] and skill coaches [S9][S10][S11]; his "add reps weekly" rule is used as step 2 of the progression.

## Sources
Research:
- [S3] Robinson ZP et al. (2024). Proximity to failure, strength gain and hypertrophy: meta-regressions. *Sports Med* 54(9):2209–2231. https://doi.org/10.1007/s40279-024-02069-2 (record: https://lida.sport-iat.de/ta/Record/4089104?lng=en)
- [S5] Held S, Speer K, Rappelt L, Wicker P, Donath L (2022). The effectiveness of traditional vs. velocity-based strength training on explosive and maximal strength performance: a network meta-analysis. *Front Physiol* 13:926972. https://doi.org/10.3389/fphys.2022.926972
- [S7] Saeterbakken AH et al. (2024). Editorial: Injuries, injury prevention and training in climbing. *Front Sports Act Living* 6:1390338. https://www.frontiersin.org/journals/sports-and-active-living/articles/10.3389/fspor.2024.1390338/full
Coaches:
- [S9] Antranik Kizirian, chest-to-bar pull-up guide. https://antranik.org/chest-to-bar/
- [S10] Lattice Training, pull-up session for climbers (power pull-ups 3–4 × 2–4, stop when velocity drops). https://latticetraining.com/blog/pull-up-workout-session-upper-body-strength-for-climbing.md
- [S11] StrengthLog, Bar muscle-up. https://www.strengthlog.com/bar-muscle-up/
Jeff Nippard:
- [N1] Back exercise ranking (summaries): https://fitnessvolt.com/jeff-nippard-best-and-worst-back-exercises, https://barbend.com/jeff-nippard-ranks-best-and-worst-back-exercises (video: https://www.youtube.com/watch?v=jLvqKgW-_G8)
- [N2] Back & biceps workout: https://fitnessvolt.com/jeff-nippard-back-and-biceps-workout-backed-by-science/ (video: https://www.youtube.com/watch?v=DXL18E7QRbk)
- [N3] 1-year transformation workout: https://fitnessvolt.com/jeff-nippard-workout-blueprint-1-year-to-transform-his-physique/
- Project methodology: [`../methodology.md`](../methodology.md)
