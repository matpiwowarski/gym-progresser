# Wymagania: gym-progresser

Źródło: opis Mateusza z 2026-10-25. Identyfikatory (R-xx) są stałe, żeby można się do nich odwoływać w kodzie i ADR.

## Cel
**R-01.** Najważniejszy cel: pomóc mi progresować, czyli z tygodnia na tydzień podnosić coraz większe
ciężary w możliwie optymalny sposób.
**R-02.** Zalecenia opierają się na dwóch wejściach: moich danych historycznych oraz wiedzy z internetu
o tym, jak progresować (zebranej przez `gym-researcher`).

## Środowisko
**R-03.** Aplikacja webowa działa **wyłącznie lokalnie** (na moim komputerze), bez kont i bez chmury.

## Dane
**R-04.** Co jakiś czas wrzucam pliki `.csv` z treningów. Surowe pliki są przechowywane w repo jako
**źródło prawdy** i nigdy nie są nadpisywane.
**R-05.** Dane z CSV mogą być przetransportowane do bazy danych, plików JSON lub innej postaci, jeśli
dzięki temu aplikacja działa szybciej/lepiej. Postać przetworzona musi dać się odtworzyć z surowych CSV.

## Plan treningowy
**R-06.** Trenuję 2 razy w tygodniu, zwykle w środę i niedzielę, ale bywają inne dni.
**R-07.** Mam osobny plan na „środę” i osobny na „niedzielę”. Plan określa, w jakich ćwiczeniach chcę progresować.
**R-08.** Aplikacja planuje **kolejny trening**: dobiera właściwy plan (A/B) i podaje docelowe ciężary,
serie i powtórzenia dla każdego ćwiczenia. Dzień tygodnia nie może być sztywnym kluczem (patrz R-06).

## gym-researcher
**R-09.** Osobny moduł `gym-researcher` jest specjalistą od każdego ćwiczenia, które wykonuję. Dla każdego ćwiczenia:
- jak je wykonywać technicznie,
- jakie są alternatywy,
- **najważniejsze:** ile optymalnie robić powtórzeń i jak progresować.

## Anomalie
**R-10.** Aplikacja wykrywa anomalie: wyniki dużo większe lub dużo mniejsze niż zwykle.
**R-11.** Taka anomalia prawdopodobnie oznacza inną siłownię lub inną maszynę z innym przelicznikiem.
Anomalie nie powinny psuć planowania progresji (nie mogą być traktowane jak zwykły postęp lub regres).

## Śledzenie rozwoju
**R-12.** Dashboard pokazuje rozwój w czasie (ciężary, objętość, rekordy) dla ćwiczeń z planu.
