---
name: record-decision
description: Zapisz decyzję produktową (PD) lub techniczną (ADR) w repo. Używaj, gdy z Mateuszem ustalono coś, co zmienia zakres, architekturę, format danych, algorytm lub zasady projektu.
---

1. Produkt („co i dlaczego”) → `docs/product/decisions/PD-XXX-<slug>.md`; technika („jak”) → `docs/tech/adr/XXXX-<slug>.md`.
   Numer = najwyższy istniejący + 1. Użyj szablonu z danego katalogu.
2. Powiąż z wymaganiami (`R-xx`). Jeśli decyzja zmienia wymaganie, zaktualizuj też `docs/product/requirements.md`.
3. Przyjętych decyzji nie edytuj; nowa decyzja ustawia starej status „zastąpiona przez …”.
4. Zamknij powiązane pytanie w `docs/product/open-questions.md`.
5. Commit i push na `main`.
