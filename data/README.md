# Data

| Directory | Contents | Rules |
|---|---|---|
| `raw/` | Raw training CSV files: the **source of truth** (PD-002) | Append-only. Name: `YYYY-MM-DD_<source>.csv` |
| `manual/` | Sessions reported in chat before an export arrives | Append-only, see `manual/README.md` |
| `processed/` | Normalized data, if ever needed (ADR-0002); empty for now | Generated, reproducible from `raw/` |
| `plans/` | Unused placeholder | The plan lives in `docs/product/training-plan.md`; weekly targets in `/plans/` |

## Source formats

### Hevy ("workouts.csv" export)
First file: `raw/2026-10-25_hevy.csv` (35 workouts, 2026-04-01 to 2026-10-25, 752 sets).
One row = one set. The export contains the full history, so subsequent files will overlap (when reading them, deduplicate sessions by `start_time`).

| Column | Meaning | Notes |
|---|---|---|
| `title` | workout name | "Środa" (Wednesday), "Niedziela" (Sunday), but also "Szybki trening" (quick workout), "Evening workout 🏋️", etc. Name ≠ day of the week (e.g. "Środa" on a Tuesday). |
| `start_time`, `end_time` | workout start/end | format `Oct 25, 2026, 11:10 AM`, local time; from the 2026-12-29 export on the whole file uses `22 Dec 2026, 11:56` (24 h), so parsers must accept both; `start_time` identifies the session |
| `description` | workout description | empty so far |
| `exercise_title` | exercise name (Hevy, English) | variants are separate names, e.g. `Pull Up`, `Pull Up (Weighted)`, `Pull Up (Band)` |
| `superset_id` | superset id | empty so far |
| `exercise_notes` | exercise note | e.g. "Skala KTW fabryka formy (nie wiem ile kg)" (KTW Fabryka Formy gym scale, unknown kg): a signal of a different gym/machine |
| `set_index` | set number from 0 | |
| `set_type` | set type | only `normal` so far (Hevy also has `warmup`, `dropset`, `failure`) |
| `weight_kg` | weight | empty for bodyweight; for `(Weighted)` it is the added load; also empty in some `Pull Up (Weighted)` sets. From the 2026-11-04 export on, Hevy writes `0` instead of empty for these sets (also in older rows), so treat empty and `0` as "no added load" |
| `reps` | reps | |
| `distance_km`, `duration_seconds` | cardio | only `Stair Machine (Floors)` |
| `rpe` | RPE | empty so far (Q-04) |
