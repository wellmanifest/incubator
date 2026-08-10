# Model zagrożeń ekosystemu WellManifest

## Chronione aktywa

- integralność manifestów, schematów i profili;
- uprawnienia do wykonania URI Process;
- approval, evidence, receipt i historia audytu;
- sekrety adapterów i środowisk;
- dostępność runtime oraz urządzeń;
- integralność pakietów i artefaktów wydania.

## Granice zaufania

```mermaid
flowchart LR
    U["Człowiek / klient"] --> B1["Parser i walidator"]
    L["LLM / agent"] --> B1
    B1 --> A["Resolver uprawnień"]
    A --> R["Runtime"]
    R --> AD["Adapter"]
    AD --> X["System lub urządzenie"]
    CI["Chronione CI i approval"] --> A
    REG["Rejestr wersji i hashy"] --> B1
```

Każda strzałka jest granicą wejścia. Dane po lewej nie otrzymują automatycznie
uprawnień po przejściu do prawego komponentu.

## Główne zagrożenia

| ID | Scenariusz | Skutek | Podstawowa kontrola |
|---|---|---|---|
| WM-T01 | Złośliwy lub wadliwy manifest | niepożądane wykonanie albo awaria | zamknięty schemat, limity, fail-closed validation |
| WM-T02 | Prompt injection w danych lub dokumentacji | agent rozszerza zakres | intent i allowedPaths rozstrzygane poza LLM |
| WM-T03 | LLM tworzy fałszywe approval | nieautoryzowana zmiana | exact-head approval od zaufanego aktora |
| WM-T04 | Replay polecenia | powtórzony efekt uboczny | idempotency key i trwały receipt |
| WM-T05 | Adapter wykonuje więcej niż kontrakt | eskalacja uprawnień | server-resolved contract i izolacja adaptera |
| WM-T06 | Drift schematu lub profilu | różne znaczenie tych samych danych | wersja, pełny SHA, hash i kontrola zgodności |
| WM-T07 | Podmieniony pakiet lub workflow | przejęcie procesu publikacji | immutable revision, provenance i chronione CI |
| WM-T08 | Sekret trafia do manifestu albo logu | ujawnienie danych dostępowych | secret scanning, redakcja i zakaz logowania sekretów |
| WM-T09 | Nieograniczony parser lub konwerter | DoS przez pamięć lub CPU | limity rozmiaru, czasu, głębokości i liczby elementów |
| WM-T10 | URL scraping pobiera zasoby wewnętrzne | SSRF | allowlista schematów/hostów i blokada sieci prywatnych |

## Wymagane dowody

- test pozytywny i negatywny dla każdej kontroli krytycznej;
- jednoznaczny kod diagnostyczny dla odrzucenia;
- powiązanie evidence z wersją, repozytorium i SHA;
- skan sekretów oraz zależności;
- lista komponentów niewykonanych w danym wydaniu;
- procedura zgłoszenia i obsługi podatności.

## Założenia, których nie wolno przyjmować

- poprawny YAML nie oznacza bezpiecznej operacji;
- klient nie jest źródłem własnych uprawnień;
- branch ani worktree nie jest zaufanym lockiem rozproszonym;
- wynik LLM nie jest approval, evidence ani receipt;
- konfiguracja kontenera nie dowodzi, że test kontenerowy został wykonany.
