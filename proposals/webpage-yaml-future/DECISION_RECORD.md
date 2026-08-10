# ADR: przyszłość `webpage.yaml`

## Status

Proposed

## Kontekst

Repozytorium ma kod loadera manifestów, konwertery, serwer Express i przykłady
dla kilku języków. Jednocześnie dokumentacja deklaruje więcej niż potwierdza
klasyczny zestaw testów, a TODO zawiera podstawowe pytania architektoniczne.
Część idei pokrywa się z wieloformatowym runtime `wellm`.

## Wariant A — rozwijać samodzielnie

**Kiedy ma sens:** istnieją użytkownicy potrzebujący generatora stron i osoba
odpowiedzialna za utrzymanie.

**Zalety:** jasny produkt webowy, brak obciążania `wellm` funkcjami UI.

**Koszty:** konieczne testy, redukcja deklaracji bez pokrycia, polityka
bezpieczeństwa dla URL scraping i wykonywania modułów.

## Wariant B — przenieść wybrane funkcje

**Kiedy ma sens:** wartościowe są głównie parsery lub konwertery manifestów, a
nie cały serwer.

**Zalety:** jeden runtime formatów i mniej dublowania kontraktów.

**Koszty:** potrzebna dokładna inwentaryzacja licencji, API i kompatybilności;
`wellm` nie powinien stać się frameworkiem frontendowym bez decyzji produktowej.

## Wariant C — zachować jako prototyp historyczny

**Kiedy ma sens:** brak aktywnych użytkowników i właściciela utrzymania.

**Zalety:** jasny status, brak fałszywych oczekiwań, zachowana historia.

**Koszty:** brak dalszego rozwoju; przydatne fragmenty trzeba najpierw opisać.

## Rekomendacja robocza

Najpierw wykonać dwudniowy audyt: uruchomić przykłady, zinwentaryzować działające
API, testy i unikalne konwertery. Bez dowodu aktywnych użytkowników preferowany
jest wariant C z osobną propozycją migracji wyłącznie sprawdzonych elementów.

## Dane wymagane przed decyzją

- aktywni użytkownicy lub zależne repozytoria;
- wynik instalacji i przykładów na wspieranej wersji Node;
- pokrycie testami i znane podatności zależności;
- lista funkcji unikalnych względem `wellm`;
- osoba gotowa utrzymywać projekt przez następne wydanie.
