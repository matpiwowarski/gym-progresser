# Chest Fly (Machine)

- slug: `machine-chest-fly`
- CSV aliases: `Chest Fly (Machine)` (Hevy). Related but different: `Iso-Lateral Horizontal Bench Press`, `Chest Press (Machine)`.
- last updated: 2026-10-28
- general rules: [methodology.md](../methodology.md)

## Technique
Nippard's fly cues come from his cable-fly video *The Best Way To Isolate The Chest For Growth* ([video](https://www.youtube.com/watch?v=-EIhKMDSjBY), 2019-04-16;
checked via the auto-generated [transcript](https://rosetta.to/u/jeffnippard/the-best-way-to-isolate-the-chest-for-growth-upper-chest-focus)). They transfer to the machine because the movement is the same (horizontal adduction).
- Seat height so the handles are at mid-chest (**[convention]**, machine-specific; no source gives a seat rule).
- Shoulder blades "retracted and depressed", as in a bench press; do not let the shoulders roll forward [Nippard].
- Keep the elbow angle "pretty much constant" so the triceps stay out; the fly is "bringing your arm across your body" [Nippard].
- Start from a position where you feel a slight stretch in the pecs; the most common error is "not controlling the movement well" [Nippard].
  Control the eccentric into a deep but pain-free stretch; ~2 s is a **[convention]** (no number in the source).
- Do not shorten the stretched end. Full ROM is slightly better than partial ROM on average, and partials at **long** muscle lengths *may* help hypertrophy
  (SMD −0.28, 95% CI −0.81 to 0.16, not significant) ([Wolf 2023 meta-analysis, IJSC](https://journal.iusca.org/index.php/Journal/article/view/182)).
  No fly-specific ROM trial was found, so the card keeps full ROM with the emphasis on the stretch.
- Same seat and handle settings every session (write them in the Hevy exercise note), otherwise loads are not comparable.

## Common mistakes
- Turning it into a press (bending/straightening the elbows): more triceps, less pec.
- Cutting the stretch short to move more weight; shoulders protracting at the end.
- Ramping to a heavy top set every session (Mateusz's current pattern, see history): makes progress hard to read.

## Alternatives
| Alternative | When to choose it |
|---|---|
| Seated cable fly | Machine busy or different gym; Nippard ranks it S tier (constant tension, easy small increments) |
| Pec deck (pad version) | Same pattern; Nippard A tier ([BarBend](https://barbend.com/news/jeff-nippard-ranks-chest-exercises-for-hypertrophy/)); 1:1 swap **[convention]** |
| Dumbbell fly | No machines; Nippard A tier. Lower pec EMG than the bench press in most phases ([Solstad 2020, JSSM](https://www.jssm.org/jssm-19-645.xml-abst)); the loss is near the top, where the fly's moment arm vanishes ([Henselmans' analysis](https://mennohenselmans.com/bench-press-vs-flys/), coach interpretation) |

## Rep range and intensity

| | Reps per set | Why |
|---|---|---|
| Minimum | 8 | below 8 on the first set: weight too heavy, drop one step **[convention]** |
| Optimal range | 8–12 | hypertrophy accessory for the bench press; loads ≥ ~30% 1RM grow muscle similarly when sets are hard ([Schoenfeld 2017](https://vuir.vu.edu.au/42281/), [SBS summary](https://www.strongerbyscience.com/?p=57109)). Nippard uses 6–8 (Min-Max pec deck) up to 15–20 (cable flyes, video above), so 8–12 sits inside his span |
| Maximum | 12 | all 3 sets at 12 → add weight **[convention]**: overrides the methodology's 10–15 isolation default so that a 2.5 kg step (~4% of 65 kg) is reachable |
| Target RIR | 1–2 (last set 0–1) | growth improves closer to failure, strength does not depend on it ([Robinson 2024](https://lida.sport-iat.de/ta/Record/4089104?lng=en)); failure itself adds only a trivial benefit ([Refalo 2023](https://openrepository.aut.ac.nz/items/78679612-6ff4-4d00-95d1-7920d072a760/full)) |

Strength vs. hypertrophy: the fly is not a strength test; its job is pec hypertrophy that supports the bench press.
Low-risk machine, so near-failure work is safe, but it comes after 4 sets of bench and 4 of weighted pull-ups, so keep it at 3 sets
without extra intensity techniques. The 3 sets are fixed by Mateusz (R-15). Note: per-session volume does show diminishing returns,
but the point where more sets stop helping detectably is ~11 fractional sets per session for hypertrophy
([Remmert/Pelland 2025 preprint](https://sportrxiv.org/index.php/server/preprint/view/537)), far above 3, so this is **not** a reason to stop at 3.

**Rest 2:00** (plan). Inter-set rest >60 s gave a small hypertrophy benefit, with no appreciable difference beyond 90 s
([Singer 2024, Bayesian meta-analysis, Front Sports Act Living](https://frontiersin.org/journals/sports-and-active-living/articles/10.3389/fspor.2024.1429789/abstract)), so 1:30–2:00 is enough.

## Progression
Double progression with **straight sets** (same weight for all 3 sets). Thresholds below are **[convention]** (methodology §3):
1. Add reps until all 3 sets reach 12 at RIR ≤ 1 → next session +2.5 kg, aim for 8+.
2. If the first set falls below 8 after an increase → go back to the previous weight and keep adding reps.
3. Bad day (reps clearly below last time): keep the weight, do not count it as a stall unless repeated.
Rep and load progression give similar hypertrophy ([Plotkin 2022](https://peerj.com/articles/14142)), so adding reps is real progress.

Start point (from Mateusz's data, 2026-10-13: 60×10, 65×10, 70×5): **3 × 65 kg**, aim 10+ reps **[convention]**: the heaviest load he did for 10 reps.

```yaml
progression:
  method: double_progression
  rep_range: [8, 12]
  sets: 3
  target_rir: 1
  increment_kg: 2.5            # smallest step seen in history (65, 67.5, 70, 72.5)
  stall_sessions: 3            # [convention] methodology §6
  on_stall: deload_10_percent  # [convention] methodology §6
  plan_position: "A#3"
```

## Mateusz's history
Source: `data/raw/2026-10-25_hevy.csv`, 16 sessions, 47 sets, all `normal` sets, ascending (pyramid) loads within a session.
- Home-gym sessions (12, 2026-04-29 to 2026-10-13): typical 60×10–12, 65×7–10, 70×4–8. Since July the top set at 70 kg has
  not moved past 8 reps → effectively a **3-month stall** caused by ramping without a rule.
- 2026-04-29 (65/80/87.5 ×6) and 2026-06-24 (80×8, 72.5×6) are heavier than anything later; likely a different seat/handle
  setting or shorter ROM. Treat as suspect, do not use as the baseline.
- **Anomalies (different scale):** 2026-04-08 (20–25 kg, note "Skala KTW fabryka formy (nie wiem ile kg)"),
  2026-04-26 (15–25 kg), 2026-05-17 (15–27.5 kg, "Rozruchowy trening"), 2026-09-10 (20–25 kg). All are ~30–40% of the usual
  load. Only 04-08 is confirmed by a note; the others match the same scale and should be tagged as the KTW gym (Q-03).

## Equipment and anomaly notes
- Selectorized machine, 2.5 kg steps at the home gym (from his data). Other gyms' machines use different cams/scales: a load < 50% of the
  rolling median is treated as a different machine, not regression (R-11) **[convention]**: his KTW sessions sit at ~30–40%, a real regression would not halve the load. Keep such sessions out of progression.
- Different machine = different exercise for planning; if Mateusz trains at KTW again, plan from KTW history only.

## Jeff Nippard's take
- Ranks seated cable flyes **S tier**, pec deck and dumbbell flyes **A tier** for chest hypertrophy, and says the bulk of a
  hypertrophy chest workout should be A-tier movements ([video "The Best And Worst Chest Exercises"](https://www.youtube.com/watch?v=fGm-ef-4PVk);
  [BarBend summary](https://barbend.com/news/jeff-nippard-ranks-chest-exercises-for-hypertrophy/)). (Earlier wording "flyes should be a regular part of chest work" was not in the source.)
- His Min-Max program (week 1, Day 1): pec deck 2 × 6–8 at @9 then @10 (last set to failure)
  ([Boostcamp program page](https://www.boostcamp.app/users/p1xXzM-jeff-nippards-min-max); a licensed copy of his program, week 1 visible).
  For intermediates: *"Take the majority of your working sets to one or two RIR. On low-risk exercises, take the final set to failure"*
  ([Fitness Volt](https://fitnessvolt.com/jeff-nippard-how-hard-should-you-train/), quoting his newsletter; **weak secondary source**, no primary link found).
- Agreement with research: yes on effort (Robinson 2024, Refalo 2023). His 6–8 is lower than our 8–12; both are inside the
  effective range (Schoenfeld 2017). We use 8–12 because 2.5 kg on ~65 kg is a ~4% jump, easier to earn with a wider range.

## Sources
- Schoenfeld BJ et al. 2017, JSCR 31(12): low vs. high load meta-analysis. https://vuir.vu.edu.au/42281/ ; summary https://www.strongerbyscience.com/?p=57109
- Robinson ZP et al. 2024, Sports Medicine: proximity to failure dose-response. https://lida.sport-iat.de/ta/Record/4089104?lng=en
- Refalo MC et al. 2023, Sports Medicine 53: proximity to failure and hypertrophy. https://openrepository.aut.ac.nz/items/78679612-6ff4-4d00-95d1-7920d072a760/full
- Plotkin D et al. 2022, PeerJ 10:e14142: load vs. rep progression. https://peerj.com/articles/14142
- Remmert JF, Pelland JC et al. 2025, SportRxiv preprint: per-session volume. https://sportrxiv.org/index.php/server/preprint/view/537
- Solstad TE et al. 2020, J Sports Sci Med 19:645-651: bench vs. fly EMG. https://www.jssm.org/jssm-19-645.xml-abst ; coach analysis https://mennohenselmans.com/bench-press-vs-flys/
- Wolf M et al. 2023, IJSC 3(1): partial vs full ROM meta-analysis. https://doi.org/10.47206/ijsc.v3i1.182
- Singer A et al. 2024, Front Sports Act Living: inter-set rest and hypertrophy. https://frontiersin.org/journals/sports-and-active-living/articles/10.3389/fspor.2024.1429789/abstract
- Jeff Nippard: cable fly technique https://www.youtube.com/watch?v=-EIhKMDSjBY (transcript https://rosetta.to/u/jeffnippard/the-best-way-to-isolate-the-chest-for-growth-upper-chest-focus) ; chest ranking https://www.youtube.com/watch?v=fGm-ef-4PVk ; Min-Max https://www.boostcamp.app/users/p1xXzM-jeff-nippards-min-max ; effort https://fitnessvolt.com/jeff-nippard-how-hard-should-you-train/

## Source audit (2026-10-25)
Each source was opened and checked against the claim. Verdicts: supported / corrected / convention / removed.

| Claim | Verdict | Change |
|---|---|---|
| Loads ≥ ~30% 1RM grow muscle similarly when sets are hard (Schoenfeld 2017, SBS) | supported | the 30% figure is SBS's summary of the literature; repository page has metadata only |
| Hypertrophy improves closer to failure, strength does not depend on it (Robinson 2024) | supported | none (Sports Med 54:2209) |
| Failure adds only a trivial benefit (Refalo 2023) | supported | ES 0.19 for failure vs. non-failure; momentary failure ES 0.12, n.s. |
| Rep and load progression similar (Plotkin 2022) | supported | trained lifters, 8 wk, lower body only |
| "Hypertrophy benefits flatten with per-session volume" as reason for 3 sets | corrected | preprint puts the no-detectable-benefit point at ~11 fractional sets/session; 3 sets is a plan fact (R-15), not an evidence limit |
| Dumbbell fly: little tension in the top third (Solstad via Henselmans) | corrected | primary JSSM link added; abstract supports lower pec EMG in most phases, the "top third" part is Henselmans' interpretation |
| Nippard: cable fly S, pec deck A | supported | primary video title verified; dumbbell fly A added |
| Nippard: "flyes should be a regular part of chest work" | corrected | not in source; replaced with his "bulk should be A-tier movements" |
| Nippard Min-Max pec deck 6–8 @9/@10 | supported | Boostcamp week 1 checked |
| Nippard: most sets 1–2 RIR, last set to failure on low-risk lifts | supported (weak) | Fitness Volt quote of his newsletter; flagged as secondary |
| Rep range 8–12, min 8, start 3×65 kg, +2.5 kg, stall 3, deload 10% | convention | tagged, one-line rationale |
| < 50% of rolling median = different machine | convention | tagged with rationale from his data |
| Technique cues (seat height, 2 s eccentric) | convention | tagged as coaching practice |
| History: 16 sessions/47 sets, 70 kg top set ≤ 8 reps since July, KTW anomalies at ~30–40% | supported (his data) | re-counted from `data/raw/2026-10-25_hevy.csv` |

## Review 2026-10-28

Second, deeper pass (`../audits/2026-10-28-review-wednesday.md`).

| Area | Finding | Change |
|---|---|---|
| Technique | All cues were [convention] | Scapulae retracted/depressed, constant elbow angle, start from a slight stretch, control: now from Nippard's fly video (transcript). Seat height and ~2 s eccentric stay [convention] |
| ROM | No source for "deep stretch" | Wolf 2023: full ROM ≥ partial; possible (non-significant) benefit of long-length partials. No fly-specific trial |
| Rep range | 8–12 was only research-based | Nippard's own span (6–8 to 15–20) added; 8–12 inside it |
| Rest | 2:00 had no source | Singer 2024: >60 s small benefit, nothing detectable beyond 90 s |
| Order / interference | After bench + weighted pull-ups; pecs pre-fatigued, sports do not load pecs | No change |
| Next target | Skipped on 2026-10-28; 22 days since 2026-10-13 (14–27-day gap: repeat the load) | Carries over: **3 × 8–12 @ 65 kg**, RIR 1, rest 2:00 |
| RIR, increment, stall rules | Still sensible | No change |
