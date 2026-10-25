# Zasady programistyczne

## Ogólne
- Kod, nazwy, commity i komentarze po angielsku. Dokumentacja w `docs/` po polsku.
- Małe, celowe zmiany. Każda decyzja nietrywialna ma ADR.
- Wymagania przywołujemy po identyfikatorze (`R-08`) w ADR, testach i opisach PR.

## Dane
- `data/raw/` jest tylko do dopisywania; nazwa pliku: `RRRR-MM-DD_<źródło>.csv` (data eksportu).
- `data/processed/` jest generowane; regeneracja jednym poleceniem (zostanie zdefiniowane z ADR-0003).
- Jednostki wewnętrznie: kilogramy, liczby zmiennoprzecinkowe; daty w ISO 8601.
- Ćwiczenia identyfikujemy kanonicznym `slug` (np. `barbell-bench-press`), aliasy z CSV mapujemy w katalogu.

## Logika domenowa
- Czyste funkcje, deterministyczne, bez dostępu do plików/sieci/zegara (data „dziś” przekazywana parametrem).
- Każda rekomendacja zwraca `reason` (dlaczego taki cel) i odniesienie do źródła wiedzy.
- Progi anomalii i reguły progresji są konfigurowalne, nie zaszyte w kodzie.

## Testy
- Testy jednostkowe dla importera, anomalii, progresji i harmonogramu.
- Fixtures budujemy z prawdziwych (zanonimizowanych w razie potrzeby) fragmentów CSV z `data/raw/`.

## Git
- Jeden branch `main`, bez PR-ów i bez pytania o zgodę.
- Każdy gotowy fragment: commit i push na `main` od razu. Małe, częste commity.
