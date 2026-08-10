# Model zagrożeń WellManifest

## Status

`DRAFT — WYMAGA PRZEGLĄDU SECURITY`

## Problem

Zabezpieczenia istnieją w kilku repozytoriach i dokumentach, ale brakuje jednej
mapy aktywów, granic zaufania, zagrożeń oraz wymaganych kontroli.

## Cel

Utworzyć przekrojowy model zagrożeń, który nie zastępuje szczegółowych modeli
repozytoriów, lecz pokazuje najważniejsze ryzyka całego ekosystemu.

## Artefakty

- [`THREAT_MODEL.md`](THREAT_MODEL.md) — aktywa, granice, scenariusze i kontrole;
- [`threats.yaml`](threats.yaml) — rejestr zagrożeń do późniejszej walidacji.

## Kryteria akceptacji

- [x] Wskazano aktywa i granice zaufania.
- [x] Każde zagrożenie ma kontrolę oraz dowód do zebrania.
- [x] LLM nie jest traktowany jako źródło uprawnień.
- [ ] Zespół security potwierdził kompletność.
- [ ] Kontrole zostały powiązane z testami i właścicielami.

## Decyzje wymagające zatwierdzenia

- [ ] Akceptowalny poziom ryzyka.
- [ ] Właściciele kontroli bezpieczeństwa.
- [ ] Proces zgłaszania podatności.
