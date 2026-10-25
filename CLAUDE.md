# CLAUDE.md

Instrukcje dla Claude Code pracującego w tym repozytorium.

## Kontekst
gym-progresser to **lokalna** aplikacja webowa planująca kolejny trening siłowy na podstawie historii
z plików CSV, planu treningowego i wiedzy o progresji. Właściciel: Mateusz, pisze po polsku.
Pełne wymagania: `docs/product/requirements.md`.

## Gdzie co zapisywać
- Wymaganie, zmiana zakresu, decyzja „co ma robić aplikacja” → `docs/product/` (wymagania, `decisions/PD-XXX-*.md`).
- Decyzja „jak to zbudować” (stack, format danych, algorytm) → `docs/tech/adr/XXXX-*.md` (skill `record-decision`).
- Zasady kodu → `docs/tech/conventions.md`. Architektura → `docs/tech/architecture.md`.
- Wiedza o ćwiczeniach → `gym-researcher/exercises/<slug>.md` (agent `gym-researcher`, skill `research-exercise`).
- Nierozstrzygnięte kwestie → `docs/product/open-questions.md`. Nie zgaduj, dopisz pytanie.

## Twarde zasady
1. **`data/raw/` jest tylko do dopisywania.** Nowy CSV dodajesz jako nowy plik, istniejących nie edytujesz
   ani nie usuwasz. Pilnuje tego hook `.claude/hooks/protect_raw_data.py`.
2. Wszystko, co w `data/processed/`, musi dać się odtworzyć z `data/raw/` jednym poleceniem.
3. Aplikacja działa wyłącznie lokalnie: żadnych zewnętrznych usług w runtime, żadnego wysyłania danych treningowych.
4. Zalecenia progresji muszą mieć uzasadnienie: dane historyczne + źródło z `gym-researcher/` (z linkiem).
5. **Jeden główny branch `main`, bez PR-ów.** Gdy fragment pracy jest gotowy: od razu commit i push na `main`,
   bez pytania o zgodę, i pracuj dalej. Commituj małymi porcjami, jak najczęściej.
6. Dokumentacja po polsku; kod, identyfikatory i komunikaty commitów po angielsku.

## Skills
- `import-training-csv`: przyjęcie nowego pliku CSV z treningu.
- `plan-next-workout`: zaplanowanie kolejnego treningu.
- `research-exercise`: zbudowanie/odświeżenie karty ćwiczenia w `gym-researcher/`.
- `record-decision`: zapis decyzji produktowej (PD) lub technicznej (ADR).
