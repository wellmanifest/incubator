# Mapa produktów organizacji WellManifest

## Status

`DRAFT — DO WERYFIKACJI`

To propozycja przygotowana na podstawie aktualnej zawartości lokalnych
repozytoriów. Nie jest oficjalną deklaracją właściciela organizacji.

## Problem

WellManifest rozwija kilka powiązanych repozytoriów, ale osoba odwiedzająca
organizację nie otrzymuje jednej, krótkiej odpowiedzi na pytania:

- które repozytorium jest głównym produktem;
- gdzie znajdują się standardy i reguły bezpieczeństwa;
- które elementy są stabilne, a które eksperymentalne;
- od którego dokumentu lub projektu należy zacząć;
- jak repozytoria zależą od siebie.

## Proponowane rozwiązanie

Utrzymywać jedną mapę portfolio organizacji w dwóch formach:

1. [`PRODUCT_MAP.md`](PRODUCT_MAP.md) — czytelny opis dla ludzi;
2. [`portfolio.yaml`](portfolio.yaml) — uporządkowane dane dla automatyzacji,
   generatora strony lub przyszłego CLI.

## Zakres pierwszej wersji

- sześć obecnie analizowanych repozytoriów organizacji;
- rola i główny odbiorca każdego repozytorium;
- poziom dojrzałości oparty na jawnej skali;
- zależności pomiędzy projektami;
- rekomendowane ścieżki startowe;
- problemy i decyzje wymagające potwierdzenia.

## Poza zakresem

- zmiana istniejących repozytoriów;
- deklarowanie gotowości produkcyjnej;
- wyznaczanie właścicieli bez ich zgody;
- automatyczna publikacja strony WWW;
- ustanawianie oficjalnego roadmapu organizacji.

## Kryteria akceptacji

- [x] Każde analizowane repozytorium ma określoną rolę.
- [x] Poziomy dojrzałości mają wspólne definicje.
- [x] Diagram pokazuje zależności bez sugerowania nieistniejących kontraktów.
- [x] Nowy użytkownik może wybrać punkt startowy według swojego celu.
- [x] Twierdzenia wymagające decyzji właściciela są oznaczone jako otwarte.
- [x] Powstała wersja czytelna dla ludzi i wersja maszynowa.

## Następny krok po weryfikacji

Po zaakceptowaniu treści mapa może zostać:

- opublikowana w profilu organizacji `.github/profile/README.md`;
- generowana z `portfolio.yaml`, aby uniknąć ręcznych rozbieżności;
- rozszerzona o właścicieli, SLA, kanały wsparcia i daty przeglądu;
- sprawdzana w CI pod kątem nieaktywnych linków i niespójnych wersji.

## Decyzje wymagające zatwierdzenia

- [ ] Czy `wellm` jest oficjalnie głównym produktem organizacji?
- [ ] Czy `webpage.yaml` ma być rozwijany, scalony z innym projektem czy
  oznaczony jako historyczny prototyp?
- [ ] Czy `incubator` powinien być widoczny publicznie?
- [ ] Kto jest właścicielem biznesowym i technicznym każdego repozytorium?
- [ ] Gdzie ma znajdować się oficjalna, nadrzędna mapa portfolio?
