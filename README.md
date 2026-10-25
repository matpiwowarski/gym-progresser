# gym-progresser

Lokalna aplikacja webowa, która na podstawie moich plików treningowych `.csv`, planu treningowego
i wiedzy o progresji planuje kolejny trening i śledzi postępy. Główny cel: z tygodnia na tydzień
podnosić coraz większe ciężary w możliwie optymalny sposób.

## Mapa repozytorium

| Miejsce | Co tam jest |
|---|---|
| [`docs/product/`](docs/product/) | Wymagania, decyzje produktowe, otwarte pytania |
| [`docs/tech/`](docs/tech/) | Architektura, decyzje techniczne (ADR), zasady programistyczne |
| [`data/`](data/) | Surowe pliki CSV (źródło prawdy), dane przetworzone, plany treningowe |
| [`gym-researcher/`](gym-researcher/) | Moduł-ekspert od ćwiczeń: technika, alternatywy, zakresy powtórzeń, progresja |
| [`.claude/`](.claude/) | Harness dla Claude Code: skills, agent `gym-researcher`, hooki |
| [`CLAUDE.md`](CLAUDE.md) | Zasady pracy dla Claude w tym repo |

Status: faza wymagań. Kod aplikacji jeszcze nie powstał.
