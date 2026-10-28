# Bicep Curl (Machine)

- slug: `machine-bicep-curl`
- CSV aliases: `Bicep Curl (Machine)` (Hevy). Different exercises: `Preacher Curl (Machine)`, `Preacher Curl (Dumbbell)`.
- last updated: 2026-10-28
- general rules: [methodology.md](../methodology.md)

## Technique
*Cues are coaching practice **[convention]** unless linked.*
- Elbows aligned with the machine's pivot, upper arms flat on the pad, seat at the same setting every session.
- Full range: from almost straight arms (control the stretch, ~2 s down) to full flexion without lifting the elbows off the pad.
  **Do not cut the bottom:** training the first part of the curl (elbow 0–68°, the stretched part) grew the biceps more at 70% of its length (CSA, p = 0.001) and raised full-ROM 1RM more
  than training the last part (68–135°) ([Pedrosa 2023, Sports (Basel)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9960616); 19 untrained women, one arm per condition, 8 wk, 3×/week; no full-ROM group).
  Full ROM is slightly better than partial ROM on average ([Wolf 2023](https://journal.iusca.org/index.php/Journal/article/view/182)). The ~2 s tempo is **[convention]**.
- Control the eccentric: "the eccentric is just as or more important than the concentric" (Nippard, [*How To Build Huge Biceps*](https://www.youtube.com/watch?v=i1YgFZB6alI), 2018, via
  [transcript](https://rosetta.to/u/jeffnippard/how-to-build-huge-biceps-optimal-training-explained)). Wrist neutral, no curling in.
- No swinging or leaning back: going too heavy leads to "progressive cheating" where other muscles take over (same video).

## Common mistakes
- Cutting the bottom (stretched) part of the range to lift more (the part that grew the biceps most in Pedrosa 2023).
- Elbows misaligned with the pivot (elbow discomfort, shifting tension).
- Grinding to failure every set while also climbing twice a week (see recovery note).

## Alternatives
| Alternative | When to choose it |
|---|---|
| Machine preacher curl | Nippard S tier ([Fitness Volt](https://fitnessvolt.com/jeff-nippard-ranks-best-and-worst-bicep-exercises/), [video](https://www.youtube.com/watch?v=GNO4OtYoCYk)); stable, emphasises the stretch |
| Dumbbell preacher curl | No machine; already in Mateusz's history (16 sets in his data) |
| Hammer / neutral-grip curl | Elbow irritation from climbing: a pain-guided swap to keep training **[convention]**. (Removed: "more brachioradialis": EMG shows brachioradialis activity does not differ between neutral and supinated grips, only pronated is higher, [Kleiber 2015](https://frontiersin.org/journals/physiology/articles/10.3389/fphys.2015.00215/full)) |

## Rep range and intensity

| | Reps per set | Why |
|---|---|---|
| Minimum | 8 | below 8: drop one step **[convention]** |
| Optimal range | 8–12 | hypertrophy; similar growth across loads when sets are hard ([Schoenfeld 2017](https://vuir.vu.edu.au/42281/), [SBS](https://www.strongerbyscience.com/?p=57109)). Nippard recommends "a relatively higher rep zone around 8 to 20 reps" with light to moderate loads for biceps (video above); 8–12 is the lower part of it. Preferring moderate loads for the elbows is **[convention]** (no study checked) |
| Maximum | 12 | all 3 sets at 12 → +2.5 kg **[convention]**; 8–12 overrides the 10–15 isolation default because a 2.5 kg step is ~7% |
| Target RIR | 2 (last set 1) | **[convention]** not to failure: elbow flexors already get heavy weekly load (see below); failure adds only a trivial benefit ([Refalo 2023](https://openrepository.aut.ac.nz/items/78679612-6ff4-4d00-95d1-7920d072a760/full)) |

Strength vs. hypertrophy: biceps size/strength helps pull-ups and the muscle-up pull, but this is an accessory; avoid fatigue that
hurts pull-up quality.

**Recovery (R-18).** Elbow flexors are loaded by weighted pull-ups (A#2), pull-ups (B#2a), lat pulldown (B#4), iso-lateral row (B#3),
behind-the-back curl (B#5) plus **bouldering 1×/week and rope climbing 1×/week**. In the dose-response meta-regressions an indirect set
is counted as 0.5 ("fractional" method; [Pelland 2026](https://pubmed.ncbi.nlm.nih.gov/41343037/),
[Remmert/Pelland 2025 preprint](https://sportrxiv.org/index.php/server/preprint/view/537)). That is a counting model, not a measured
"half the growth"; even so, weekly biceps volume is high. Climbing's repeated elbow bending, especially with a pronated grip, is described
as a cause of brachialis overuse without adequate rest ([The Climbing Doctor](https://theclimbingdoctor.com/brachialis-tendinopathy-in-climbers/);
written by a physical-therapy student, not peer-reviewed: **weak source, used for context only**).
**[convention]** Hence: keep 3 sets, RIR 2, no failure or intensity techniques; if the front of the elbow hurts, hold or reduce the weight
("let pain be your guide", same article), try a neutral grip or drop the exercise for a week. Avoid curling the day before climbing if the schedule allows. Current week (Q-14): climbing Mon + Fri, so Wednesday's curls are ~48 h after and ~48 h before climbing: acceptable.

## Progression
Double progression with straight sets (thresholds **[convention]**, methodology §3):
1. Add reps until all 3 sets reach 12 at RIR ≤ 2 → +2.5 kg, aim 8+.
2. First set below 8 after the increase → back to the previous weight.
3. Elbow pain or a bad day after climbing: repeat the last weight, not counted as a stall.

Start point **[convention]**, from his data (last 2026-08-26: 35×12, 40×6, 37.5×6; 2-month gap since): **3 × 35 kg**, aim 10–12. Then 37.5 kg once 3×12 is done.

```yaml
progression:
  method: double_progression
  rep_range: [8, 12]
  sets: 3
  target_rir: 2
  increment_kg: 2.5            # steps seen: 20, 22.5, 25, 27.5, 30, 35, 37.5, 40
  stall_sessions: 3            # [convention] methodology §6
  on_stall: deload_10_percent  # [convention] methodology §6
  plan_position: "A#6"
```

## Mateusz's history
Source: `data/raw/2026-10-25_hevy.csv`, 8 sessions, 24 sets (2026-05-27 to 2026-08-26), all `normal`, pyramid loading.
- Middle set rose from 30×10 to 35×12 (May → July): real progress. Top set 40 kg stays at 3–8 reps; 37.5×6–7 is the ceiling.
- Best: 35×12 (several), 40×8 (2026-07-29, 2026-08-19).
- No sessions after 2026-08-26 (exercise missing on 2026-09-10, 10-13, 10-20): expect some detraining (interpretation), restart at 35 kg.
- No scale anomalies.

## Equipment and anomaly notes
- Selectorized stack, 2.5 kg steps (~7% of 35 kg). Machine curls differ a lot between brands (cam profile); a different gym's
  "35 kg" is not comparable (R-11) **[convention]**.

## Jeff Nippard's take
- Ranks the **machine preacher curl S tier**; *"I only do these in the bottom half of the range to emphasize the stretch more"*
  ([video "The Best And Worst Biceps Exercises"](https://www.youtube.com/watch?v=GNO4OtYoCYk); [Fitness Volt summary](https://fitnessvolt.com/jeff-nippard-ranks-best-and-worst-bicep-exercises/)). A plain (non-preacher) machine curl is not ranked.
- Min-Max, week 1: EZ-bar preacher curl (Day 1) and Bayesian curl (Day 5), each 2 × 6–8 @9/@10 ([Boostcamp](https://www.boostcamp.app/users/p1xXzM-jeff-nippards-min-max)).
- Research check: his effort advice is consistent with Robinson 2024 / Refalo 2023 (failure is not required). His bottom-half partials fit
  Pedrosa 2023 (the stretched half beat the shortened half) and the Wolf 2023 subgroup (possible benefit of long-length partials, not significant).
  Neither compared bottom-half partials with **full** ROM, so the card keeps full range, which includes the stretched part. We deviate on purpose: RIR 2 instead of failure, because of
  Mateusz's climbing load **[convention]**.

## Sources
- Schoenfeld BJ et al. 2017, JSCR: low vs. high load. https://vuir.vu.edu.au/42281/ ; summary https://www.strongerbyscience.com/?p=57109
- Refalo MC et al. 2023, Sports Medicine: proximity to failure. https://openrepository.aut.ac.nz/items/78679612-6ff4-4d00-95d1-7920d072a760/full
- Robinson ZP et al. 2024, Sports Medicine: proximity to failure. https://lida.sport-iat.de/ta/Record/4089104?lng=en
- Remmert JF, Pelland JC et al. 2025, SportRxiv preprint: volume, fractional counting. https://sportrxiv.org/index.php/server/preprint/view/537
- Pelland JC et al. 2026, Sports Med 56:481-505: weekly volume/frequency, fractional counting. https://pubmed.ncbi.nlm.nih.gov/41343037/
- Kleiber T et al. 2015, Front Physiol 6:215: biceps/brachioradialis EMG by hand position. https://frontiersin.org/journals/physiology/articles/10.3389/fphys.2015.00215/full
- Singer A et al. 2024, Front Sports Act Living: inter-set rest and hypertrophy. https://frontiersin.org/journals/sports-and-active-living/articles/10.3389/fspor.2024.1429789/abstract
- The Climbing Doctor (PT-student article, weak, context only): brachialis tendinopathy in climbers. https://theclimbingdoctor.com/brachialis-tendinopathy-in-climbers/
- Pedrosa GF et al. 2023, Sports (Basel) 11(2):39: initial vs final ROM arm curl. https://pmc.ncbi.nlm.nih.gov/articles/PMC9960616 (PubMed https://pubmed.ncbi.nlm.nih.gov/36828324/)
- Wolf M et al. 2023, IJSC 3(1): partial vs full ROM meta-analysis. https://doi.org/10.47206/ijsc.v3i1.182
- Jeff Nippard: biceps technique 2018 https://www.youtube.com/watch?v=i1YgFZB6alI (transcript https://rosetta.to/u/jeffnippard/how-to-build-huge-biceps-optimal-training-explained) ; biceps ranking https://www.youtube.com/watch?v=GNO4OtYoCYk ; Min-Max https://www.boostcamp.app/users/p1xXzM-jeff-nippards-min-max

## Source audit (2026-10-25)
Each source was opened and checked against the claim.

| Claim | Verdict | Change |
|---|---|---|
| Similar growth across loads when sets are hard (Schoenfeld 2017, SBS) | supported | none |
| Failure adds only a trivial benefit (Refalo 2023) | supported | none |
| "Moderate loads keep joint stress low" | convention | no source found; tagged |
| "Indirect sets count roughly half for hypertrophy" | corrected | it is the meta-regressions' counting model (Pelland 2026 added), not a measured effect |
| Climbing causes brachialis overuse (The Climbing Doctor) | corrected | author is a PT student, not clinical/peer-reviewed; marked weak, context only |
| Hammer curl = "more brachioradialis" | removed | Kleiber 2015: neutral ≈ supinated; swap kept as pain-guided convention |
| Nippard: machine preacher S tier | supported | primary video verified |
| Nippard "sometimes" does bottom-half partials | corrected | his quote: "I only do these in the bottom half" |
| Nippard Min-Max preacher/Bayesian 6–8 @9/@10 | supported | days/sets added |
| "His programs assume no extra sport"; "range advice matches Robinson/Refalo" | removed | not in any source |
| Plan references (pull-ups B#1, BtB curl B#6) | corrected | current plan: B#2a, B#5 |
| Range 8–12, RIR 2, +2.5 kg, stall 3, deload 10%, start 35 kg, recovery rules | convention | tagged |
| History: 8 sessions/24 sets, 30×10 → 35×12, best 40×8 | supported (his data) | 40×8 also on 2026-08-19 added |

## Review 2026-10-28

Second, deeper pass (`../audits/2026-10-28-review-wednesday.md`).

| Area | Finding | Change |
|---|---|---|
| Technique / ROM | "Do not cut the bottom" and Nippard's partials were unchecked | Pedrosa 2023 (stretched half > shortened half, untrained women) and Wolf 2023 added; Nippard eccentric and anti-cheating cues from his primary biceps video. Pad/pivot setup and ~2 s tempo stay [convention] |
| Rep range | 8–12 | Inside Nippard's 8–20 for biceps; kept |
| Interference | Text assumed rope climbing on an unknown day | Updated for climbing Mon + Fri: Wednesday is 48 h from both; RIR 2 (no failure) kept because of weekly elbow-flexor load |
| Next target | Skipped on 2026-10-28; 70 days since 2026-08-26 | Carries over: **3 × 8–12 @ 35 kg**, RIR 2. 35 kg ≈ −10% of his last 37.5–40 kg sets, consistent with the ≥28-day restart rule |
| Rest 1:30, increment, stall rules | Still sensible (Singer 2024: no detectable benefit beyond 90 s) | No change |
