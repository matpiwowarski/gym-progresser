# Lat Pulldown (Cable)

- slug: `cable-lat-pulldown`
- CSV aliases: `Lat Pulldown (Cable)`. Do **not** merge with `Lat Pulldown (Machine)` (a different machine with a different load scale: 35–72.5 kg there vs. 35–60 kg on the cable). One `Lat Pulldown (Machine)` session (2026-07-29) carries the note "Muscle up"; its meaning is unknown (open question), it is not part of this card.
- last updated: 2026-10-25

## Technique
- Thigh pads snug, slight backward lean (~10–20°), chest up.
- Grip: wide pronated bar or close neutral handle; both are top-tier for Nippard [N1].
- Start from a full overhead stretch (arms long, shoulders allowed to rise), pull the elbows down towards the ribs until the bar is at upper chest; pause briefly, return in ~2 s to the full stretch.
- Pull until the upper arm reaches the torso line; pulling further back shifts work away from the lats (Nippard cue, one-arm pulldown) [N2].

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
| Minimum | 8 | Fewer than 8 on the first set: load too heavy (or a different stack), reduce one increment |
| Optimal range | 8–12 | Hypertrophy slot: growth is similar across wide loading zones [S2]; 8–12 keeps loads moderate, easy on elbows already loaded by climbing (R-18). Nippard programs pulldowns at 3 × 10 @ RPE 8 [N3] |
| Maximum | 12 | All 3 sets at 12 at target RIR: add weight |
| Target RIR | 2 (last set 1) | Close-to-failure gives only a trivial extra hypertrophy benefit [S3b]; climbing fatigue argues against failure |

- **Hypertrophy (this card's goal):** 8–12 reps, 1–2 RIR.
- **Strength:** 4–6 reps would bias strength [S1], but pulling strength is trained by A#2 weighted pull-ups.
- **Weekly volume context:** Pull Up (Weighted) 4 + Pull Up 4 + Iso-Lateral Row 3 + this 3 = **14 direct back sets/week**, plus bouldering and rope climbing (indirect, not in the CSV). Weekly-volume meta-regressions show diminishing returns per added set [S5]; there is no case for adding pulldown sets.

## Progression
Double progression on straight sets:
1. Keep the load, add reps until **all 3 sets reach 12** at ~2 RIR.
2. Add **2.5 kg** (the log shows 2.5 kg steps on this stack, e.g. 42.5 kg) and return to ~8–9 reps.
3. **Stall:** 3 sessions without a rep or load increase: drop the load 10% and rebuild.
4. **Climbing fatigue:** if there was hard climbing in the previous 24–48 h, accept fewer reps and do not count the session as a stall [S7].

```yaml
progression:
  method: double_progression
  rep_range: [8, 12]
  sets: 3
  target_rir: 2
  increment_kg: 2.5
  stall_sessions: 3
  on_stall: deload_10_percent
  plan_position: "B#5"
```

## Mateusz's history
Source: `data/raw/2026-10-25_hevy.csv`, 11 sessions of `Lat Pulldown (Cable)` (2026-04-08 to 2026-10-18).
- April–May: low-rep pyramids (e.g. 50×6, 60×3/60×4, 55×4–6).
- Since late June: higher reps, ramped sets: 42.5×12, 50×10, 60×4 (07-05); 45×12, 45×8, 45×10 (07-19); 45×12, 50×8, 50×8 (08-23); latest **45×10, 50×8, 50×8** (2026-10-18).
- Best sets: 60 × 4 (07-05), **50 × 10** (07-05), 45 × 12 (07-19, 08-23).
- Trend: flat since July (50 kg × 8–10). Not logged on 2026-10-25.
- Suggested next session: **3 × 47.5 kg**, aim 10–12; then 50 kg once 3 × 12 is done.

## Equipment and anomaly notes
- Cable stacks differ between gyms (pulley ratios, stack plate size), so the same number is not comparable across gyms (R-11). If reps jump/drop >~30% at the same load, suspect a different station.
- `Lat Pulldown (Machine)` (2026-04-22 to 08-15) is a separate exercise with heavier numbers (up to 72.5 kg): never merge, or it looks like a huge PR/regression.
- 2026-09-10 (a Wednesday session: 50×6, 55×6, 45×10) is a different workout context; usable but low-rep.

## Jeff Nippard's take
- In his back ranking (Feb 2024) **all pulldown variations are top tier** (wide-grip, close neutral-grip, half-kneeling one-arm): big stretch, smooth resistance, no pain, easy progression; he ranks them above pull-ups for hypertrophy [N1].
- Prescriptions found: lat pulldown 3 × 10 @ RPE 8 in his Fundamentals program [N3]; half-kneeling one-arm pulldown 3 × 12–15, pull until the upper arm meets the torso [N2]. Most sets at 1–2 RIR [N4].
- **Cross-check:** the 8–12 range and 2 RIR match both his prescriptions and the research [S2][S3b].

## Sources
Research:
- [S1] Schoenfeld BJ et al. (2017). Low- vs. high-load resistance training meta-analysis. *JSCR* 31(12):3508–3523. https://doi.org/10.1519/JSC.0000000000002200
- [S2] Schoenfeld BJ et al. (2021). Loading recommendations ... repetition continuum. *Sports* 9(2):32. https://doaj.org/article/6d51b905504d46f0873bb43d5d84bf21
- [S3b] Refalo MC et al. (2023). Proximity-to-failure and hypertrophy meta-analysis. *Sports Med* 53(3):649–665. https://openrepository.aut.ac.nz/items/78679612-6ff4-4d00-95d1-7920d072a760/full
- [S5] Pelland J, Remmert J, Robinson Z, Hinson S, Zourdos M (2024). The resistance training dose-response: meta-regressions of weekly volume and frequency (preprint). https://sportrxiv.org/index.php/server/preprint/download/460/967/908
- [S7] Saeterbakken AH et al. (2024). Editorial: Injuries, injury prevention and training in climbing. *Front Sports Act Living* 6:1390338. https://www.frontiersin.org/journals/sports-and-active-living/articles/10.3389/fspor.2024.1390338/full
Jeff Nippard:
- [N1] Back exercise ranking (summaries): https://barbend.com/jeff-nippard-ranks-best-and-worst-back-exercises, https://fitnessvolt.com/jeff-nippard-best-and-worst-back-exercises (video: https://www.youtube.com/watch?v=jLvqKgW-_G8)
- [N2] Back & biceps workout: https://fitnessvolt.com/jeff-nippard-back-and-biceps-workout-backed-by-science/ (video: https://www.youtube.com/watch?v=DXL18E7QRbk)
- [N3] Fundamentals Hypertrophy Program (Boostcamp listing): https://www.boostcamp.app/users/vmY3Wd-jeff-nippard-lu-fundamentals-hypertrophy-program
- [N4] How hard to train: https://fitnessvolt.com/jeff-nippard-how-hard-should-you-train/
- Project methodology: [`../methodology.md`](../methodology.md)
