# Manual workout logs

Sessions reported by Mateusz in chat before a Hevy export containing them is uploaded.
Append-only, same rules as `raw/`. When a later Hevy export in `raw/` contains the same session, the export wins
and the manual entry is only used to cross-check it.

Columns: `date, workout, exercise_title, set_index, set_type, weight_kg, reps, rir, note`
(`exercise_title` uses Hevy names; `rir` empty if not reported).
