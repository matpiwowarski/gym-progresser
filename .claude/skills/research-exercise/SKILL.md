---
name: research-exercise
description: Utwórz lub odśwież kartę ćwiczenia w gym-researcher/exercises (technika, alternatywy, zakres powtórzeń, reguły progresji ze źródłami). Używaj dla nowych ćwiczeń z planu lub gdy progresja w ćwiczeniu utknęła.
---

1. Ustal `slug` ćwiczenia i aliasy z CSV.
2. Uruchom agenta `gym-researcher` z nazwą ćwiczenia, kontekstem (cel: progres ciężaru, 2 treningi/tydzień,
   historia z `data/processed/` jeśli jest) i ścieżką karty.
3. Sprawdź kartę: każda liczba ma źródło, blok `progression` jest poprawnym YAML zgodnym z szablonem.
4. Commit i push na `main`.
