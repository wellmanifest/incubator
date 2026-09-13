# Dependency updates — kandydat v0

## Status

`EXPERIMENTAL / IN_PROGRESS / PUBLICATION`, [ticket-002](https://github.com/wellmanifest/incubator/issues/2).
Właściciel eksperymentu: `wellmanifest/incubator`; agent: `codex-dependency-updates-20260913`.
SESSION_EXECUTION_AUTHORIZATION: właściciel zatwierdził opracowanie wspólnego
standardu aktualizacji zależności w sesji 2026-09-13. Nie jest to zgoda na
produkcję, zmianę bramek ani bezwarunkowy automerge. Zakres zapisuje `intent.json`.

## Problem i wartość

Nowe wydanie standardu lub biblioteki nie aktualizuje konsumentów. Deklaracja
`updates.enabled=true` nie dowodzi istnienia harmonogramu, działającego adaptera,
udanych testów ani wdrożenia. Potrzebny jest wspólny protokół, a nie osobna
semantyka aktualizacji w każdym języku i repozytorium.

## Zakres i granice właścicieli

Ten kandydat opisuje pojedynczy plan aktualizacji oraz interfejs adaptera.
Nie redefiniuje grafu zależności, formatu standardowych locków ani uprawnień.
Poniższe powiązania są informacyjne; przed promocją wymagają zweryfikowanych
niezmiennych przypięć. Nie są deklaracją instalacji tych standardów.

| Właściciel | Kontrakt, który należy wykorzystać |
| --- | --- |
| [modularity](https://github.com/wellmanifest/modularity) | Tożsamość, kierunek zależności, jeden właściciel kontraktu |
| [dsl](https://github.com/wellmanifest/dsl) | Rejestr kontraktów, wersjonowanie i `standardsLock` |
| [new-project](https://github.com/wellmanifest/new-project) | Adopcja zarządzanych plików, ticket, bramki projektu |
| [git-lifecycle](https://github.com/wellmanifest/git-lifecycle) | Chroniona publikacja i cykl PR |
| [authority-lifecycle](https://github.com/wellmanifest/authority-lifecycle) | Ograniczona, odwoływalna zgoda na skutek |
| [validation-attestation](https://github.com/wellmanifest/validation-attestation) | Niezależna weryfikacja dokładnego podmiotu i dowodów |
| [deployment](https://github.com/wellmanifest/deployment) | Osobna zgoda na wdrożenie, obserwacja i odtworzenie |

## Projekt kontraktu niezależnego od technologii

Kanoniczny eksperymentalny JSON: `plan.schema.json`, Draft 2020-12, bez zdalnych
`$ref`. Nieznane pola są odrzucane. Nazwy ekosystemów oraz wersje są nieprzezroczyste:
rdzeń nie porównuje semver ani nie zakłada pip, npm, GitHub, języka czy runtime'u.
Repozytorium i źródło to URI. Tożsamość zależności obejmuje ekosystem, nazwę i
źródło, aby nie utożsamiać tej samej nazwy z różnych rejestrów.

Plan wiąże bazę repozytorium, bieżący i proponowany artefakt, dokładną rewizję
adaptera, obserwację z terminem ważności, deklarowaną ocenę i politykę.
Ruchomy tag służy wyłącznie odkrywaniu. Efekty muszą wskazywać niezmienny digest;
etykieta wersji nie zastępuje integralności ani autentyczności dostawcy.

Adapter udostępnia cztery operacje: `discover`, `resolve`, `prepare`, `verify`.
Deskryptor wymienia obsługiwane ekosystemy i przypiętą rewizję. Rejestr adapterów
pochodzi od operatora, poza propozycją PR. Brak adaptera albo wymaganej operacji
oznacza jawny brak pokrycia, nigdy wykonanie domyślnej komendy shell.

Polityka wybiera `latest-compatible`, `latest-stable` albo `security-fix` oraz
`propose-only` lub `verified-auto-merge`. To preferencja, nie grant. W v0 automerge
nie dopuszcza prerelease ani potencjalnie łamiących zmian. Nieznana zgodność lub
kierunek aktualizacji, downgrade, nieaktualna obserwacja i puste wymagane bramki
są odrzucane. Wyjątki i rollback wymagają osobnego zatwierdzonego procesu.

Walidator sprawdza **deklaracje i spójność**, nie prawdziwość oceny adaptera,
kompletność źródła wydań, podatności, faktyczne spełnienie constraintów czy
sygnatury dowodów. `security-fix` wymaga przyszłego zaufanego powiązania z advisory;
sama wartość pola nie dowodzi naprawy bezpieczeństwa. Podobnie kandydat nie
potwierdza, że wybrana wersja jest naprawdę najnowsza.

## Docelowy cykl wykonania — jeszcze niezrealizowany

1. Harmonogram i zdarzenie publikacji wywołują odczyt źródeł; cykl okresowy
   nadrabia utracone zdarzenia. Retry z backoffem, limity kosztu i współbieżności.
2. Resolver rozwiązuje constraints i przechodnie locki natywnym menedżerem,
   weryfikuje źródło oraz ocenę zgodności. Zmianę wielopakietową wiąże atomowy plan.
3. Kontroler deduplikuje po repozytorium, zależności i docelowym digescie,
   sprawdza aktualną bazę, uzyskuje lease i przygotowuje ticket/PR.
4. Adapter działa w izolacji, z ograniczonym wyjściem do sieci; skrypty instalacji
   pakietów nie uzyskują sekretów publikacji. Pełna suite i wymagana macierz OS
   pochodzą z chronionej polityki repozytorium, nie z propozycji aktualizacji.
5. Chroniony kontroler weryfikuje dowody związane z repozytorium, aktualnym
   HEAD/bazą, digestem planu i locków, tożsamością walidatora, polityką i czasem.
   Zmiana któregokolwiek wiązania unieważnia poprzednią zgodę. Automerge jest
   możliwy tylko przy istniejącej ograniczonej delegacji; bez niej pozostaje PR.
6. Wdrożenie jest osobnym skutkiem. Potrzebuje własnej zgody, canary, obserwacji
   i sprawdzonego planu odtworzenia. Raport odróżnia wykrycie, przygotowanie,
   weryfikację, scalenie i rzeczywiste wdrożenie.

Awaria jednego źródła lub adaptera blokuje tylko zależne aktualizacje. Nie wolno
raportować świeżości z wygasłego cache ani zatrzymywać niezależnych ekosystemów.
Wyjątki muszą mieć właściciela, uzasadnienie i termin wygaśnięcia.

## Minimalny eksperyment i odtwarzalne testy

Python jest implementacją referencyjną walidatora, nie wymaganym językiem
projektów. W wydzielonym środowisku zainstaluj `requirements.txt`, następnie:

```sh
python -m unittest discover -s candidates/dependency-updates -p 'test_*.py' -v
python candidates/dependency-updates/validate.py \
  candidates/dependency-updates/example-plan.json \
  --adapters candidates/dependency-updates/example-adapters.json \
  --now 2026-09-13T10:10:00Z
```

Przykłady są syntetyczne: domena `.invalid`, pozorne digesty, nieistniejący
adapter i zamrożony czas służą wyłącznie testom. Nie są dowodami wdrożenia.
W obserwacji bieżącej operator musi dostarczyć bieżący UTC, nie czas przykładu.
CLI odczytuje dwa pliki, drukuje wynik, niczego nie instaluje ani nie wykonuje.
Kod 0 oznacza zgodność deklaracji; kod 1 odmowę. Wynik zawsze zawiera
`executionAuthorized=false`; poprawny plan ma też `evidenceVerified=false` i
`adapterDeploymentVerified=false`. Digest wiąże plan i osobno rejestr adapterów.

## Kryteria promocji i kolejność dalszych prac

- [ ] Niezależna recenzja kontraktu, właściciela i mapowania na istniejące standardy.
- [ ] Decyzja o docelowym repozytorium, przypięcia kontraktów i publikacja wersji.
- [ ] Adapter pilotażowy `new-project`: pełna adopcja przez Goal i chroniony PR.
- [ ] Adaptery Python oraz npm z integracyjnymi testami resolverów, locków i skryptów instalacji.
- [ ] Adaptery Cargo, Go, Maven i OCI; brak adaptera pozostaje widoczną luką.
- [ ] Chroniony kontroler, trwała kolejka, deduplikacja, polityka świeżości,
      ograniczona delegacja i niezależny walidator dowodów.
- [ ] Canary na repozytorium pilotażowym: zdarzenie wydania → PR → pełne testy
      → chronione scalenie; potem osobno test okresowej rekoncyliacji.
- [ ] Dopiero po canary adopcja w `new-project` i etapowy rollout konsumentów.

## Ryzyka i ograniczenia

Najważniejsze ryzyka: dependency confusion, podmienione wydanie, złośliwy skrypt
instalacji, niepełna macierz testów, fałszywa ocena zgodności, stare dowody,
zbyt szeroka delegacja i sztorm PR-ów. Żadnego z nich nie rozwiązuje samo
`latest`, poprawny JSON ani obecność wpisu w rejestrze.

Nie ma tu działających adapterów, schedulera, obsługi zależności przechodnich,
instalacji, automerge, wdrożenia ani gwarancji aktualności floty.

## Historia

- 2026-09-13 — ticket #2 i izolowany eksperyment zatwierdzony w sesji; schema,
  nieegzekwujący walidator, syntetyczne przykłady i testy regresyjne.
- Lokalna walidacja: 22 testy jednostkowe/CLI przeszły na Python 3.13,
  jsonschema 4.26.0; `git diff --check` bez uwag. Test czasu bez strefy wykrył
  opcjonalność sprawdzania formatów w bibliotece; jawne checkery dat/URI
  usuwają tę zależność od dodatków. Testowane nazwy ekosystemów nie oznaczają
  istnienia ich adapterów.
- Publikacja pozostaje propozycją PR. W sprawdzonych konfiguracjach OneDev i
  Validatora nie ma profilu `wellmanifest/incubator`; odczyt GitHub rulesets
  zwrócił 403 z wymaganiem zmiany planu konta lub widoczności. Widoczność
  prywatna pozostaje bez zmian. Nie ma dowodu chronionego merge ani rollout.
