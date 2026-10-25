# ADR-0001: Decyzje zapisujemy jako ADR w repo

- Data: 2026-10-25
- Status: przyjęta

## Kontekst
Projekt prowadzimy w wielu sesjach z Claude. Bez zapisu decyzji kontekst ginie między sesjami.

## Decyzja
Decyzje techniczne → `docs/tech/adr/`, produktowe → `docs/product/decisions/`. Jedna decyzja na plik,
numeracja rosnąca, decyzji się nie edytuje po przyjęciu, tylko zastępuje nową.

## Konsekwencje
Każda nowa sesja czyta `CLAUDE.md` i odpowiednie ADR zamiast dopytywać o rzeczy już ustalone.
