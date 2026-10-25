# ADR-0002: Potok danych raw → processed

- Data: 2026-10-25
- Status: przyjęta (zasada); format pochodny do ustalenia w ADR-0003
- Wymagania: R-04, R-05, PD-002

## Decyzja
1. Surowy CSV trafia do `data/raw/` bez modyfikacji.
2. Importer z adapterem dla danego formatu źródłowego normalizuje dane do wspólnego modelu
   (sesja → ćwiczenie → seria: data, ćwiczenie, ciężar kg, powtórzenia, opcjonalnie RPE/notatki).
3. Wynik zapisujemy w `data/processed/`. Importer jest idempotentny: ponowne uruchomienie daje ten sam wynik,
   duplikaty sesji z nakładających się eksportów są scalane.
4. Oznaczenia anomalii i potwierdzenia użytkownika (np. „to była inna siłownia”) trzymamy osobno od danych
   surowych, w pliku nadpisań, żeby przetrwały regenerację.

## Konsekwencje
Format źródłowy poznamy z pierwszego pliku (Q-01); dopiero wtedy powstanie adapter.
