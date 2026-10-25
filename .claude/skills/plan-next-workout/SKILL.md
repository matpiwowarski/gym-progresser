---
name: plan-next-workout
description: Zaplanuj kolejny trening Mateusza (plan A/B, ciężary, serie, powtórzenia) na podstawie historii i kart gym-researcher. Używaj, gdy Mateusz pyta, co robić na następnym treningu.
---

1. Ustal, który plan jest następny (A „środa” / B „niedziela”) na podstawie **ostatniej sesji**, nie dnia tygodnia (R-06, R-08).
2. Dla każdego ćwiczenia z planu (`docs/product/training-plan.md` / `data/plans/`):
   - weź historię z `data/processed/` z pominięciem sesji oznaczonych jako anomalie,
   - zastosuj blok `progression` z `gym-researcher/exercises/<slug>.md`,
   - wylicz cel: ciężar × serie × powtórzenia, z zaokrągleniem do dostępnego kroku obciążenia.
3. Dla każdego celu podaj jednozdaniowe uzasadnienie (co się stało ostatnio, jaka reguła zadziałała).
4. Gdy aplikacja jest gotowa, wynik musi zgadzać się z jej `progression-engine`; rozbieżność to błąd do zgłoszenia.
