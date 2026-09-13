# WellManifest Incubator

`wellmanifest/incubator` jest wspólną przestrzenią na propozycje rozwoju,
eksperymenty oraz zalążki projektów, które nie są jeszcze gotowe na utworzenie
osobnego repozytorium w organizacji WellManifest.

Repozytorium nie jest backlogiem zatwierdzonym przez kierownictwo ani miejscem
na kod produkcyjny. Jego zadaniem jest zachowanie pomysłów, zebranie argumentów
i dowodów oraz przygotowanie materiału do późniejszej decyzji właściciela
organizacji.

## Dlaczego powstało

WellManifest obejmuje kilka powiązanych obszarów: runtime `wellm`, standardy
DSL, governance pracy ludzi i agentów AI oraz eksperymentalne generatory.
Nowe pomysły nie zawsze od razu pasują do istniejącego repozytorium, a zbyt
wczesne tworzenie osobnych projektów utrudnia orientację.

Incubator daje takim pomysłom jedno, widoczne miejsce i prosty proces oceny.

## Struktura

```text
incubator/
├── proposals/    # Opisane pomysły bez rozpoczętej implementacji
├── experiments/  # Małe, izolowane proof of concept
├── candidates/   # Projekty przygotowywane do wydzielenia
├── archive/      # Pomysły odłożone lub odrzucone wraz z uzasadnieniem
└── templates/    # Szablony nowych propozycji
```

Szczegółowe rekomendacje dla organizacji znajdują się w
[`PROPOZYCJE_ROZWOJU.md`](PROPOZYCJE_ROZWOJU.md).

## Cykl życia pomysłu

1. **Propozycja** — problem, odbiorca, spodziewana wartość i ryzyka są opisane
   w `proposals/<nazwa>/README.md`.
2. **Eksperyment** — jeśli potrzebny jest dowód techniczny, minimalny kod trafia
   do `experiments/<nazwa>/`.
3. **Kandydat** — pomysł z potwierdzoną wartością i jasno określonym zakresem
   przechodzi do `candidates/<nazwa>/`.
4. **Decyzja** — uprawniony właściciel zatwierdza utworzenie osobnego
   repozytorium albo przeniesienie do istniejącego projektu.
5. **Promocja lub archiwizacja** — po migracji w incubatorze pozostaje krótki
   dokument wskazujący docelowe repozytorium i historię decyzji.

## Co można tu umieszczać

- opisy problemów i propozycje nowych produktów;
- analizy techniczne i porównania wariantów;
- niewielkie, nieprodukcyjne proof of concept;
- projekt schematu, protokołu lub API;
- kryteria wydzielenia projektu do osobnego repozytorium;
- pytania wymagające decyzji właściciela organizacji.

## Czego tutaj nie umieszczamy

- sekretów, tokenów, danych klientów ani danych produkcyjnych;
- zmian należących jednoznacznie do istniejącego repozytorium;
- usług produkcyjnych i wdrożeń;
- kodu sugerującego oficjalne wsparcie przed zatwierdzeniem;
- decyzji przypisywanych osobom, które ich nie podjęły.

## Zasady bezpieczeństwa i odpowiedzialności

- Zawartość incubatora jest domyślnie **niezatwierdzona i eksperymentalna**.
- Brak kontaktu z właścicielem nie oznacza zgody na publikację produktu,
  wdrożenie, zmianę polityk ani ingerencję w istniejące repozytoria.
- Każda propozycja powinna wskazywać założenia, niewiadome i decyzje oczekujące
  na zatwierdzenie.
- Eksperyment powinien działać lokalnie, bez sekretów i bez skutków ubocznych
  poza własnym katalogiem.
- Utworzenie docelowego repozytorium wymaga jawnej decyzji uprawnionego
  właściciela organizacji.

## Jak dodać propozycję

1. Skopiuj `templates/proposal-template.md` do
   `proposals/<krótka-nazwa>/README.md`.
2. Opisz problem i wartość, nie zaczynając od wybranej technologii.
3. Wymień zależności od `wellm`, `dsl`, `new-project` lub innych projektów.
4. Zapisz pytania wymagające decyzji człowieka.
5. Dodaj mierzalne kryteria przejścia do etapu eksperymentu lub kandydata.

## Status

### Kandydaci z wykonywalnym eksperymentem

- [Dependency updates](candidates/dependency-updates/README.md) — neutralny
  technologicznie kontrakt planu aktualizacji i walidator bez skutków ubocznych.
  Eksperyment, nie wdrożony aktualizator ani obowiązujący standard.

Repozytorium pełni funkcję organizacyjną i dokumentacyjną. Samo umieszczenie
pomysłu w tym miejscu nie nadaje mu statusu oficjalnego projektu WellManifest.
