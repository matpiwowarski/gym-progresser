# Review: Workout B (Sunday) cards, muscle-up goal and the 2026-11-01 targets, 2026-10-28

- Scope: `exercises/pull-up.md`, `weighted-chest-dip.md`, `machine-iso-lateral-row.md`, `cable-lat-pulldown.md`,
  `cable-behind-the-back-curl.md`, `cable-overhead-triceps-extension.md`, `machine-rear-kick.md`, `goals/muscle-up.md`
  (including the slot-0 technique block). The bench card is reviewed separately.
- Why: Mateusz asked for everything in the workouts to be analysed thoroughly. This is a second pass after the
  [2026-10-25 source audit](2026-10-25-sunday.md).
- Context: climbing Mon + Fri, football Tue; Workout B on Sunday ~48 h after Friday climbing and ~24 h before Monday climbing.
  Order (PD-006/PD-007): technique block → bench 4 × 8 @ 60 kg → pull-up 4 + weighted dip 3 superset → row → pulldown → curl → triceps → rear kick.
- Method: each new source was opened (WebFetch). For Nippard, primary video transcripts were used where they could be found
  (rosetta.to / tubescript auto-captions of his YouTube videos), replacing Fitness Volt / BarBend summaries. Target checks use
  `data/raw/2026-10-25_hevy.csv` and `data/manual/2026-10-28.csv`. Each card ends with a `## Review 2026-10-28` table.

## Verdicts per exercise

| # | Exercise | Proposed 1.11 target | Verdict | Main reason |
|---|---|---|---|---|
| 0 | Technique block (goal doc) | scap pulls 2 × 8, false-grip hangs 3 × 10–20 s, hollow 2 × 20–30 s | **Changed card** | Hollow body now sourced (kip uses a hollow/arch swing; more trunk activity in kipping; coach cues and doses). Doses stay labelled conventions. False-grip hangs marked lowest priority |
| 2a | Pull Up (explosive) | 4 × 6 fast C2B | **Changed card + RECOMMENDED PLAN CHANGE** | Range 5–8 → 3–6. Proposed target is above both coaching dosages and above his fresh, non-C2B 6,6,5,5 |
| 2b | Chest Dip (Weighted) | 3 × 7 @ +15 kg | **Changed card + RECOMMENDED PLAN CHANGE** | The only session with dips after bench (2026-10-18) gave +10 kg × 6, 6 |
| 3 | Iso-Lateral Row | 3 × 10 @ 65 kg | Changed card (sources only), **target OK** | Nippard primary: chest-supported machine row 3 × 10–12, squeeze shoulder blades |
| 4 | Lat Pulldown | 3 × 10 @ 47.5 kg | **Changed card + RECOMMENDED PLAN CHANGE (small)** | ~10–11RM at 47.5 kg, 14-day gap, third pull of the day → 3 × 9 |
| 5 | Behind the Back Curl | 3 × 12 @ 7.5 kg/arm | Changed card (sources only), **target OK** | Nippard primary setup cues added |
| 6 | Overhead Triceps Extension | 3 × 11 @ 15 kg | Changed card (correction), **target OK** | The "~40% more growth" figure is Nippard's own statement (2026-10-25 audit was wrong) |
| 7 | Rear Kick | 3 × 12 @ 42.5 kg | **Changed card + RECOMMENDED PLAN CHANGE (small)** | Nippard primary: 12–20 reps for kickbacks; range 10–15 → 12–20, so 3 × 15 |

## Recommended plan changes (for the parent session to present to Mateusz)

1. **Pull Up (B#2a): 4 × 6 → 4 × 4 fast chest-to-bar**, stop each set when a rep slows or misses the chest; log the C2B count in the Hevy note.
   - Why: on 2026-10-25 he did 6, 6, 5, 5 **fresh, as the first exercise, without a chest-to-bar standard**. On 1.11 they come after bench
     and in a superset, with a stricter height standard. 4 × 6 C2B would force slow reps, which defeats the power purpose.
   - Sources: Lattice power pull-ups "usually 2–4 reps", stop when velocity drops (https://latticetraining.com/blog/pull-up-workout-session-upper-body-strength-for-climbing.md);
     Antranik: chest-to-bar built with 5–8 sets of 1–3 reps, stop when range is lost (https://antranik.org/chest-to-bar/);
     Sánchez-Moreno 2020, JSCR 34(4):911–917: bodyweight pull-up training stopped at 25% velocity loss beat 50% (https://idus.us.es/handle/11441/162727).
   - Card rule now: range 3–6, at 4 × 6 raise the height standard.
2. **Chest Dip (Weighted) (B#2b): 3 × 7 @ +15 kg → 3 × 7 @ +10 kg** (+12.5 kg only if set 1 is clearly RIR ≥3).
   - Why: the one session with dips after bench (2026-10-18: bench 60×6, 65×6, 70×4, 65×8) gave bw×9, **+10×6, +10×6**. The +15 kg × 6–8
     sets in the history were all done with dips first. The plan's own note expects 1–2 fewer reps; the data show ~3–4.
   - Source: Mateusz's data (`data/raw/2026-10-25_hevy.csv`); PD-006 consequence (dips lose reps after the reorder);
     card rule `weighted-chest-dip.md` (min 6, double progression).
3. **Lat Pulldown (B#4): 3 × 10 → 3 × 9 @ 47.5 kg** (small).
   - Why: ramp data (50×8, 50×8 on 10-18; 50×10 once on 07-05) put 47.5 kg at roughly a 10–11RM; it is now the third pulling exercise;
     14 days since the last session. 3 × 10 would push sets 2–3 to ~RIR 0 against a target of RIR 2.
   - Source: methodology §7 (14–27 day gap: repeat, no progression required); `cable-lat-pulldown.md` (RIR 2 because of climbing);
     Nippard's 8–12 "sweet spot" for pulldowns (https://www.youtube.com/watch?v=O94yEoGXtBY).
4. **Rear Kick (B#7): 3 × 12 → 3 × 15 @ 42.5 kg** (small).
   - Why: card range changed to 12–20 (was a 10–15 convention). His top set was 50 × 12 with every set stopped at the Hevy target, so
     42.5 × 12 is likely ≥RIR 4.
   - Source: Nippard, glute kickback technique video, ~12–20 reps (https://www.youtube.com/watch?v=dJa_Nf4zdik).

Not changed (checked): Iso-Lateral Row 3 × 10 @ 65 kg, Behind the Back Curl 3 × 12 @ 7.5 kg, Overhead Triceps Extension 3 × 11 @ 15 kg,
the technique block doses, the superset itself, and the Sunday order.

## Order and interference in Workout B

- **Superset explosive pull-ups + weighted dips: keep it.** Agonist-antagonist supersets kept volume load (SMD 0.05 for all supersets) and gave
  more repetitions than traditional sets (SMD 0.68), with no difference in chronic strength or hypertrophy (Zhang 2025, *Sports Med* 55(4):953–975,
  https://pmc.ncbi.nlm.nih.gov/articles/PMC12011898). Paired bench pull / bench press sets (4 min between same-exercise sets) gave more
  volume than traditional sets (Robbins 2010, https://read.qxmd.com/read/20847705). 8 weeks of alternating pull/push training gave no worse
  bench-throw power than traditional sets (Robbins 2009, https://vuir.vu.edu.au/6797/). Limits: none of these tested explosive pull-ups,
  and Schoenfeld mentions an unpublished negative result for agonist-antagonist supersets (Nippard video https://www.youtube.com/watch?v=Ri0v5-osLCQ).
  Rule: if pull-up speed drops on sets 2–4, rest ~2 min after the dip set (~3:30 between pull-up sets) before dropping the superset;
  the PD-006 fallback (superset first, bench after) remains.
- **Bench before pull-ups:** keep. The bench loads mainly pressing muscles (methodology §10), the volume day is at RIR 2–3, and
  the pull-up sets are now short. Re-check after 2–3 sessions with C2B counts logged.
- **Bench before dips:** this is the real cost of PD-006: about 3–4 dip reps on 2026-10-18. Handled by a lower dip load, not by a reorder
  (bench is priority #1, R-13).
- **Pulling volume:** about 14 direct back sets/week (A#2 4, B#2a 4, B#3 3, B#4 3) plus two climbing days. Fine: diminishing, not negative,
  returns per weekly set (Pelland 2026, methodology §11), and the explosive sets are far from failure. Do not add sets. Watch Monday climbing
  (~24 h after): Lattice advises against pull-ups right before climbing (same-day advice; extrapolated). Keep all Sunday pulling at RIR ≥2.
  Note that Workout A on 2026-10-28 was bench only, so this week has fewer pulling sets than planned.

## Remaining [convention] items and why they stay

- Explosive pull-up: the top of the range (6) and the visual "slowdown ≈ RIR 3" mapping (no velocity device).
- Dips: elbows back and slightly out (not in Nippard's video or any source found).
- Row and pulldown: seat height, 1 s pause and 2 s eccentric (no source gives the numbers).
- Curl: staggered stance, weaker arm first. Triceps: stance and elbow cues (Nippard's ranking gives none). Rear kick: 1 s pause, lumbar cue.
- Rep ranges for the row (8–12), curl (8–15) and triceps (8–12) are consistent with Nippard's prescriptions but not set by them.
- Stall rules (3 sessions, −10% or −1 increment): methodology §6; no source defines a stall.
- Technique-block doses (2 × 8, 3 × 10–20 s, 2 × 20–30 s): the drills are sourced, the doses are not; kept low because the block is a warm-up and he climbs the next day.

## Sources added in this review
- Sánchez-Moreno 2020 (pull-up velocity loss training), JSCR 34(4):911–917: https://idus.us.es/handle/11441/162727
- Sánchez-Moreno 2017 (velocity as an indicator of effort in pull-ups): https://rio.upo.es/rest/api/core/item/11887d8f-624e-4eab-95dd-bdd7b62d720d/export/endnote
- Zhang 2025 (superset meta-analysis): https://pmc.ncbi.nlm.nih.gov/articles/PMC12011898
- Robbins 2009 (agonist-antagonist complex training): https://vuir.vu.edu.au/6797/ ; Robbins 2010 (paired sets volume): https://read.qxmd.com/read/20847705
- Williamson & Price 2021 (strict vs kipping vs butterfly pull-up EMG): https://research.stmarys.ac.uk/id/eprint/4703/1/Williamson-Price-2021.pdf
- Dinunzio 2017 (kipping vs standard pull-up, abstract): https://digitalcommons.wku.edu/ijesab/vol8/iss5/61
- Hollow body coaching: GMB https://gmb.io/hollow-body/ ; The Barbell Physio https://thebarbellphysio.com/keys-hollow-body-hold/ ; BarBend https://barbend.com/hollow-body-position-fitness/
- CrossFit ring training parts 2 and 3 (false grip): https://www.crossfit.com/essentials/crossfit-ring-training-part-2 , https://www.crossfit.com/essentials/crossfit-ring-training-part-3
- Jeff Nippard primary videos (transcripts): V-taper back https://www.youtube.com/watch?v=O94yEoGXtBY ; dips https://www.youtube.com/watch?v=yN6Q1UI_xkE ;
  pull workout 2023 https://www.youtube.com/watch?v=spKGN0XzErU ; biceps ranking https://www.youtube.com/watch?v=GNO4OtYoCYk ;
  triceps ranking https://www.youtube.com/watch?v=OpRMRhr0Ycc ; glute kickback https://www.youtube.com/watch?v=dJa_Nf4zdik ;
  glute ranking https://www.youtube.com/watch?v=3ryh7PNhz3E ; supersets with Schoenfeld https://www.youtube.com/watch?v=Ri0v5-osLCQ

## Remaining weak spots
- Transcripts are auto-captions read through third-party sites; wording may contain caption errors.
- No study tests explosive pull-ups in a superset, hollow-body transfer to the kip, or dip-after-bench rep loss (one session of his data).
- RIR is still not logged in Hevy, so all target checks infer effort from reps.
