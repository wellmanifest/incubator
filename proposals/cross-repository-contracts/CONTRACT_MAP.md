# Mapa kontraktów między repozytoriami

## Zasada podstawowa

Każdy kontrakt ma jedno repozytorium właścicielskie. Konsument może przypiąć
wersję lub wygenerowany artefakt, ale nie może utrzymywać niezależnej,
nieoznaczonej kopii tego samego kontraktu.

```mermaid
flowchart LR
    NP["new-project"] -->|"intent, approval evidence, adoption lock"| Consumers["repozytoria adoptujące"]
    DSL["dsl"] -->|"manifest zgodności i profile"| W["wellm"]
    W -->|"document, IR, envelope, receipt"| SDK["SDK i adaptery"]
    I["incubator"] -.->|"propozycje bez autorytetu"| NP
    I -.->|"propozycje profili"| DSL
    I -.->|"propozycje funkcji"| W
    WEB["webpage.yaml"] -.->|"konwertery po decyzji migracyjnej"| W
```

## Proponowane właścicielstwo

| Kontrakt | Właściciel | Konsumenci | Kompatybilność |
|---|---|---|---|
| ticket intent | `new-project` | wszystkie repozytoria adoptujące | schema major + migracja |
| approval evidence | `new-project` | chronione workflow i walidatory | fail-closed |
| adoption lock | `new-project` | repozytoria docelowe | dokładny SHA i hash |
| DSL conformance manifest | `dsl` | DSL-e oraz `wellm` | wersjonowany profil |
| WellManifest Document/IR | `wellm` | CLI, API, SDK, adaptery | kompatybilny minor |
| Envelope i receipt | `wellm` | transporty i runtime | major protokołu |
| propozycja incubatora | `incubator` | brak wykonawczego konsumenta | nie jest kontraktem produkcyjnym |

## Reguły aktualizacji

1. Właściciel publikuje schemat z trwałą tożsamością i wersją.
2. Zmiana niekompatybilna podnosi major i zawiera instrukcję migracji.
3. Konsument przypina pełną rewizję lub opublikowaną wersję.
4. Wygenerowana kopia zapisuje pochodzenie i SHA-256.
5. CI porównuje kopię z deklarowanym źródłem.
6. LLM może zaproponować migrację, ale nie zatwierdza zmiany kontraktu.

## Ryzyko do usunięcia

Najważniejszym zadaniem technicznym jest automatyczna inwentaryzacja podobnych
plików schema w repozytoriach i wykrycie, czy stanowią kopie, fork kontraktu czy
niezależne typy o podobnej nazwie.
