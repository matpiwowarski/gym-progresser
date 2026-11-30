---
name: import-training-csv
description: Ingest a new training CSV file from Mateusz. Use when Mateusz uploads a .csv workout export or asks to update the data.
---

1. Save the file unchanged as `data/raw/YYYY-MM-DD_<source>.csv` (export date or the date of the last workout in the file).
   Never overwrite an existing file in `data/raw/`; on a name collision add the suffix `_2`.
2. If this is the first file of a given format: describe its columns in `data/README.md` ("Source formats" section)
   so later sessions can read it.
3. Regenerate the progress report: `python3 tools/progress_report.py`.
4. Check for new exercise names: map each one to a canonical `slug`. An unknown exercise from the plan → skill `research-exercise`.
5. Check the new sessions for anomalies (`gym-researcher/methodology.md`) and list suspicious ones for Mateusz (different gym/machine?).
6. Commit and push to `main`, then give a short summary: how many sessions were added, records, anomalies.
