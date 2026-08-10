# Robocza macierz dojrzałości

## Reguła oceny

Poziom wynika z najsłabszego wymaganego dowodu. Obecność kodu, konfiguracji
Compose lub dokumentacji nie jest dowodem wykonanego testu.

| Poziom | Minimalny wymagany dowód |
|---|---|
| `idea` | Opis problemu i oczekiwanej wartości |
| `prototype` | Powtarzalny lokalny przykład |
| `tested` | Automatyczne testy kluczowego zachowania |
| `release-candidate` | Wersjonowanie, pakiet, testy i jawne ograniczenia |
| `production-ready` | Potwierdzone wdrożenie, utrzymanie, bezpieczeństwo i wsparcie |

## Pierwsza ocena

| Projekt | Funkcja | Poziom roboczy | Dowód lub ograniczenie |
|---|---|---|---|
| `wellm` | Python CLI i konwersja formatów | `release-candidate` | Raport `0.2.0rc4`, 69 testów Python |
| `wellm` | JavaScript SDK | `release-candidate` | 9 testów i smoke pakietu npm |
| `wellm` | HTTP i WebSocket | `tested` | Testy lokalne i server E2E |
| `wellm` | MQTT i gRPC | `prototype` | Implementacja i definicje kontenerów; pełne środowisko zależne od toolchainu |
| `wellm` | Rust/WASM/PyO3/N-API | `prototype` | Szkielety kompatybilności, brak wykonania w raporcie wydania |
| `wellm` | IoT Compose | `prototype` | Kontrakty lokalne przeszły; Docker Compose nie został wykonany w raporcie |
| `new-project` | Governance gate | `tested` | Testy Linux/Windows i wersjonowane schematy |
| `dsl` | Standard i gate zgodności | `tested` | Opublikowany pierwszy standard i walidator |
| `webpage.yaml` | Konwersja manifestów WWW | `prototype` | Kod i przykłady, brak klasycznego zestawu testów |

## Zasady prezentacji

- README nie powinien używać znaku „✅” bez wskazania rodzaju dowodu.
- Ocena musi zawierać datę, wersję i źródło.
- Poziom dotyczy konkretnej funkcji, a nie całej marki.
- Niewykonany test ma status `not-run`, a nie `pass` ani `fail`.
- Obniżenie poziomu po wykryciu regresji jest normalnym działaniem jakościowym.
