# Dane

| Katalog | Zawartość | Zasady |
|---|---|---|
| `raw/` | Surowe pliki CSV z treningów: **źródło prawdy** (PD-002) | Tylko dopisywanie. Nazwa: `RRRR-MM-DD_<źródło>.csv` |
| `processed/` | Dane znormalizowane dla aplikacji (ADR-0002) | Generowane, odtwarzalne z `raw/` |
| `plans/` | Plan treningowy A/B w postaci maszynowej | Wersja ludzka: `docs/product/training-plan.md` |

## Formaty źródłowe

### Hevy (eksport „workouts.csv”)
Pierwszy plik: `raw/2026-10-25_hevy.csv` (35 treningów, 2026-04-01 do 2026-10-25, 752 serie).
Jeden wiersz = jedna seria. Eksport zawiera całą historię, więc kolejne pliki będą się nakładać (importer scala duplikaty).

| Kolumna | Znaczenie | Uwagi |
|---|---|---|
| `title` | nazwa treningu | „Środa”, „Niedziela”, ale też „Szybki trening”, „Evening workout 🏋️” itd. Nazwa ≠ dzień tygodnia (np. „Środa” we wtorek). |
| `start_time`, `end_time` | początek/koniec treningu | format `Oct 25, 2026, 11:10 AM`, czas lokalny; `start_time` identyfikuje sesję |
| `description` | opis treningu | dotąd puste |
| `exercise_title` | nazwa ćwiczenia (Hevy, ang.) | warianty to osobne nazwy, np. `Pull Up`, `Pull Up (Weighted)`, `Pull Up (Band)` |
| `superset_id` | id superserii | dotąd puste |
| `exercise_notes` | notatka do ćwiczenia | np. „Skala KTW fabryka formy (nie wiem ile kg)”: sygnał innej siłowni/maszyny |
| `set_index` | numer serii od 0 | |
| `set_type` | typ serii | dotąd tylko `normal` (Hevy zna też `warmup`, `dropset`, `failure`) |
| `weight_kg` | ciężar | puste przy masie ciała; przy `(Weighted)` to obciążenie dodatkowe; puste też w części serii `Pull Up (Weighted)` |
| `reps` | powtórzenia | |
| `distance_km`, `duration_seconds` | cardio | tylko `Stair Machine (Floors)` |
| `rpe` | RPE | dotąd puste (Q-04) |
