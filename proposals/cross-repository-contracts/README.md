# Kontrakty pomiędzy repozytoriami

## Status

`DRAFT — DO WERYFIKACJI`

## Problem

Powiązane schematy i pojęcia mogą być kopiowane pomiędzy repozytoriami bez
jednoznacznego właściciela, zasad kompatybilności i kontrolowanej aktualizacji.

## Cel

Zdefiniować granice odpowiedzialności oraz kierunek zależności pomiędzy
`new-project`, `dsl`, `wellm`, `incubator` i `webpage.yaml`.

## Artefakty

- [`CONTRACT_MAP.md`](CONTRACT_MAP.md) — granice, przepływ i reguły wersjonowania;
- [`contracts.yaml`](contracts.yaml) — rejestr proponowanych kontraktów.

## Kryteria akceptacji

- [x] Każdy kontrakt ma proponowanego właściciela.
- [x] Konsument nie może po cichu zmieniać kontraktu producenta.
- [x] Kopie schematów wymagają wersji i hasha źródła.
- [ ] Rzeczywiste schematy zostały zinwentaryzowane automatycznie.
- [ ] Właściciele zatwierdzili kierunek zależności.

## Decyzje wymagające zatwierdzenia

- [ ] Które schematy są publicznym API organizacji?
- [ ] Czy kontrakty governance są konsumowane bezpośrednio czy przez adapter?
- [ ] Jaka polityka wersjonowania obowiązuje profile DSL?
