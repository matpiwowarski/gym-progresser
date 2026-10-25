# Incline Bench Press (Barbell)

- slug: `barbell-incline-bench-press`
- CSV aliases: `Incline Bench Press (Barbell)`. Do **not** merge with `Incline Chest Press (Machine)` (a different exercise and load scale).
- last updated: 2026-10-25

## Role in the plan
> **Removed from the plan by PD-004** (replaced by a Sunday flat bench volume day). This section describes the old role and is kept for history.

This was the **second weekly bench stimulus** for the #1 priority, the flat bench press (R-13). Flat bench is on Wednesday (A#1, heavy 4–6 reps); the incline on Sunday adds pressing volume in a moderate rep range, with extra upper-chest emphasis. It must leave Mateusz fresh for Wednesday, so it is **not** taken to failure.

## Technique
*General coaching cues, no specific source checked (**[convention]**; card is historical).*
- Bench at roughly 30–45°, with the same setup as the flat bench: shoulder blades retracted and depressed, feet planted, slight arch, grip about as wide as on the flat bench.
- Lower the bar under control to the upper chest (below the collarbones), forearms roughly vertical, and press up and slightly back over the shoulders.
- Pause the bar briefly on the chest, without bouncing. Use a spotter or safeties.

## Common mistakes
- Setting the bench too steep, which turns it into an overhead press with less chest work.
- Flaring the elbows to 90° (stresses the shoulders) or tucking them so far that it becomes a triceps press.
- Losing the shoulder-blade set and letting the shoulders roll forward at the bottom.
- Bouncing the bar off the chest or shortening the range of motion to "add" reps.

## Alternatives
| Alternative | When to choose it |
|---|---|
| Incline dumbbell press | Barbell station taken, or shoulder discomfort; deeper stretch (Nippard notes a barbell limits the bottom stretch compared with dumbbells and machines [N1]) |
| Incline Smith machine press | Stable, easy to load; but its load is not comparable with the barbell |
| Flat bench press (moderate reps) | If maximum transfer to the flat bench matters more than upper chest |

## Rep range and intensity

| | Reps per set | Why |
|---|---|---|
| Minimum | 6 | Below 6: the load is too heavy for a volume day, reduce it (**[convention]**) |
| Optimal range | 6–10 | Muscle grows across a wide range of loads, and heavier loads favour 1RM strength [S1]; the exact 6–10 and the carry-over argument are **[convention]** |
| Maximum | 10 | All 3 sets at 10 at RIR 2: add weight |
| Target RIR | 2 (last set 1–2) | Training to momentary failure gave no extra hypertrophy [S2]; avoiding fatigue spill-over into Wednesday is a **[convention]** |

- **Strength** bias (4–6 reps) is already covered by Wednesday's flat bench. Sunday covers **hypertrophy + volume** (6–10 reps).
- Incline vs. flat: one longitudinal study found greater upper-chest growth with incline training [S4]; an acute study points the other way [S5]. The evidence for regional pec growth is thin and conflicting [S6], so the main point here is extra weekly bench volume, with upper chest as a likely bonus.

## Progression
Double progression on **straight sets**:
1. Keep the load until all 3 sets reach **10** reps at ~2 RIR.
2. Add **2.5 kg** (2 × 1.25 kg plates; ~5% at 50 kg) and go back to ~6–8 reps.
3. **Stall** (3 sessions without added reps or load): drop 10% and build back. If the flat bench is also stalling, review total fatigue first (dips + incline on Sunday) before changing the incline.
4. **Bad day:** hold the load and stop at RIR 2 even if that means fewer reps. Never grind; protect Wednesday.

```yaml
progression:
  method: double_progression
  rep_range: [6, 10]
  sets: 3
  target_rir: 2
  increment_kg: 2.5
  stall_sessions: 3
  on_stall: deload_10_percent
  plan_position: "none (removed by PD-004)"
```

## Mateusz's history
Source: `data/raw/2026-10-25_hevy.csv`, 8 sessions (2026-06-29 to 2026-10-25). Logged as ramping sets (40–45 kg × 10, then 50 kg).
- Best: **50 kg × 10, 50 × 9** (2026-07-19); 50 × 10 again on 2026-08-23. One attempt at 55 kg × 4 (2026-07-05).
- **Plateau at 50 kg since July (~4 months):** the top sets alternate between 6 and 10 reps (2026-09-13: 50×8, 50×6; 2026-10-25: 50×8, 50×9).
- The lighter first set (40–45 × 10) is effectively a warm-up, so only ~2 sets are true working sets.
- For context, incline 50 kg is ~70% of his flat bench (70 kg × 4 on 2026-10-20). In the SBS-reviewed study the incline 1RM was ~85% of flat [S6], so the incline may have some room to catch up.
- Suggested next session: **3 × 47.5 kg** as straight sets, aiming for 8–10 reps; once 3 × 10, go to 50 kg × 3, then 52.5 kg.

## Equipment and anomaly notes
- Barbell (20 kg bar): loads are comparable across gyms, unless a gym uses a lighter bar or a fixed-angle bench with a very different incline.
- 2026-08-15 (40×10, 45×8, 50×6) came from a session that looks like a different gym (see `machine-iso-lateral-row.md`). For the incline this is only a mild drop; treat it as a bad day rather than an anomaly.

## Jeff Nippard's take
- Nippard ranks the **incline barbell press A-tier**: the same benefits as the flat bench, with slightly more upper-chest emphasis. It sits below the S-tier machine press and seated cable fly; his stretch argument is stated for the flat barbell bench and only inferred for the incline [N1].
- His intensity rule is 1–2 RIR on most sets, with final-set failure only on low-risk exercises [N2]. (A previous line saying "he would not take a barbell press to failure without a spotter" was not in the source and was removed.)
- **Cross-check:** consistent with research on proximity to failure [S2]. His upper-chest claim is plausible but rests on limited and conflicting data [S4–S6].

## Sources
- [S1] Schoenfeld BJ et al. (2021). Re-examination of the repetition continuum. *Sports* 9(2):32. https://doaj.org/article/6d51b905504d46f0873bb43d5d84bf21
- [S2] Refalo MC et al. (2023; online Nov 2022). Proximity-to-failure and hypertrophy: systematic review and meta-analysis (hypertrophy only, no strength outcomes). *Sports Med* 53(3):649–665. https://openrepository.aut.ac.nz/items/78679612-6ff4-4d00-95d1-7920d072a760/full
- [S4] Chaves SFN et al. (2020). Effects of horizontal and incline bench press on neuromuscular adaptations in untrained young men. *Int J Exerc Sci*. https://pubmed.ncbi.nlm.nih.gov/32922646/
- [S5] Albarello JCS et al. (2022). Flat vs. incline bench press, acute muscle swelling and EMG. *J Electromyogr Kinesiol*. https://pubmed.ncbi.nlm.nih.gov/36334406/
- [S6] Stronger By Science, review of [S4] and [S5] (the evidence is conflicting; incline 1RM ≈ 85% of flat among participants). https://www.strongerbyscience.com/?p=57858
- [N1] Jeff Nippard, "I Ranked Every Chest Exercise" (summary): https://barbend.com/news/jeff-nippard-ranks-chest-exercises-for-hypertrophy/ (video: https://www.youtube.com/watch?v=fGm-ef-4PVk)
- [N2] Jeff Nippard, how hard to train (summary): https://fitnessvolt.com/jeff-nippard-how-hard-should-you-train/
- Project methodology: [`../methodology.md`](../methodology.md)

## Source audit (2026-10-25)

Lighter check (exercise removed from the plan by PD-004). History re-computed from `data/raw/2026-10-25_hevy.csv`.

| Claim checked | Verdict | What changed |
|---|---|---|
| Role in plan (second bench stimulus, Wednesday 4–6) | corrected | Marked as historical (PD-004) |
| Technique and common mistakes | convention | No source; tagged as general cues |
| Nippard: dumbbell/machine stretch above barbell; incline A tier; S-tier machine press and seated cable fly [N1] | supported | Stretch reasoning noted as stated for the flat bench |
| 6–10 reps, min 6, RIR 2, +2.5 kg, −10% stall | convention | Tagged |
| "Moderate loads build both strength and size" [S1] | corrected | Reworded to what [S1] says |
| RIR 2 avoids spill-over [S2] | corrected | [S2] is hypertrophy-only: failure gives no extra growth; spill-over part tagged convention |
| Incline vs flat upper-chest evidence conflicting [S4–S6]; incline 1RM ≈ 85% of flat [S6] | supported | — |
| Nippard 1–2 RIR [N2] | supported | Exact scope added |
| "He would not take a barbell press to failure without a spotter" | removed | Not in the source |
| History: 8 sessions 06-29 → 10-25, 50 × 10 (07-19, 08-23), 55 × 4 (07-05), 50 kg plateau, 08-15 session, flat 70 × 4 on 10-20 | supported (data) | Re-computed, match |
