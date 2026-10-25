# Iso-Lateral Row (Machine)

- slug: `machine-iso-lateral-row`
- CSV aliases: `Iso-Lateral Row (Machine)`. Do **not** merge with `Iso-Lateral Low Row` or `Seated Row (Machine)`: these are different machines (different load scales) that appear in other sessions.
- last updated: 2026-10-25

## Technique
- Chest firmly on the pad, feet planted; set the seat so the handles sit at lower-chest height.
- Start each rep from a full stretch (arms long, shoulder blades protracted), then drive the elbows back and squeeze the shoulder blades together. Pause ~1 s at the back, lower under control (~2 s).
- Pull with both arms together (stable) or alternate arms; keep the torso still on the pad.

## Common mistakes
- Peeling the chest off the pad and leaning back to finish the rep (turns it into a momentum row).
- Cutting the stretch short at the front: stretch and tension are Nippard's main criteria for row selection (see below).
- Shrugging the shoulders to the ears instead of pulling the elbows back.
- Grinding to failure: with climbing twice a week the back already gets a lot of pulling (R-18).

## Alternatives
| Alternative | When to choose it |
|---|---|
| Chest-supported row (T-bar / dumbbell on incline bench) | Machine taken or not available; Nippard's S-tier back exercise |
| Seated cable row | Machine missing; smooth resistance and easy small increments |
| Meadows row | Unilateral, free-weight option with a long stretch |

## Rep range and intensity

| | Reps per set | Why |
|---|---|---|
| Minimum | 6 | Below 6 at the working load: the load is too heavy (or a different machine), reduce it |
| Optimal range | 8–12 | Working range: hypertrophy works across wide loading zones [S1]; 8–12 is the traditional hypertrophy range used in practice [S8] |
| Maximum | 12 | All 3 sets at 12 at RIR 2: add weight next session |
| Target RIR | 2 (last set 1–2) | Training to failure gives little or no extra growth [S2]; climbing adds back/grip fatigue (R-18), so the row is not taken to failure |

- **Hypertrophy (Mateusz's goal for this exercise):** 8–12 reps, 1–2 RIR.
- **Strength:** 4–8 reps would bias strength [S1], but the row is an accessory here: it should support pull-ups/muscle-up and balance bench pressing, not compete with them.

## Progression
Double progression on **straight sets** (same load for all 3 sets):
1. Hold the load and add reps until all 3 sets hit **12** at ~2 RIR.
2. Then add **2.5 kg** (smallest step seen in the log, e.g. 72.5 kg) and go back to ~8–9 reps.
3. Rep progression and load progression give similar hypertrophy [S3], so adding reps between weight jumps is real progress.
4. **Stall:** 3 sessions with no added rep or load: drop the load 10% and build back up. If there was a hard bouldering/rope session in the 24–48 h before, treat a weak session as fatigue, not a stall (do not count it).
5. **Bad day:** keep the load, accept fewer reps, do not chase failure.

```yaml
progression:
  method: double_progression
  rep_range: [8, 12]
  sets: 3
  target_rir: 2
  increment_kg: 2.5
  stall_sessions: 3
  on_stall: deload_10_percent
  plan_position: "B#3"
```

## Mateusz's history
Source: `data/raw/2026-10-25_hevy.csv`, 12 sessions (2026-04-12 to 2026-10-25). All sets are logged as `normal`, but he usually **ramps** (light first set, heavy middle set, back-off set), e.g. 60×10, 70×10, 65×10.
- Trend: from 60×6 (Apr) to a plateau at **70 kg × 10** (best sets: 2026-07-12, 2026-07-19, 2026-09-13). Since July the top load has stayed at 70 kg.
- 2026-10-25: 70×8, 65×8, 60×8: reps capped at 8 because Hevy's target is "8", not a regression. Under this card he should keep going to 10–12.
- 2026-04-29 (Wednesday session): 80×4, the heaviest load ever, but a one-off low-rep top set.
- Suggested next session: **3 × 65 kg**, aiming for 10–12 reps, then 70 kg once 3×12 is done (straight sets, not a pyramid).

## Equipment and anomaly notes
- Plate-loaded machine: the weight is what was loaded, not the actual resistance, and lever ratios differ between brands. The same number on a different machine is not comparable.
- **Anomaly 2026-08-15:** 50×8, 45×8, 40×10, about 30–40% below the usual ~70 kg. That session also used `Lat Pulldown (Machine)` instead of `Lat Pulldown (Cable)`, bodyweight instead of weighted dips, and a different exercise order. So this was most likely **a different gym/machine** (R-11): exclude it from trend and stall logic. On 2026-08-23 he was back to 70×8.
- On a new machine, find the load from the reps achieved: change it by about 4% per rep outside the target range [S8].
- Open question: is the logged weight total or per side? The log only shows that it is internally consistent.

## Jeff Nippard's take
- Nippard ranks the **chest-supported row S-tier** ("best all-around back exercise"). His criteria are a big stretch, stable tension, comfort and easy progression. Horizontal cable rows and the iso-lateral Meadows row are also S-tier [N1]. A chest-supported iso-lateral machine row fits these criteria.
- His general intensity rule: most sets at 1–2 RIR, last set of low-risk machine exercises to failure [N2].
- **Cross-check:** research supports 1–2 RIR being close to as effective as failure [S2]. Because of climbing (R-18), this card keeps **all sets at ~2 RIR** and does not use Nippard's last-set-to-failure rule for the row.

## Sources
- [S1] Schoenfeld BJ, Grgic J, Van Every DW, Plotkin DL (2021). Loading recommendations for muscle strength, hypertrophy, and local endurance: a re-examination of the repetition continuum. *Sports* 9(2):32. https://doaj.org/article/6d51b905504d46f0873bb43d5d84bf21 (full text: https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7927075/)
- [S2] Refalo MC et al. (2023). Influence of resistance training proximity-to-failure on skeletal muscle hypertrophy: a systematic review with meta-analysis. *Sports Med* 53(3):649–665. https://openrepository.aut.ac.nz/items/78679612-6ff4-4d00-95d1-7920d072a760/full
- [S3] Plotkin D et al. (2022). Progressive overload without progressing load? *PeerJ* 10:e14142. https://peerj.com/articles/14142
- [S8] Andy Morgan (RippedBody), Progression guide: autoregulated double progression, ~4% load change per rep outside the range. https://rippedbody.com/progression/
- [N1] Jeff Nippard, "Best and worst back exercises" (summary): https://barbend.com/news/jeff-nippard-ranks-best-and-worst-back-exercises/ (video: https://www.youtube.com/watch?v=664VPfta8bA)
- [N2] Jeff Nippard, how hard to train (summary): https://fitnessvolt.com/jeff-nippard-how-hard-should-you-train/
- Project methodology: [`../methodology.md`](../methodology.md)
