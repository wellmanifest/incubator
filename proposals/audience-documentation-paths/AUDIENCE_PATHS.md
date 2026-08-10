# Ścieżki startowe WellManifest

## 1. Chcę zrozumieć produkt

**Dla:** osoby technicznej oceniającej projekt.

1. Przeczytaj krótkie wprowadzenie `wellm/README.md`.
2. Wykonaj przykład `convert` i `validate`.
3. Zobacz demonstrację end-to-end.

**Rezultat:** rozumiesz manifest, walidację i kontrolowane wykonanie.

## 2. Chcę zintegrować aplikację

**Dla:** programisty backendu lub integracji.

1. Przeczytaj `wellm/SPEC.md`.
2. Uruchom lokalne HTTP API.
3. Wyślij przykładowy dokument i sprawdź diagnostykę.
4. Dopiero potem wybierz WebSocket, MQTT albo gRPC.

**Rezultat:** działające żądanie z correlation ID i kontraktem formatu.

## 3. Chcę podłączyć urządzenie IoT

**Dla:** autora firmware, Raspberry Pi lub operatora IoT.

1. Poznaj model uprawnień URI Process.
2. Uruchom symulator urządzenia.
3. Przetestuj odczyt konfiguracji oraz przesłanie telemetrii.
4. Sprawdź zachowanie offline i ponowienie z idempotency key.

**Rezultat:** kontrolowana wymiana konfiguracji i telemetrii.

## 4. Chcę stworzyć DSL

**Dla:** autora języka domenowego.

1. Przeczytaj `dsl/spec/DSL_STANDARD.md`.
2. Zdefiniuj właściciela, identyfikator i wersję języka.
3. Przygotuj manifest zgodności.
4. Uruchom deterministyczny gate.

**Rezultat:** wersjonowany DSL z jawną granicą LLM i zgodności.

## 5. Chcę bezpiecznie używać agentów AI

**Dla:** maintainera i zespołu security.

1. Przeczytaj skrót `new-project/README.md`.
2. Utwórz ticket i maszynowy intent.
3. Ogranicz workstream oraz `allowedPaths`.
4. Włącz governance check i niezależne approval exact-head.

**Rezultat:** agent pracuje w zatwierdzonym, audytowalnym zakresie.

## 6. Chcę zaproponować nowy projekt

**Dla:** współtwórcy bez zgody na utworzenie produktu.

1. Użyj `incubator/templates/proposal-template.md`.
2. Opisz problem, wartość, ryzyka i niewiadome.
3. Jeśli potrzeba, przygotuj izolowany eksperyment.
4. Nie publikuj produktu przed decyzją właściciela.

**Rezultat:** propozycja gotowa do rzeczowej oceny bez zmiany istniejących systemów.

## Wspólne wymaganie jakości

Każda ścieżka powinna być okresowo wykonywana od zera w CI lub czystym
kontenerze. Link do dokumentacji bez testu polecenia nie jest wystarczającym
dowodem, że onboarding działa.
