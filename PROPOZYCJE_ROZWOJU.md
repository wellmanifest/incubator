# Propozycje rozwoju organizacji WellManifest

## Cel dokumentu

Poniższe punkty są niezależną analizą obecnego układu repozytoriów, a nie
decyzją właściciela organizacji. Mają pomóc zachować kierunek prac w okresie,
w którym nie ma możliwości uzyskania szybkiego zatwierdzenia od osoby
decyzyjnej.

Najważniejsza rekomendacja brzmi: **najpierw uprościć przekaz i udowodnić jeden
pełny przypadek użycia, a dopiero później rozszerzać liczbę protokołów,
formatów i repozytoriów.**

## Priorytet 1: mapa produktów organizacji

> Status: przygotowano pierwszą wersję w
> [`proposals/organization-product-map/`](proposals/organization-product-map/README.md).

### Co dodać

Jedną krótką mapę pokazującą role repozytoriów `wellm`, `new-project`, `dsl`,
`webpage.yaml` i `incubator`, ich poziom dojrzałości oraz zależności.

### Dlaczego

Obecnie każde repozytorium jest szeroko opisane, ale nowa osoba może mieć
problem z odpowiedzią na pytanie: „od czego zacząć?”. Mapa ograniczy
powtarzanie dokumentacji i pomoże odróżnić produkt, standard, governance oraz
eksperyment.

## Priorytet 2: jeden demonstracyjny scenariusz end-to-end

> Status: przygotowano pierwszą wersję w
> [`proposals/end-to-end-demo/`](proposals/end-to-end-demo/README.md).

### Co dodać

Minimalny przykład, w którym użytkownik:

1. opisuje operację w YAML lub WellManifest;
2. waliduje ją przez `wellm`;
3. uruchamia lokalne API;
4. wysyła polecenie do symulowanego urządzenia albo procesu;
5. otrzymuje wynik, diagnostykę i receipt;
6. widzi, które reguły governance zablokowałyby niedozwoloną zmianę.

### Dlaczego

Organizacja ma wiele zaawansowanych elementów, ale pojedyncza demonstracja
lepiej pokaże wartość niż długa lista obsługiwanych technologii. Powinna być
możliwa do wykonania w około 10 minut.

## Priorytet 3: ujednolicenie słownika

> Status: przygotowano pierwszą wersję w
> [`proposals/shared-glossary/`](proposals/shared-glossary/README.md).

### Co dodać

Wspólny glosariusz terminów takich jak manifest, document, envelope, IR,
profile, contract, URI Process, intent, evidence, receipt i governance gate.

### Dlaczego

Te pojęcia są sensowne, ale bez jednego słownika łatwo używać ich w różnych
znaczeniach. To zwiększa koszt wdrożenia nowych współpracowników i ryzyko
niespójności pomiędzy dokumentacją a kodem.

## Priorytet 4: macierz dojrzałości funkcji

> Status: przygotowano pierwszą wersję w
> [`proposals/feature-maturity-matrix/`](proposals/feature-maturity-matrix/README.md).

### Co dodać

Tabelę oznaczającą każdą większą funkcję jednym z poziomów:

- `idea` — istnieje tylko koncepcja;
- `prototype` — działa w ograniczonym przykładzie;
- `tested` — ma automatyczne testy;
- `release-candidate` — ma kontrakt kompatybilności i proces wydania;
- `production-ready` — ma potwierdzone wdrożenie i utrzymanie.

### Dlaczego

README zawierają dużo deklarowanych możliwości, podczas gdy część z nich jest
pełną implementacją, a część szkieletem kompatybilności. Jawna macierz zwiększy
wiarygodność projektu i ułatwi wybór następnych zadań.

## Priorytet 5: formalne kontrakty pomiędzy repozytoriami

> Status: przygotowano pierwszą wersję w
> [`proposals/cross-repository-contracts/`](proposals/cross-repository-contracts/README.md).

### Co dodać

Krótko zdefiniować:

- które schematy z `new-project` konsumuje `wellm`;
- jak `dsl` publikuje profile rozumiane przez `wellm`;
- które repozytorium jest właścicielem każdego kontraktu;
- zasady kompatybilności oraz aktualizacji wersji;
- które elementy `webpage.yaml` mają zostać przeniesione, zachowane lub
  wycofane.

### Dlaczego

Bez jawnych granic podobne schematy mogą być kopiowane pomiędzy projektami i z
czasem zacząć się różnić. Właścicielstwo kontraktu jest ważniejsze niż sama
liczba obsługiwanych formatów.

## Priorytet 6: decyzja o przyszłości `webpage.yaml`

> Status: przygotowano pierwszą wersję w
> [`proposals/webpage-yaml-future/`](proposals/webpage-yaml-future/README.md).

### Co dodać

Przygotować propozycję jednej z trzech dróg:

1. rozwijać jako samodzielny generator;
2. przenieść przydatne konwertery do `wellm`;
3. oznaczyć jako historyczny prototyp i utrzymywać tylko przykłady.

### Dlaczego

Repozytorium przedstawia szeroki zakres możliwości, lecz nie ma klasycznego
zestawu testów, a jego TODO zawiera nadal podstawowe pytania architektoniczne.
Jawna decyzja zapobiegnie równoległemu rozwijaniu dwóch podobnych kierunków.

## Priorytet 7: dokumentacja odbiorców i przypadków użycia

> Status: przygotowano pierwszą wersję w
> [`proposals/audience-documentation-paths/`](proposals/audience-documentation-paths/README.md).

### Co dodać

Osobne, krótkie ścieżki startowe dla:

- autora manifestów;
- programisty integrującego API;
- twórcy DSL;
- operatora IoT;
- zespołu wdrażającego agentów AI;
- osoby odpowiedzialnej za compliance i bezpieczeństwo.

### Dlaczego

Obecna dokumentacja jest technicznie bogata, ale próbuje wyjaśniać wszystko
jednocześnie. Ścieżki według roli pozwolą użytkownikowi szybciej znaleźć
potrzebny fragment.

## Priorytet 8: jawny model zagrożeń

> Status: przygotowano pierwszą wersję w
> [`proposals/threat-model/`](proposals/threat-model/README.md).

### Co dodać

Dokument obejmujący co najmniej:

- złośliwy lub błędny manifest;
- prompt injection przez dane lub dokumentację;
- próbę rozszerzenia uprawnień przez LLM;
- replay żądania i ponowne wykonanie efektu ubocznego;
- kompromitację adaptera;
- niezgodność pomiędzy schematem, runtime i wdrożoną wersją;
- fałszywe approval lub evidence.

### Dlaczego

Bezpieczeństwo jest jednym z najmocniejszych elementów WellManifest. Jeden
model zagrożeń połączy rozproszone zabezpieczenia i pokaże, które ryzyka są już
obsłużone, a które nadal wymagają pracy.

## Priorytet 9: strategia wydania `wellm` 0.2

> Status: przygotowano pierwszą wersję w
> [`proposals/wellm-0.2-release-strategy/`](proposals/wellm-0.2-release-strategy/README.md).

### Co dodać

Minimalną listę warunków przejścia z release candidate do stabilnego `0.2.0`,
obejmującą powtarzalny Docker E2E, sprawdzenie Rust/WASM/bindings, dokumentację
migracji oraz listę oficjalnie wspieranych funkcji.

### Dlaczego

Stabilne wydanie o ograniczonym, dobrze sprawdzonym zakresie będzie bardziej
wartościowe niż dalsze rozszerzanie powierzchni produktu bez zamknięcia
istniejącego release candidate.

## Co można robić bez kontaktu z właścicielem

Bezpieczne działania przygotowawcze:

- dokumentowanie propozycji i pytań;
- tworzenie diagramów i porównań;
- uruchamianie istniejących testów w trybie bez skutków ubocznych;
- budowanie małych eksperymentów wyłącznie w `experiments/`;
- zbieranie mierzalnych wyników i ograniczeń;
- wskazywanie decyzji wymagających zatwierdzenia.

Bez wyraźnego upoważnienia nie należy:

- zmieniać publicznych kontraktów istniejących projektów;
- deklarować oficjalnego wsparcia lub gotowości produkcyjnej;
- publikować nowych usług;
- wykonywać migracji albo wdrożeń;
- przypisywać właścicielowi decyzji, której nie podjął.

## Sugerowana pierwsza propozycja

Pierwszym elementem incubatora powinien być projekt demonstracyjny
`wellm-end-to-end-demo`. Ma on połączyć istniejące możliwości bez tworzenia
nowego protokołu. Jeżeli demonstracja okaże się użyteczna i będzie miała
jednoznacznego opiekuna, może później zostać przykładem w `wellm` albo osobnym
repozytorium.
