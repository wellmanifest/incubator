# Wspólny słownik WellManifest

## Status

`DRAFT — DO WERYFIKACJI`

## Problem

Te same terminy występują w kilku repozytoriach. Brak jednego źródła definicji
może prowadzić do rozbieżności w dokumentacji, schematach i implementacji.

## Cel

Utworzyć wersjonowany słownik pojęć organizacji z definicją, właścicielem
terminu, dozwolonymi synonimami i odnośnikiem do kontraktu normatywnego.

## Artefakty

- [`GLOSSARY.md`](GLOSSARY.md) — pierwsza wersja słownika dla ludzi;
- [`terms.yaml`](terms.yaml) — katalog terminów do walidacji dokumentacji.

## Kryteria akceptacji

- [x] Zdefiniowano najważniejsze terminy przekrojowe.
- [x] Odróżniono opis od źródła normatywnego.
- [x] Zapisano terminy, których nie należy używać zamiennie.
- [ ] Właściciele repozytoriów potwierdzili definicje.
- [ ] CI wykrywa niezdefiniowane pojęcia normatywne.

## Decyzje wymagające zatwierdzenia

- [ ] Docelowe repozytorium słownika.
- [ ] Właściciel każdej grupy terminów.
- [ ] Czy angielski jest językiem normatywnym, a polski tłumaczeniem?
