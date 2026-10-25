# PD-002: Surowe CSV są źródłem prawdy

- Data: 2026-10-25
- Status: przyjęta
- Wymagania: R-04, R-05

## Kontekst
Pliki CSV będą dochodzić co jakiś czas. Potrzebujemy też szybkiej postaci do pracy aplikacji.

## Decyzja
Każdy CSV trafia bez zmian do `data/raw/` i nigdy nie jest edytowany ani usuwany. Wszelkie postaci
pochodne (JSON/baza) lądują w `data/processed/` i są w pełni odtwarzalne z `data/raw/`.

## Konsekwencje
Błąd w parserze zawsze da się naprawić i przeliczyć dane od nowa. Format pochodny wybiera ADR (patrz `docs/tech/adr/`).
