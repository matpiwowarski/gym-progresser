# Architektura (szkic)

Status: szkic do akceptacji. Stack nie jest jeszcze wybrany (ADR-0003, proponowana).

## Przepływ danych

```
data/raw/*.csv  ──import──▶  data/processed/  ──▶  domena (analiza, anomalie, planowanie)  ──▶  UI (dashboard)
 (źródło prawdy)            (znormalizowane,                    ▲
                             odtwarzalne)        data/plans/ ───┤  (plan A/B)
                                                 gym-researcher/exercises/ ─┘  (zakresy powtórzeń, reguły progresji)
```

## Moduły

| Moduł | Odpowiedzialność | Wymagania |
|---|---|---|
| `importer` | Parsuje CSV (adapter per format źródłowy), normalizuje jednostki i nazwy ćwiczeń, zapisuje do `data/processed/`. Idempotentny. | R-04, R-05 |
| `exercise-catalog` | Słownik ćwiczeń: kanoniczny identyfikator + aliasy z CSV + powiązanie z kartą w `gym-researcher/`. | R-07, R-09 |
| `anomaly-detector` | Porównuje sesję z historią ćwiczenia (np. odchylenie od mediany e1RM z ostatnich N sesji), oznacza sesje/serie jako anomalie z podejrzeniem „inna siłownia/maszyna”. | R-10, R-11 |
| `progression-engine` | Dla każdego ćwiczenia z planu wylicza cel na kolejny trening (ciężar × serie × powtórzenia) z historii bez anomalii i reguł z karty ćwiczenia. Zwraca uzasadnienie. | R-01, R-02, R-08 |
| `scheduler` | Wybiera, który plan (A/B) jest następny na podstawie ostatniej sesji, a nie dnia tygodnia. | R-06, R-08 |
| `dashboard` (UI) | Lokalny interfejs: następny trening, wykresy postępu, lista anomalii. | R-12 |
| `gym-researcher` | Baza wiedzy o ćwiczeniach (Markdown + ustrukturyzowany nagłówek), tworzona offline przez agenta. | R-09 |

## Zasada kluczowa
Logika domenowa (`anomaly-detector`, `progression-engine`, `scheduler`) to czyste funkcje bez I/O,
testowane jednostkowo na danych z prawdziwych CSV. UI i importer to cienkie warstwy wokół nich.
