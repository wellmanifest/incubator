# Proponowane kryteria wydania `wellm 0.2.0`

## Zasada

Stabilne wydanie powinno obiecywać mniej, ale dostarczać ten zakres w sposób
powtarzalny. Niewykonany binding może pozostać eksperymentalny bez blokowania
wydania, jeżeli dokumentacja i pakiety jasno to oznaczają.

## Zakres wymagany

- Python CLI oraz biblioteka;
- JSON, YAML, TOML i kanoniczny typed WellManifest;
- walidacja JSON Schema i strukturalna diagnostyka;
- deterministyczna konwersja oraz source maps dla wspieranego zakresu;
- HTTP API i podstawowy klient JavaScript;
- wersjonowany Envelope, URI Process i receipt;
- jedno lokalne demo end-to-end;
- migracja z publicznych aliasów `wellmanifest` 0.1.x.

## Zakres opcjonalny lub eksperymentalny

- MQTT i gRPC;
- Rust CLI;
- WASM, PyO3 i N-API;
- pełny stack IoT Compose;
- benchmark LLM;
- Plesk publication.

Element może wejść do zakresu wspieranego tylko po przejściu odpowiadającej mu
bramy na czystej rewizji release.

## Bramy wydania

| Brama | Warunek PASS |
|---|---|
| Python | testy, lint, wheel build oraz instalacja w czystym venv |
| JavaScript | testy, npm pack oraz instalacja paczki |
| Kontrakty | wszystkie schematy, identyfikatory, wersje i hashe zgodne |
| HTTP E2E | proces uruchamia się, odpowiada i poprawnie się zamyka |
| Docker | obrazy budują się, Compose healthchecks oraz E2E przechodzą |
| Security | threat model, skan sekretów/zależności i testy odmowy |
| Compatibility | testy aliasów 0.1.x i opisana migracja |
| Artifacts | wheel, npm, source archives i SBOM powiązane z tagiem |
| Documentation | quickstart odtworzony w czystym środowisku |
| Governance | czysty tree, changelog, tag i approval exact-head |

## Procedura

1. Zamrozić dodawanie funkcji po wyborze zakresu.
2. Uruchomić bramy na czystym checkout konkretnego SHA.
3. Naprawić błędy bez rozszerzania publicznego API.
4. Wygenerować raport zawierający PASS, FAIL i NOT RUN.
5. Uzyskać niezależne approval dla dokładnego release SHA.
6. Utworzyć niezmienny tag i artefakty z provenance.
7. Wykonać instalacyjny smoke test opublikowanych artefaktów.
8. Opublikować ograniczenia i zasady zgłaszania regresji.

## Warunek przerwania

Wydania nie należy publikować, jeśli wymagany test ma status `NOT RUN`, artefakt
nie odpowiada tagowi, istnieje nierozwiązany problem bezpieczeństwa albo
publiczny zakres nie zgadza się z dokumentacją.
