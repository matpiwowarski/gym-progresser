# Review: Workout A (Wednesday), second pass (2026-10-28)

- scope: the seven Workout A cards, including the bench card's Sunday use (B#1). Cards: `exercises/barbell-bench-press.md`, `weighted-pull-up.md`,
  `machine-chest-fly.md`, `cable-single-arm-lateral-raise.md`, `cable-single-arm-triceps-pushdown.md`, `machine-bicep-curl.md`, `machine-horizontal-leg-press.md`.
- trigger: Mateusz, "Everything we do in our workouts must be analysed thoroughly. Check whether anything needs fixing." This pass goes deeper than the source audit of 2026-10-25.
- inputs: `docs/product/training-plan.md`, PD-003…PD-011, `plans/2026-W44.md`, `methodology.md`, `data/raw/2026-10-25_hevy.csv` (re-analysed with `python3 -I`),
  `data/manual/2026-10-28.csv` (bench 4 × 6 @ 65 kg, RIR unknown, everything else skipped). Week (Q-14): climbing Mon + Fri, football Tue, Workout A Wed, Workout B Sun.
- method:
  - Technique cues were checked against **primary Nippard videos**, through their auto-generated transcripts on rosetta.to. Each quote was checked by asking which exercise it describes.
  - New research was opened at the abstract or full text: Martínez-Cava 2022, Wolf 2023, Pedrosa 2023, Singer 2024, Silva 2018, Paz 2017, Robbins 2010.
  - Every remaining `[convention]` tag was re-tried. Each card ends with `## Review 2026-10-28`.

## Verdict per exercise

| # | Exercise | Verdict | Main points |
|---|---|---|---|
| A#1 / B#1 | Bench Press (Barbell) | **changed card** + RECOMMENDED PLAN CHANGE (time, see 1) | Technique now from the primary video; full-ROM research added (Martínez-Cava 2022). B#1 updated to 4 × 8 @ 60 kg, warm-up 47.5 kg. Next Wednesday **65 kg × 7, 7, 6, 6** confirmed |
| A#2 | Pull Up (Weighted) | **changed card** + RECOMMENDED PLAN CHANGE (pair with bench, see 1) | Technique now from Nippard's pull-up video; dead-hang and "10 bodyweight reps first" disagreements stated. Timing (48 h after/before climbing) is acceptable. Target carries over: 4 × 4–6 @ +5 kg |
| A#3 | Chest Fly (Machine) | **changed card** | Cues from Nippard's fly video; ROM (Wolf 2023) and rest (Singer 2024) sourced. Target carries over: 3 × 8–12 @ 65 kg |
| A#4 | Single Arm Lateral Raise (Cable) | **changed card** + RECOMMENDED PLAN CHANGE (wording, see 3) | Cues and the upper bound of 20 reps now from Nippard. Last result 3.75 × 10, 10 is below the minimum of 12, so a re-entry rule was added |
| A#5 | Single Arm Triceps Pushdown (Cable) | **changed card** (sources only) | Lockout cue from Nippard 2023, rest sourced; no primary Nippard single-arm pushdown cue exists. Target carries over: 3 × 8–15 @ 10 kg |
| A#6 | Bicep Curl (Machine) | **changed card** (sources only) | Pedrosa 2023 backs "don't cut the stretched bottom"; Nippard's eccentric/anti-cheat cues and 8–20 range added; climbing timing updated. Target carries over: 3 × 8–12 @ 35 kg |
| A#7 | Leg Press Horizontal (Machine) | **changed card** + RECOMMENDED PLAN CHANGE (increment, see 4) | The card said "avoid Workout A the day before football", but Workout A is ~24 h **after** football. Rewritten with Silva 2018. Increment 5 → 2.5 kg. Target carries over: 3 × 8–12 @ 80 kg |

## Checks that found nothing to change
- **Order within Workout A.** Bench first protects priority #1. Pulling next suits the muscle-up goal. Isolations follow, and the leg press is last, so football fatigue
  cannot touch the priority lifts. Pressing muscles are not loaded by the sports (methodology §10).
- **Rep ranges / RIR.** All are inside both the research ranges and Nippard's own ranges:
  - bench 5–7 at ~81% e1RM; weighted pull-ups 4–6 (Nippard 5–10); fly 8–12 (Nippard 6–8 to 15–20);
  - raise 12–20 (Nippard 10–20+); pushdown 8–15; curl 8–12 (Nippard 8–20); leg press 8–12 (Nippard 10–12).
  - The RIR targets are lower on the climbing- and football-loaded lifts. That is still justified.
- **Rest.** Bench and weighted pull-up 3:00 (Schoenfeld 2016; CrossFit 2–3 min). Isolations 1:30–2:00 (Singer 2024: no appreciable gain beyond 90 s).
- **Warm-up (PD-008).** Bench 50 kg × 5 (77%), pull-up bodyweight × 3–5, leg press 50 kg × 6–8 (62.5%, inside §14's 60–75%). Isolations have none, because those muscles are already warm from the compounds.
- **Stall / deload / gap rules.** Unchanged. The carried-over targets are consistent with the gap rules:
  - fly and pushdown: 14–27 days since the last session, so the load is repeated;
  - curl, leg press and weighted pull-up: ≥28 days, and their start loads are ~10% under the last top sets.
- **Bench next Wednesday.** After 4 × 6 @ 65 kg, rule 2 gives +2 total reps on the earliest sets: **7, 7, 6, 6**. Then 4 × 7, then 67.5 kg.
  If 4 × 6 had been near failure, +2 reps could be too much, so the card now asks for RPE on set 4 in Hevy (Q-04).
- **Sunday 4 × 8 @ 60 kg.** Two estimates (Epley from e1RM 80 kg, and his own 65 kg ≈ 9–10RM) put it at RIR ~2–4, so it fits the RIR 2–3 target.

## Recommended plan changes (for Mateusz to decide)

1. **Pair bench (A#1) and weighted pull-ups (A#2) as antagonist sets on Wednesday.** Do a bench set, rest ~1:30, do a pull-up set, rest ~1:30, then the next bench set.
   Each exercise still gets ~3 min between its own sets. This saves ~12 min, which matters because 2026-10-28 was cut short after bench.
   - Why: alternating bench with a pull kept or raised bench volume in less time:
     - bench press + seated row, 10RM, 15 trained men: session bench volume load 1328 vs 1188 kg, with a smaller drop over the sets ([Paz 2017, JSCR 31(10):2777–2784](https://paulogentil.com/pdf/Volume%20Load%20and%20Neuromuscular%20Fatigue%20During%20an%20Acute%20Bout%20of%20Agonist-antagonist%20Paired-set%20Versus%20Traditional-set%20Training.pdf));
     - bench press + bench pull at 4RM, 16 trained men: more volume load and more efficient ([Robbins 2010, JSCR, PMID 20847705](https://read.qxmd.com/read/20847705/the-effect-of-an-upper-body-agonist-antagonist-resistance-training-protocol-on-volume-load-and-efficiency)).
   - Limits: these are acute single-session studies with rows/pulls, not weighted pull-ups. Logistics: a pull-up bar is needed near the bench.
     Sunday already uses the same pairing (pull-up + dip, PD-006).
   - Fallback when short on time **[convention]**: do A#1 + A#2 (paired) first, then A#3, and drop the rest.
2. **Sunday bench (B#1): remove "if set 1 feels like RIR ≥4, +2.5 kg on sets 2–4".** That turns the volume day back into a pyramid, against the plan's straight-set rule (methodology §15).
   Instead, adjust reps, not load: if set 1 is RIR ≤1, stop sets 2–4 at 6–7 and use 57.5 kg next Sunday. Otherwise follow Wednesday's load (PD-004). Source: methodology §15 (Angleri 2017: pyramids are no better); the rule itself is a [convention].
3. **Lateral raise (A#4) target wording for next Wednesday: "3 × 3.75 kg, aim 10–15 (re-entry)"** instead of 12–20.
   Why: his last session (2026-10-13, after a 55-day gap) gave 3.75 × 10, 10, and next Wednesday is another 22-day gap. Below-minimum results after a gap do not count (methodology §7).
   Dropping to 2.5 kg would be −33%, to a load he did for 15 reps in July. [convention], card re-entry rule.
4. **Leg press (A#7) "Next step": all 3 × 12 → 82.5 kg (+2.5 kg), not 85 kg.**
   Why: +5 kg on 80 kg is 6.25%, above the ~5% relative-jump limit in methodology §4. 2.5 kg steps exist on this machine (his history). Larsen 2025 used 2.5–5 kg steps.
5. *(Optional, small)* **Leg press rest 2:30 → 2:00.** Nippard rests ≤2 min on the leg press ([leg-day video](https://www.youtube.com/watch?v=8zWDuWKdBZU)).
   No appreciable extra hypertrophy was detected beyond 90 s ([Singer 2024](https://frontiersin.org/journals/sports-and-active-living/articles/10.3389/fspor.2024.1429789/abstract)).

Not recommended now (watch item): moving the leg press to Sunday to get further from Tuesday football. After competitive matches, residual fatigue lasts up to 72 h
([Silva 2018, Sports Med 48(3):539–583](https://research-repository.uwa.edu.au/en/publications/acute-and-residual-soccer-match-related-fatigue-a-systematic-revi/)).
At RIR 2–3, as the last exercise, the cost is noisier leg-press numbers, not risk. Reconsider if it stalls.

## Remaining `[convention]` items (no source found, kept)
These are machine settings, tempo numbers (~2 s eccentrics), exact rep-range bounds and increments, stall/deload/gap thresholds, the bench RIR estimates from his data, and the re-entry rule.
No study gives exact numbers for these. The research gives ranges, and each card states its rationale.

## Not changed (outside scope)
- `methodology.md` §14 and `goals/flat-bench-press.md` may still show the Sunday bench at 57.5 kg / warm-up 45 kg. They now differ from the bench card (60 kg / 47.5 kg).
- `methodology.md` §10 still describes R-18 as "boulders 1× + rope climbing 1×". Q-14 says climbing Mon + Fri.
- `plans/2026-W44.md` and Hevy routine: items 1–5 above need the parent session.

## New sources used
- Martínez-Cava 2022, JSCR 36(1):10–15, full vs partial ROM bench. https://www.pubmed.gov/31567719/
- Wolf 2023, IJSC 3(1), partial vs full ROM meta-analysis. https://journal.iusca.org/index.php/Journal/article/view/182
- Pedrosa 2023, Sports (Basel) 11(2):39, initial vs final ROM curl. https://pmc.ncbi.nlm.nih.gov/articles/PMC9960616
- Singer 2024, Front Sports Act Living, rest intervals and hypertrophy. https://frontiersin.org/journals/sports-and-active-living/articles/10.3389/fspor.2024.1429789/abstract
- Silva 2018, Sports Med 48(3):539–583, soccer match fatigue. https://research-repository.uwa.edu.au/en/publications/acute-and-residual-soccer-match-related-fatigue-a-systematic-revi/
- Paz 2017, JSCR 31(10):2777–2784; Robbins 2010, JSCR (PMID 20847705): paired sets.
- Jeff Nippard primary videos (transcripts on rosetta.to):
  - bench technique: vcBig73ojpE
  - pull-ups: Hdc7Mw6BIEE
  - cable fly: -EIhKMDSjBY
  - side delts: v_ZkxWzYnMc and IdNOahFD450
  - push workout 2023: c3pbe3qzatQ
  - triceps: popGXI-qs98
  - biceps: i1YgFZB6alI
  - leg day 2023: 8zWDuWKdBZU
