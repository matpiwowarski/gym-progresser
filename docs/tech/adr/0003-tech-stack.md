# ADR-0003: Stack technologiczny

- Data: 2026-10-25
- Status: **proponowana**, czeka na akceptację Mateusza i na pierwszy plik CSV
- Wymagania: R-03, R-05, R-12

## Kontekst
Aplikacja lokalna, jeden użytkownik, mały wolumen danych (2 treningi tygodniowo to ~100 sesji rocznie).
Potrzebne: parsowanie CSV, czysta logika domenowa, wykresy, łatwe uruchomienie jednym poleceniem.

## Rozważane opcje
| Opcja | Plusy | Minusy |
|---|---|---|
| A. TypeScript: Vite + React, importer jako skrypt Node, dane w JSON | Jeden język wszędzie, bogate wykresy, brak serwera bazy | JSON przy dużych danych mniej wygodny (tu nieistotne) |
| B. TypeScript + SQLite (lokalny serwer Node) | Zapytania SQL, łatwe agregacje | Dodatkowy proces i schemat bazy |
| C. Python: Streamlit + pandas + SQLite | Bardzo szybki prototyp analityczny | Mniejsza kontrola nad UI, osobny ekosystem |

## Propozycja
Opcja A na start (wolumen danych jest mały, JSON w `data/processed/` jest czytelny i diffowalny w git),
z możliwością przejścia na SQLite, jeśli pojawi się potrzeba. Ostateczna decyzja po akceptacji.
