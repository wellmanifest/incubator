# Strategia wydania `wellm 0.2.0`

## Status

`DRAFT — DO WERYFIKACJI`

## Problem

`wellm 0.2.0rc4` ma szeroki zakres i rozbudowany raport testów, ale część
kontroli Docker oraz Rust/WASM/bindings nie została wykonana w środowisku
wydania. Dalsze dodawanie funkcji może utrudniać zamknięcie stabilnej wersji.

## Cel

Zdefiniować ograniczony, mierzalny gate przejścia z release candidate do
stabilnego `0.2.0` bez sugerowania wsparcia dla niewykonanych powierzchni.

## Artefakty

- [`RELEASE_CRITERIA.md`](RELEASE_CRITERIA.md) — proponowany zakres i bramy;
- [`release.yaml`](release.yaml) — maszynowa checklista wydania.

## Kryteria akceptacji

- [x] Rozdzielono funkcje wymagane i opcjonalne.
- [x] Każda brama wymaga dowodu, a nie deklaracji.
- [x] Dopuszczono jawne wyłączenie niedojrzałego bindingu ze wsparcia.
- [ ] Zakres został zatwierdzony przez maintainera.
- [ ] Wszystkie wymagane bramy przeszły na czystej rewizji.

## Decyzje wymagające zatwierdzenia

- [ ] Oficjalnie wspierane formaty, transporty i bindingi.
- [ ] Minimalne wersje Python/Node/Rust/Docker.
- [ ] Osoba zatwierdzająca stabilne wydanie.
