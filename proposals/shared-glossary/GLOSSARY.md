# Słownik WellManifest

> Wersja robocza. W razie konfliktu obowiązuje kontrakt normatywny wskazany w
> repozytorium źródłowym, a nie ten dokument.

| Termin | Znaczenie robocze | Nie mylić z |
|---|---|---|
| Manifest | Deklaratywny dokument opisujący konfigurację, intencję lub zasób. | Kod wykonywalny |
| Document | Wspólny model danych po odczytaniu jednego z obsługiwanych formatów. | Envelope |
| IR | Reprezentacja pośrednia zachowująca deklaracje, typy, reguły i metadane źródła. | Zwykła projekcja JSON data |
| Envelope | Koperta protokołu przenosząca payload, tożsamość, korelację i metadane wykonania. | Manifest projektu |
| DSL | Język przeznaczony dla konkretnej domeny i posiadający jawny kontrakt zgodności. | Dowolny plik YAML |
| Profile | Wersjonowany zestaw reguł dla określonej domeny lub formatu. | Konfiguracja użytkownika |
| Contract | Serwerowo rozstrzygany zbiór dozwolonych operacji i ograniczeń. | Kliencka allowlista |
| URI Process | Konkretny adres wykonywalnej operacji w postaci scheme://target/package/resource/operation. | URL dokumentu |
| Intent | Maszynowy, zatwierdzany zakres planowanej zmiany lub działania. | Prompt agenta |
| Evidence | Sprawdzalny dowód powiązany z konkretną rewizją, wynikiem lub decyzją. | Opinia LLM |
| Receipt | Rekord rezultatu kontrolowanego wykonania i jego powiązań. | Log tekstowy |
| Diagnostic | Strukturalna informacja ERROR, WARNING albo INFO z trwałym kodem. | Wyjątek bez kontraktu |
| Governance gate | Deterministyczna kontrola zakresu, stanu i wymaganych dowodów. | Review AI |
| Approval | Decyzja uprawnionego aktora związana z dokładnym zakresem i rewizją. | Brak sprzeciwu |
| Adapter | Ograniczona implementacja łącząca runtime z konkretnym systemem lub transportem. | Dowolny plugin |

## Reguły słownika

1. Definicja nie nadaje uprawnień.
2. Synonim nie może zmieniać znaczenia kontraktu.
3. Termin normatywny powinien mieć jednego właściciela.
4. Zmiana znaczenia wymaga wersjonowania i oceny kompatybilności.
5. Tłumaczenia muszą wskazywać język normatywny.
