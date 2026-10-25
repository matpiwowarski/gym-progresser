# gym-researcher

Moduł-ekspert od ćwiczeń (R-09). Dla każdego ćwiczenia z planu treningowego trzyma kartę z:
techniką, alternatywami, optymalnym zakresem powtórzeń i regułami progresji.

- Karty: `exercises/<slug>.md`, szablon: [`exercises/_template.md`](exercises/_template.md).
- Tworzy je agent Claude `gym-researcher` (`.claude/agents/gym-researcher.md`) przez skill `research-exercise`.
- Wiedza jest zbierana offline i zapisywana w repo; aplikacja działa lokalnie i czyta blok `progression` z kart (R-02, R-03).

## Domyślne podejście do progresji (do potwierdzenia w kartach)
Punkt wyjścia: **podwójna progresja**. Pracujesz w zakresie powtórzeń (np. 6–10); gdy we wszystkich seriach
osiągniesz górę zakresu przy zadanym zapasie (RIR), ciężar rośnie o najmniejszy dostępny krok, a powtórzenia
wracają do dołu zakresu. Brak postępu przez kilka sesji z rzędu uruchamia regułę „zastój” (np. deload).
Konkretne liczby ustala karta danego ćwiczenia.
