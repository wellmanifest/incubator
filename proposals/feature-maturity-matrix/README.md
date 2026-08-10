# Macierz dojrzałości funkcji

## Status

`DRAFT — DO WERYFIKACJI`

## Problem

Listy funkcji w dokumentacji nie zawsze odróżniają działającą implementację,
szkielet kompatybilności, test lokalny i potwierdzone wdrożenie.

## Cel

Wprowadzić wspólną, opartą na dowodach skalę dojrzałości i stosować ją do
najważniejszych funkcji każdego projektu.

## Artefakty

- [`MATURITY_MATRIX.md`](MATURITY_MATRIX.md) — robocza macierz obecnych funkcji;
- [`maturity.yaml`](maturity.yaml) — definicje poziomów i próbka wpisów.

## Kryteria akceptacji

- [x] Każdy poziom ma wymagane dowody.
- [x] Brak wykonanego testu nie może zostać oznaczony jako sukces.
- [x] Funkcja może mieć różny poziom dla różnych bindingów.
- [ ] Dane są generowane z CI lub raportów wydania.
- [ ] Właściciele projektów potwierdzili oceny.

## Decyzje wymagające zatwierdzenia

- [ ] Czy skala ma być wspólna dla wszystkich repozytoriów?
- [ ] Kto może podnieść poziom do `production-ready`?
- [ ] Jak długo dowód zachowuje ważność?
