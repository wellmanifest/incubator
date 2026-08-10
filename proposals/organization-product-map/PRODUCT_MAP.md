# WellManifest — mapa produktów

> Wersja robocza z 10 sierpnia 2026 r. Mapa opisuje stan rozpoznany w lokalnych
> repozytoriach i wymaga zatwierdzenia przez właściciela organizacji.

## Organizacja w jednym zdaniu

WellManifest rozwija otwarty ekosystem do opisywania systemów za pomocą
walidowalnych manifestów i DSL-i oraz do kontrolowanego wykonywania tych opisów
przez aplikacje, urządzenia, ludzi i agentów AI.

## Główna mapa

```mermaid
flowchart TB
    Incubator["incubator<br/>pomysły i eksperymenty"]
    Governance["new-project<br/>governance i bezpieczny proces pracy"]
    DSL["dsl<br/>wspólny standard języków domenowych"]
    Wellm["wellm<br/>protokół, CLI i runtime"]
    Webpage["webpage.yaml<br/>eksperymentalny generator stron"]
    Logo["logo<br/>identyfikacja wizualna"]
    Users["API · IoT · digital twins<br/>automatyzacja · agenci AI"]

    Incubator -->|"dojrzewanie pomysłów"| Governance
    Incubator -->|"kandydaci na funkcje"| DSL
    Incubator -->|"kandydaci na funkcje"| Wellm
    Governance -->|"zasady zmian i publikacji"| DSL
    Governance -->|"zasady zmian i publikacji"| Wellm
    DSL -->|"kontrakty i profile"| Wellm
    Wellm -->|"wykonanie i integracja"| Users
    Webpage -.->|"możliwy prekursor lub źródło konwerterów"| Wellm
    Logo -.->|"marka"| Governance
    Logo -.->|"marka"| DSL
    Logo -.->|"marka"| Wellm
```

Linia ciągła oznacza zamierzoną relację roboczą. Linia przerywana oznacza
relację pomocniczą albo taką, która wymaga decyzji.

## Skala dojrzałości

| Poziom | Znaczenie |
|---|---|
| `idea` | Istnieje koncepcja, ale brak sprawdzalnej implementacji. |
| `prototype` | Działa ograniczony przykład lub proof of concept. |
| `tested` | Kluczowe zachowanie ma automatyczne testy. |
| `release-candidate` | Istnieje kandydat do wydania, wersjonowanie i opis ograniczeń. |
| `production-ready` | Istnieją potwierdzone wdrożenia, utrzymanie i określone wsparcie. |
| `supporting` | Repozytorium pomocnicze, którego nie ocenia się jak produktu. |

Poziom opisuje dowody znajdujące się w repozytorium, a nie marketingową ocenę
jakości.

## Portfolio repozytoriów

| Repozytorium | Rola | Główni odbiorcy | Stan rozpoznany | Rekomendacja |
|---|---|---|---|---|
| `wellm` | Główny runtime, protokół i narzędzia integracyjne | Programiści integracji, platform engineering, IoT, autorzy DSL | `release-candidate` — wersja `0.2.0rc4`; testy Python i JS, część Docker/Rust niewykonana w raporcie wydania | Skupić się na stabilnym `0.2.0` i jednym demo end-to-end. |
| `new-project` | Standard governance dla ludzi i agentów AI | Maintainerzy, security, zespoły korzystające z AI | `tested` — wersjonowany standard `0.14.1`, schematy, walidatory i testy Linux/Windows | Uprościć onboarding i pokazać minimalny wariant adopcji. |
| `dsl` | Wspólny kernel i reguły zgodności dla wielu DSL-i | Autorzy języków domenowych i narzędzi | `tested` na poziomie początkowego standardu; wersja projektu `0.1.0-dev` | Dodawać profile tylko wtedy, gdy istnieje konkretny konsument. |
| `webpage.yaml` | Generowanie stron z manifestów YAML | Twórcy stron i prototypów low-code | `prototype` — kod konwerterów i przykłady, brak klasycznego zestawu testów | Podjąć decyzję: rozwój, migracja funkcji albo archiwizacja. |
| `logo` | Pliki marki WellManifest | Wszystkie projekty organizacji | `supporting` | Dodać jasne zasady użycia i formaty eksportowe, jeśli marka ma być publiczna. |
| `incubator` | Poczekalnia na propozycje i eksperymenty | Współtwórcy i osoby decyzyjne | `idea` / repozytorium organizacyjne | Nie przechowywać kodu produkcyjnego; wymagać decyzji przed promocją. |

## Co jest produktem, a co zapleczem

```text
PRODUKT WYKONAWCZY
└── wellm

STANDARDY I KONTROLA
├── new-project
└── dsl

EKSPERYMENTY I PRZYGOTOWANIE
├── incubator
└── webpage.yaml (status docelowy do ustalenia)

MARKA
└── logo
```

## Od czego zacząć

| Chcę… | Zacznij od | Następny krok |
|---|---|---|
| zrozumieć ideę WellManifest | `wellm/README.md` | uruchom podstawowe `convert` i `validate` |
| zintegrować aplikację lub urządzenie | `wellm/SPEC.md` | sprawdź HTTP, WebSocket, MQTT lub gRPC |
| stworzyć własny DSL | `dsl/spec/DSL_STANDARD.md` | przygotuj manifest DSL i uruchom gate |
| kontrolować pracę agentów AI | `new-project/README.md` | poznaj ticket, intent i governance check |
| zgłosić nowy pomysł | `incubator/templates/proposal-template.md` | utwórz katalog w `proposals/` |
| generować strony z YAML | `webpage.yaml/README.md` | traktuj projekt jako prototyp do czasu decyzji |

## Granice odpowiedzialności

### `wellm`

Powinien odpowiadać za formaty danych, wspólny model, konwersję, walidację,
transport oraz kontrolowane wykonanie procesu. Nie powinien być jednocześnie
właścicielem zasad organizacyjnych wszystkich repozytoriów.

### `new-project`

Powinien odpowiadać za sposób planowania, zatwierdzania, walidowania i
publikowania zmian. Nie powinien przejmować implementacji biznesowej projektów,
które adoptują standard.

### `dsl`

Powinien definiować minimalne, współdzielone wymagania dla DSL-i i ich profili.
Nie powinien scalać wszystkich języków domenowych w jeden duży język.

### `incubator`

Powinien przechowywać niezatwierdzone propozycje i małe dowody techniczne.
Nie nadaje pomysłom statusu oficjalnego produktu.

## Najważniejsze otwarte pytania

1. Jaki jeden problem klienta jest głównym zastosowaniem `wellm`?
2. Które transporty i bindingi będą oficjalnie wspierane w stabilnym `0.2.0`?
3. Czy governance jest osobnym produktem, czy wewnętrznym standardem
   organizacji?
4. Które profile DSL mają już rzeczywistych konsumentów?
5. Jaka jest docelowa rola `webpage.yaml`?
6. Kto może zatwierdzać promocję elementu z incubatora?
7. Gdzie użytkownik ma zgłaszać problemy przekraczające granice repozytoriów?

## Sugerowana kolejność prac

1. Zweryfikować role repozytoriów i poprawić błędne założenia w tej mapie.
2. Wybrać jeden scenariusz demonstracyjny dla `wellm`.
3. Ustalić minimalny zakres stabilnego wydania `wellm 0.2.0`.
4. Opisać kontrakty `new-project → dsl → wellm`.
5. Zdecydować o przyszłości `webpage.yaml`.
6. Dopiero potem tworzyć kolejne samodzielne repozytoria.
