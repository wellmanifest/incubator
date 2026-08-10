# Specyfikacja demonstracji end-to-end

## Historia użytkownika

Programista chce zobaczyć, czy WellManifest potrafi bezpiecznie przyjąć opis
operacji, sprawdzić go i wykonać bez poznawania całego ekosystemu.

## Proponowany scenariusz

1. Użytkownik uruchamia lokalny serwer `wellm`.
2. Waliduje manifest operacji odczytu temperatury.
3. Wysyła manifest przez HTTP do symulowanego urządzenia.
4. Runtime sprawdza konkretny URI Process i kontrakt uprawnień.
5. Symulator zwraca wartość, diagnostykę i receipt.
6. Drugi manifest używa niedozwolonego URI i zostaje odrzucony bez efektu ubocznego.

## Minimalne pliki przyszłej implementacji

```text
examples/end-to-end/
├── README.md
├── manifests/temperature-read.yaml
├── manifests/forbidden-operation.yaml
├── simulator.py
├── run.sh
├── run.ps1
└── test_demo.py
```

## Oczekiwany rezultat

Użytkownik rozumie trzy wartości projektu: wspólny manifest, deterministyczną
walidację oraz kontrolowaną granicę wykonania. Demo nie powinno wymagać MQTT,
gRPC ani modelu LLM; te integracje mogą być wariantami rozszerzonymi.

## Mierniki

- czas od klonowania do pierwszego wyniku: maksymalnie 10 minut;
- liczba wymaganych poleceń: maksymalnie 3;
- wymagane sekrety: 0;
- wymagane usługi zewnętrzne: 0;
- automatycznie sprawdzane ścieżki: sukces i odmowa.
