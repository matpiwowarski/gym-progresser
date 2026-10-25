---
name: import-training-csv
description: Przyjmij nowy plik CSV z treningów Mateusza. Używaj, gdy Mateusz wrzuca plik .csv z treningu lub prosi o aktualizację danych.
---

1. Zapisz plik bez żadnych zmian w `data/raw/RRRR-MM-DD_<źródło>.csv` (data eksportu lub ostatniego treningu w pliku).
   Nigdy nie nadpisuj istniejącego pliku w `data/raw/`; przy kolizji nazwy dodaj sufiks `_2`.
2. Jeśli to pierwszy plik danego formatu: opisz kolumny w `data/README.md` (sekcja „Formaty źródłowe”),
   zamknij Q-01 w `docs/product/open-questions.md` i zgłoś potrzebę adaptera w importerze.
3. Gdy importer istnieje: uruchom regenerację `data/processed/` i testy.
4. Sprawdź nowe nazwy ćwiczeń: każdą zmapuj na kanoniczny `slug`. Nieznane ćwiczenie z planu → skill `research-exercise`.
5. Przejrzyj wynik detektora anomalii dla nowych sesji i wypisz Mateuszowi podejrzane sesje (inna siłownia/maszyna?).
6. Commit i push na `main`, potem krótkie podsumowanie: ile sesji doszło, rekordy, anomalie.
