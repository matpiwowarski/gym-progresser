# Source audit: Workout A accessories and the bench goal (2026-10-25)

- scope: `exercises/machine-chest-fly.md`, `exercises/cable-single-arm-lateral-raise.md`, `exercises/cable-single-arm-triceps-pushdown.md`,
  `exercises/machine-bicep-curl.md`, `exercises/machine-horizontal-leg-press.md`, `goals/flat-bench-press.md`
- method: every linked source was opened (repository page, publisher page, Europe PMC abstract, preprint full text, or the summary page
  that a claim cites) and compared with the claim. Nippard claims were checked against the summary page and the YouTube video title
  (oEmbed). History claims were re-computed from `data/raw/2026-10-25_hevy.csv`.
- verdicts: **supported**, **corrected** (claim or source changed), **convention** (project choice, now tagged `[convention]` with a reason),
  **removed**. Each file ends with a `## Source audit (2026-10-25)` table. Counts are rows in those tables; one convention row can cover
  several numbers (rep range, increment, stall threshold, start load).

| File | Supported | Corrected | Convention | Removed |
|---|---|---|---|---|
| machine-chest-fly | 8 | 3 | 3 | 0 |
| cable-single-arm-lateral-raise | 8 | 3 | 2 | 0 |
| cable-single-arm-triceps-pushdown | 6 | 3 | 2 | 0 |
| machine-bicep-curl | 5 | 4 | 2 | 2 |
| machine-horizontal-leg-press | 7 | 2 | 2 | 0 |
| goals/flat-bench-press | 5 | 7 | 2 | 0 |
| **Total** | **39** | **22** | **13** | **2** |

## Most important corrections
1. **Bench goal described an outdated plan.** Its set table still had Incline Bench (B#4) and 4 sets of dips, and said flat bench was
   trained once a week. Updated to PD-004/PD-007 (Sunday bench 4 sets, dips 3). The weekly totals (14 pec, 11.5 triceps) did not change.
2. **Grgic 2018 overstated.** With volume equated, frequency had no significant effect on strength. The authors say the effect is mostly
   a volume effect. The Sunday bench adds both volume and frequency, so the decision still stands, but the card now says so.
3. **"3 sets is enough because per-session volume flattens" (fly, pushdown) was not supported.** Remmert/Pelland 2025 put the point
   where extra sets stop helping detectably at ~11 fractional sets per session. The 3 sets come from the plan (R-15), not from evidence.
4. **Wilson 2012 "interference is mostly lower-body" is not in the abstract.** The abstract says running interferes and cycling does not.
   Now labelled as inference. Schumann 2022 is now linked to the published paper instead of the preprint.
5. **Bicep curl card:**
   - "Hammer curl = more brachioradialis" was removed. Kleiber 2015 found no difference between neutral and supinated grips.
   - "Indirect sets count half for hypertrophy" was reworded. The 0.5 is a counting model in the meta-regressions, not a measured result.
   - The Climbing Doctor article is by a physical-therapy student, so it is now marked as a weak source, used for context only.
   - "Nippard sometimes does bottom-half curls": his quote says he *only* does them that way.
   - "His programs assume no extra sport" had no source and was removed.
6. **Leg press:**
   - Larsen 2025's ROM result was measured on a **45°** press, not a horizontal one. A caveat is added.
   - The "+2.5–5 kg once >12 reps" rule was the study's own protocol. It is not StrengthLog's advice.
7. **Chest fly:** the claim that Nippard said "flyes should be a regular part of chest work" was not in the source. It is replaced by
   his actual statement. The Solstad 2020 primary link is added. The "no tension in the top third" part is Henselmans' interpretation.
8. **Smaller fixes:**
   - Lateral-raise gap is 55 days, not ~7 weeks.
   - Bench gaps run 14–33 days, not 14–32.
   - Pushdown loads range 7.5–12.5 kg.
   - Plan slot references updated to the current plan (B#2a, B#2b, B#5, B#6).

## Remaining weak sources (kept, flagged)
- The Nippard "how hard to train" quote comes only via Fitness Volt, quoting his newsletter. No primary link was found.
- The Triage Method micro-progression article cites no research. It is used only as a practical tip, with no numbers taken from it.
- The Boostcamp Min-Max pages show week 1 only. That is enough for the rep and RPE claims. The BarBend and Fitness Volt tier-list summaries
  were cross-checked against the primary video titles.

## Not changed (outside scope)
- `methodology.md` §3 and §5 cite Nippard via a Boostcamp page (a secondary source). That should be audited separately.
