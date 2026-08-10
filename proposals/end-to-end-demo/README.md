# Demonstracja WellManifest end-to-end

## Status

`DRAFT — DO WERYFIKACJI`

## Problem

WellManifest ma wiele funkcji, lecz nowa osoba nie otrzymuje jednego krótkiego
scenariusza pokazującego pełną drogę od manifestu do kontrolowanego wykonania i
diagnostyki.

## Cel

Przygotować demonstrację możliwą do uruchomienia lokalnie w około 10 minut:
manifest → walidacja → API → symulowany proces lub urządzenie → wynik i receipt.

## Artefakty

- [`DEMO_SPEC.md`](DEMO_SPEC.md) — scenariusz, granice i kryteria demonstracji;
- [`demo-plan.yaml`](demo-plan.yaml) — maszynowy plan kroków i wymaganych dowodów.

## Poza zakresem

- produkcyjne wdrożenie;
- prawdziwe urządzenia i sekrety;
- tworzenie nowego protokołu;
- rozszerzanie publicznego API `wellm`.

## Kryteria akceptacji

- [ ] Start wymaga nie więcej niż trzech poleceń.
- [ ] Scenariusz działa bez płatnych usług i sekretów.
- [ ] Pokazuje przypadek poprawny i jedno kontrolowane odrzucenie.
- [ ] Wynik zawiera diagnostykę i identyfikator korelacji.
- [ ] Całość jest sprawdzana automatycznym testem.

## Decyzje wymagające zatwierdzenia

- [ ] Czy demo ma trafić docelowo do `wellm/examples`?
- [ ] Czy głównym przypadkiem ma być IoT, automatyzacja procesu czy agent AI?
- [ ] Które transporty są oficjalnie prezentowane?
