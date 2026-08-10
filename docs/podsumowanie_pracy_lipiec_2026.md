# Podsumowanie pracy i wnioski — lipiec 2026

## 1. Cel podsumowania

Celem tego dokumentu jest połączenie danych z aktywności GitHub z własną oceną sposobu pracy, efektywności, napotkanych problemów oraz kierunków, w których chciałbym rozwijać się dalej.

Raport nie ma być wyłącznie zestawieniem liczby commitów. Ma pokazać:
- nad czym faktycznie pracowałem,
- jak rozkładała się moja aktywność pomiędzy projektami,
- w jakich warunkach pracowałem najefektywniej,
- co obniżało moją efektywność,
- czego nauczyłem się w trakcie miesiąca,
- jakie wnioski chcę wykorzystać w kolejnych miesiącach.

---

## 2. Podsumowanie aktywności

### Statystyki

- **Repozytoria z aktywnością:** 57
- **Commity:** 209
- **Pull Requesty:** 2
- **Główne technologie widoczne w aktywności:** Python, TypeScript, HTML

Sama liczba repozytoriów jest wysoka, ale aktywność nie była rozłożona równomiernie. Duża część pracy koncentrowała się wokół kilku ekosystemów i jednego szczególnie intensywnie rozwijanego projektu.

### Rozkład aktywności według głównych obszarów

| Obszar / organizacja | Repozytoria | Commity | PR-y |
|---|---:|---:|---:|
| `wellmanifest` | 1 | 96 | 0 |
| `urirun-connectors` | 48 | 79 | 0 |
| `if-uri` | 6 | 29 | 1 |
| `semcod` | 1 | 3 | 0 |
| `digitaltwin-run` | 1 | 2 | 1 |
| **Razem** | **57** | **209** | **2** |

Największa pojedyncza aktywność przypadała na `wellmanifest/new-project` — **96 commitów**, czyli około 46% wszystkich commitów w analizowanym okresie.

Drugim dużym obszarem był ekosystem `urirun-connectors` — **79 commitów w 48 repozytoriach**.

To pokazuje dwa bardzo różne typy pracy:
1. intensywne rozwijanie jednego większego projektu,
2. szeroką pracę rozłożoną na wiele mniejszych, powiązanych repozytoriów.

---

## 3. Najważniejsze obszary pracy

### 3.1. `wellmanifest/new-project`

Był to najbardziej intensywnie rozwijany przeze mnie projekt w tym miesiącu.

- **96 commitów**
- Python
- największa koncentracja aktywności w jednym repozytorium

Ten projekt dobrze pokazuje sytuację, w której pracowałem najefektywniej: miałem jeden większy kierunek, którego cel oraz sposób działania stawały się dla mnie coraz bardziej zrozumiałe.

W miarę poznawania projektu mogłem skupiać się na rozwijaniu kolejnych elementów bez konieczności ciągłego przełączania się pomiędzy niezależnymi kontekstami.

---

### 3.2. Ekosystem `urirun-connectors`

W tym obszarze aktywność była znacznie bardziej rozproszona:

- **48 repozytoriów**
- **79 commitów**

Pracowałem między innymi przy connectorach związanych z:
- agentami,
- przeglądarką,
- kalendarzem,
- kamerą,
- dokumentami,
- e-mailem,
- filesystemem,
- GitHubem,
- HTTP,
- fakturami,
- KSeF,
- KVM,
- LLM,
- MQTT,
- OCR,
- PDF,
- routingiem,
- arkuszami,
- USB,
- VQL,
- webnode,
- YouTube,
- administracją node'ami,
- naprawą flow,
- narzędziami czasu,
- i innymi elementami ekosystemu.

Ta część pracy dała mi szeroki kontakt z wieloma małymi komponentami, ale jednocześnie była dobrym przykładem kosztu częstego przełączania kontekstu.

---

### 3.3. `if-uri`

Łącznie:

- **6 repozytoriów**
- **29 commitów**
- **1 PR**

Najwięcej aktywności było w:
- `if-uri/urirun` — 9 commitów,
- `if-uri/urirun-multiplatform-test` — 13 commitów,
- `if-uri/examples` — 4 commity i 1 PR.

Widoczna była praca związana między innymi z testami, przykładami, wieloplatformowością oraz pokryciem ekosystemu.

---

### 3.4. `semcod/todo2code`

- **3 commity**
- TypeScript

Był to mniejszy udział ilościowy w całym miesiącu, ale praca w tym repozytorium poszerzała zakres technologiczny poza dominujący Python.

---

### 3.5. `digitaltwin-run/pc1`

- **2 commity**
- **1 PR**
- Python

Jedna z odnotowanych głównych prac:

> `test: add multi-node pc1 pc2 scenario`

Pokazuje to pracę z testowaniem scenariuszy obejmujących więcej niż jeden node.

---

## 4. Główne obszary techniczne widoczne w pracy

Na podstawie commitów i metadanych repozytoriów dominowały:

- Python,
- TypeScript,
- HTML,
- testy,
- scenariusze wieloelementowe / multi-node,
- przykłady,
- coverage,
- praca z ekosystemem wielu współpracujących repozytoriów.

W raporcie automatycznym szczególnie pojawiają się hasła:
- `test`,
- `multi`,
- `node`,
- `scenario`,
- `examples`,
- `ecosystem`,
- `coverage`.

Dwie prace wyróżnione automatycznie przez analizę to:

- `[digitaltwin-run/pc1] test: add multi-node pc1 pc2 scenario`
- `[if-uri/examples] examples: add ecosystem coverage audit`

---

# 5. Wnioski dotyczące mojej efektywności

## 5.1. Najwyższa efektywność przy jednym jasnym zadaniu

Najwyższą efektywność osiągałem wtedy, gdy rozwijałem jedno zadanie lub jeden większy projekt, którego cel, sposób działania i oczekiwany rezultat były dla mnie jasne.

Dobrym przykładem była praca w `wellmanifest/new-project`.

Kiedy rozumiałem:
- po co dany mechanizm powstaje,
- jak powinien działać,
- jaki jest kolejny krok,
- jak wygląda oczekiwany rezultat,

łatwiej było mi utrzymać rytm pracy i rozwijać projekt krok po kroku.

Dane z GitHuba dobrze to pokazują — prawie połowa wszystkich commitów w miesiącu powstała właśnie w jednym repozytorium.

---

## 5.2. Jeden większy projekt był dla mnie lepszy niż kilka mniejszych

Zauważyłem, że pracuję efektywniej, gdy mogę przez dłuższy czas skupić się na jednym większym projekcie.

Technicznie możliwe jest równoległe prowadzenie kilku projektów albo korzystanie z kilku agentów AI jednocześnie, ale nie oznacza to automatycznie większej efektywności.

Każdy dodatkowy projekt wymaga:
- przypomnienia sobie jego kontekstu,
- ponownego wejścia w architekturę,
- sprawdzenia stanu poprzednich zmian,
- kontroli rezultatów pracy agentów,
- podjęcia kolejnych decyzji.

W praktyce koszt mentalnego przełączania kontekstu potrafił być większy niż korzyść z równoległej pracy.

---

## 5.3. Problem z próbą rozwijania wszystkiego naraz

Jednym z większych problemów była sytuacja, w której próbowałem rozwijać zbyt wiele elementów systemu jednocześnie.

Dobrym przykładem była praca związana z agentami i mechanizmami takimi jak:
- `doctor`,
- `validator`,
- `repair`,
- oraz kolejne funkcje i narzędzia wokół nich.

Problem nie wynikał z pojedynczego elementu, lecz z próby jednoczesnego myślenia o całym systemie.

Powodowało to:
- większą liczbę otwartych problemów,
- trudniejsze ustalanie priorytetów,
- częstsze zmiany kontekstu,
- ryzyko dokładania kolejnych funkcji zanim wcześniejsze zostały dobrze domknięte.

Wniosek jest taki, że nawet jeżeli docelowy system składa się z wielu mechanizmów, efektywniej jest rozwijać je etapami, z jasno określonym zakresem dla każdego etapu.

---

# 6. Problem zmieniającego się kierunku projektu

Dużym problemem była dla mnie sytuacja, w której projekt zmieniał się albo ewoluował z dnia na dzień.

W takich przypadkach łatwo traciłem rytm pracy.

Zdarzało się, że nowego dnia dostawałem nowy kierunek lub kolejne wymaganie i od razu przechodziłem do jego realizacji, zamiast najpierw:
- sprawdzić stan pracy z poprzedniego dnia,
- domknąć rozpoczęte elementy,
- zdecydować, które wcześniejsze zadania nadal mają sens,
- usunąć albo przebudować to, co przestało być aktualne.

Przez to liczba niedokończonych problemów mogła narastać.

Nowe funkcje były czasem dokładane automatycznie jako reakcja na nowe wymagania, zamiast najpierw ocenić:
- czy pasują do obecnej architektury,
- czy nie dublują istniejącego mechanizmu,
- czy wcześniejsze założenia nadal obowiązują,
- czy przed ich dodaniem nie trzeba zakończyć wcześniejszej pracy.

### Wniosek

Przy projektach, które szybko ewoluują, potrzebuję wyraźnego mechanizmu przejścia pomiędzy kolejnymi dniami i zmianami kierunku.

Przed rozpoczęciem nowej pracy powinienem sprawdzać:

1. Co zostało zakończone?
2. Co nadal jest otwarte?
3. Co przestało być potrzebne?
4. Co trzeba przebudować przez nowe założenia?
5. Dopiero potem — co należy zrobić jako następne?

Nowe wymagania nie powinny automatycznie zastępować starego planu bez sprawdzenia konsekwencji.

---

# 7. Tworzenie nowych projektów a rozwijanie istniejących

Najbardziej komfortowo czułem się podczas tworzenia nowych projektów.

Przy nowym projekcie:
- mogłem od początku przemyśleć strukturę,
- miałem większą kontrolę nad architekturą,
- wiedziałem, dlaczego powstają poszczególne elementy,
- nie obawiałem się, że przypadkowo zniszczę istniejące zależności.

Przy pracy nad istniejącym projektem początkowo czułem większą ostrożność.

Największą barierą nie było samo pisanie kodu, ale konieczność zrozumienia:
- dlaczego projekt został zbudowany w określony sposób,
- które elementy są od siebie zależne,
- jakie wcześniejsze decyzje architektoniczne trzeba zachować,
- jaki wpływ będzie miała nowa zmiana na pozostałe części systemu.

Jednocześnie zauważyłem tutaj postęp.

Im lepiej rozumiem architekturę projektu, tym mniejsza jest obawa przed jego zmianą i tym łatwiej jest mi pracować w istniejącym systemie.

---

# 8. Duża liczba repozytoriów

Jednym z najmniej komfortowych momentów był początek pracy z bardzo dużą liczbą repozytoriów.

Automatyczny raport pokazuje **57 repozytoriów z moją aktywnością w jednym miesiącu**, z czego aż 48 należało do samego ekosystemu `urirun-connectors`.

Na początku taka liczba projektów była dla mnie przytłaczająca.

Problem wynikał przede wszystkim z tego, że nie wiedziałem jeszcze:
- za co odpowiada każde repozytorium,
- które repozytoria są najważniejsze,
- jakie są zależności pomiędzy nimi,
- gdzie zaczyna się i kończy odpowiedzialność danego komponentu.

Ten problem stosunkowo szybko się zmniejszył.

Po zrozumieniu, po co istnieją poszczególne repozytoria i jak współpracują ze sobą, sama ich liczba przestała być największym problemem.

### Wniosek

Duża liczba repozytoriów nie jest dla mnie problemem sama w sobie.

Problemem jest duża liczba **niezrozumianych kontekstów**.

Kiedy znam odpowiedzialność poszczególnych projektów, łatwiej jest mi poruszać się nawet po dużym ekosystemie.

---

# 9. Ograniczenia techniczne i środowisko pracy

Jednym z problemów wpływających na moją efektywność, którego na ten moment nie jestem w stanie całkowicie wyeliminować, są ograniczenia techniczne wynikające ze sprzętu oraz miejsca, w którym pracuję.

Przy pracy obejmującej:
- wiele repozytoriów,
- agentów AI,
- kontenery,
- narzędzia developerskie,
- kilka procesów działających jednocześnie,

obecne środowisko potrafi utrudniać płynną pracę.

Wpływa to przede wszystkim na:
- komfort przełączania się pomiędzy projektami,
- możliwość równoległego uruchamiania narzędzi,
- utrzymanie uporządkowanego stanowiska pracy,
- tempo wykonywania bardziej wymagających operacji.

Nie traktuję tego jako głównej przyczyny problemów z efektywnością, ale przy bardziej wymagających technicznie projektach jest to realny czynnik ograniczający komfort i tempo pracy.

---

# 10. Czego nauczyłem się w tym miesiącu

## 10.1. Technicznie

Na podstawie aktywności z tego miesiąca mogę wskazać przede wszystkim dalszą praktykę w:

- Pythonie,
- TypeScript,
- HTML,
- testowaniu,
- scenariuszach multi-node,
- pracy z wieloma współpracującymi repozytoriami,
- przykładach integracyjnych,
- analizie coverage,
- pracy z dużym ekosystemem connectorów.

Nie chodzi wyłącznie o naukę składni języków, ale przede wszystkim o coraz lepsze rozumienie, jak poszczególne komponenty składają się na większy system.

---

## 10.2. Architektura i zależności

Jedną z ważniejszych rzeczy, których się uczę, jest bezpieczne poruszanie się po istniejącej architekturze.

Na początku znacznie bardziej komfortowe było dla mnie stworzenie czegoś od zera.

W trakcie miesiąca coraz lepiej rozumiałem, że przy rozwijaniu istniejącego projektu najważniejsze jest nie samo dodanie funkcji, lecz wcześniejsze zrozumienie:
- istniejących zależności,
- odpowiedzialności komponentów,
- wcześniejszych decyzji,
- wpływu zmiany na cały system.

---

## 10.3. Organizacja pracy

Najważniejsza lekcja organizacyjna jest taka, że większa liczba równolegle wykonywanych rzeczy nie oznacza automatycznie większej produktywności.

Najlepiej pracuję, gdy:
- mam jeden główny cel,
- wiem, dlaczego go realizuję,
- rozumiem aktualny stan projektu,
- mogę domknąć poprzedni etap przed przejściem do następnego.

---

## 10.4. Praca z agentami AI

Praca z agentami pokazała mi również, że możliwość automatycznego generowania dużej liczby zmian może być zarówno zaletą, jak i problemem.

Agent może szybko:
- stworzyć funkcję,
- zmienić kilka projektów,
- uruchomić testy,
- wykonać równoległą pracę.

Jednak nadal potrzebna jest kontrola:
- dlaczego dana zmiana powstaje,
- czy jest zgodna z architekturą,
- czy poprzednia praca została zakończona,
- czy nowa funkcja rzeczywiście jest potrzebna.

Automatyzacja przyspiesza wykonanie zadania, ale nie zastępuje świadomego ustalenia kierunku.

---

# 11. Co chciałbym poprawić w swoim sposobie pracy

Na podstawie tego miesiąca chciałbym przede wszystkim poprawić kilka rzeczy.

## 11.1. Domykanie rozpoczętej pracy

Przed rozpoczęciem nowych zadań chcę lepiej sprawdzać, czy poprzednie zostały faktycznie zakończone.

Nie chcę zostawiać problemów tylko dlatego, że pojawił się nowy kierunek pracy.

---

## 11.2. Mniej równoległych kontekstów

Jeżeli jest to możliwe, chcę ograniczać liczbę projektów i problemów, którymi zajmuję się równocześnie.

Nie oznacza to rezygnacji z pracy w dużych systemach, ale bardziej świadome ustalanie kolejności.

---

## 11.3. Więcej analizy przed dodaniem funkcji

Przed dodaniem nowego mechanizmu chcę częściej odpowiedzieć sobie na pytania:
- jaki problem rozwiązujemy,
- czy podobne rozwiązanie już istnieje,
- gdzie ten mechanizm powinien należeć,
- jak wpłynie na istniejącą architekturę,
- jakie istniejące elementy trzeba zmienić lub usunąć.

---

## 11.4. Lepsze przejście pomiędzy kolejnymi dniami pracy

Przy szybko zmieniających się projektach przydatny byłby krótki checkpoint na początku kolejnego dnia:

- stan z wczoraj,
- otwarte problemy,
- zmiany w wymaganiach,
- rzeczy do usunięcia,
- rzeczy do dokończenia,
- nowy priorytet.

Pozwoliłoby mi to uniknąć sytuacji, w której nowe wymaganie automatycznie wypiera poprzednią pracę.

---

# 12. Obszary, którymi chciałbym zajmować się dalej

## 12.1. Rozwój istniejących projektów

Chciałbym dalej rozwijać większe projekty, szczególnie takie, w których mogę coraz lepiej poznawać ich architekturę i stopniowo brać odpowiedzialność za bardziej złożone elementy.

Chciałbym również poprawić swoją swobodę w rozwijaniu istniejących systemów, tak aby zmniejszać obawę przed naruszeniem działającej architektury.

---

## 12.2. Tworzenie nowych mechanizmów i projektów

Tworzenie nowych mechanizmów nadal jest obszarem, w którym czuję się bardzo komfortowo.

Chciałbym dalej projektować:
- nowe narzędzia,
- mechanizmy automatyzacji,
- rozwiązania związane z agentami,
- systemy ułatwiające kontrolę i walidację pracy,
- nowe projekty, jeżeli istnieje konkretny problem, który warto nimi rozwiązać.

---

## 12.3. Lepsze przygotowanie produktu do klienta

Chciałbym również zacząć mocniej uczestniczyć w części związanej z przygotowaniem rozwiązań do sprzedaży.

Nie tylko tworzyć działające mechanizmy, ale również nauczyć się jasno odpowiedzieć:
- jaki problem klienta rozwiązujemy,
- dla kogo jest dany produkt,
- jaka jest jego konkretna korzyść,
- dlaczego klient miałby go używać,
- czym różni się od alternatywnych rozwiązań.

---

## 12.4. Reklama i docieranie do klientów

Chciałbym przygotowywać informacje oraz sposób prezentowania naszych projektów tak, aby łatwiej było dotrzeć do potencjalnych klientów.

Interesuje mnie przełożenie technicznego projektu na prosty komunikat biznesowy.

Zamiast przedstawiać klientowi wyłącznie:
- technologię,
- architekturę,
- kod,
- liczbę funkcji,

chciałbym lepiej pokazywać:
- problem,
- rozwiązanie,
- efekt,
- oszczędność czasu lub kosztu,
- przewagę dla klienta.

Dzięki temu mógłbym rozwijać się nie tylko technicznie, ale również lepiej rozumieć drogę od pomysłu i implementacji do produktu, który można skutecznie zaprezentować i sprzedać.

---

# 13. Najważniejsze wnioski z miesiąca

Najważniejszym wnioskiem nie jest dla mnie sama liczba wykonanych commitów.

**209 commitów w 57 repozytoriach pokazuje dużą ilość wykonanej pracy**, ale jednocześnie dobrze pokazuje, dlaczego sama ilość aktywności nie jest wystarczającą miarą efektywności.

Najważniejsze obserwacje są następujące:

1. **Najlepiej pracuję, kiedy mam jeden jasno określony większy cel.**
2. **Rozumienie projektu ma bardzo duży wpływ na moją efektywność i komfort.**
3. **Duża liczba repozytoriów przestaje być problemem, kiedy rozumiem ich odpowiedzialności i zależności.**
4. **Równoległe wykonywanie wielu zadań i korzystanie z wielu agentów nie zawsze zwiększa produktywność.**
5. **Zmiana kierunku projektu wymaga świadomego zamknięcia lub ponownej oceny wcześniejszej pracy.**
6. **Nowych funkcji nie powinno się dokładać automatycznie tylko dlatego, że pojawiło się nowe wymaganie.**
7. **Tworzenie nowych projektów jest dla mnie obecnie bardziej komfortowe niż modyfikowanie dużych istniejących systemów, ale ten drugi obszar stopniowo poprawiam.**
8. **Sprzęt i środowisko pracy są dodatkowym ograniczeniem przy bardziej wymagających technicznie zadaniach.**
9. **Chcę rozwijać się nie tylko w implementacji, ale również w rozumieniu produktu, jego wartości oraz sposobu dotarcia do klienta.**

---

# 14. Podsumowanie

Lipiec był miesiącem o dużej aktywności technicznej i dużej liczbie różnych kontekstów.

Z jednej strony pracowałem intensywnie nad jednym dużym projektem — `wellmanifest/new-project`. Z drugiej strony wykonywałem zmiany w szerokim ekosystemie `urirun-connectors`, `if-uri` oraz kilku innych repozytoriach.

Najważniejszą rzeczą, którą wynoszę z tego miesiąca, jest lepsze zrozumienie własnego sposobu pracy.

Nie potrzebuję maksymalnej liczby równolegle uruchomionych zadań, projektów czy agentów. Największą efektywność osiągam wtedy, gdy dobrze rozumiem problem, mam jasny kierunek i mogę konsekwentnie doprowadzić rozpoczęty etap do końca.

W kolejnych miesiącach chciałbym połączyć dalszy rozwój techniczny z lepszą organizacją pracy oraz większym udziałem w myśleniu o produkcie: nie tylko jak go zbudować, ale również jak wyjaśnić jego wartość i skutecznie dotrzeć z nim do klienta.

---

# Załącznik A — pełna lista repozytoriów z aktywnością

- `digitaltwin-run/pc1` — 2 commity, 1 PR
- `if-uri/app` — 1 commit
- `if-uri/connect.ifuri.com` — 1 commit
- `if-uri/examples` — 4 commity, 1 PR
- `if-uri/urirun` — 9 commitów
- `if-uri/urirun-llm-runtime` — 1 commit
- `if-uri/urirun-multiplatform-test` — 13 commitów
- `semcod/todo2code` — 3 commity
- `urirun-connectors/urirun-connector-adb` — 1 commit
- `urirun-connectors/urirun-connector-adopt` — 1 commit
- `urirun-connectors/urirun-connector-agents` — 1 commit
- `urirun-connectors/urirun-connector-baselinker` — 2 commity
- `urirun-connectors/urirun-connector-browser-control` — 1 commit
- `urirun-connectors/urirun-connector-calendar` — 1 commit
- `urirun-connectors/urirun-connector-camera` — 1 commit
- `urirun-connectors/urirun-connector-camera-web` — 4 commity
- `urirun-connectors/urirun-connector-connectorgen` — 3 commity
- `urirun-connectors/urirun-connector-doc` — 1 commit
- `urirun-connectors/urirun-connector-docid` — 1 commit
- `urirun-connectors/urirun-connector-document` — 1 commit
- `urirun-connectors/urirun-connector-domain-monitor` — 1 commit
- `urirun-connectors/urirun-connector-email` — 1 commit
- `urirun-connectors/urirun-connector-flow-repair` — 1 commit
- `urirun-connectors/urirun-connector-fs` — 1 commit
- `urirun-connectors/urirun-connector-get-node` — 5 commitów
- `urirun-connectors/urirun-connector-github` — 1 commit
- `urirun-connectors/urirun-connector-http-check` — 3 commity
- `urirun-connectors/urirun-connector-invoice` — 1 commit
- `urirun-connectors/urirun-connector-koru` — 1 commit
- `urirun-connectors/urirun-connector-ksef` — 5 commitów
- `urirun-connectors/urirun-connector-kvm` — 4 commity
- `urirun-connectors/urirun-connector-linkedin` — 1 commit
- `urirun-connectors/urirun-connector-llm` — 1 commit
- `urirun-connectors/urirun-connector-mcp-filesystem` — 1 commit
- `urirun-connectors/urirun-connector-mqtt` — 1 commit
- `urirun-connectors/urirun-connector-namecheap-dns` — 1 commit
- `urirun-connectors/urirun-connector-netscan` — 1 commit
- `urirun-connectors/urirun-connector-nodeadmin` — 5 commitów
- `urirun-connectors/urirun-connector-ocr` — 3 commity
- `urirun-connectors/urirun-connector-pdf` — 1 commit
- `urirun-connectors/urirun-connector-planfile` — 1 commit
- `urirun-connectors/urirun-connector-router` — 3 commity
- `urirun-connectors/urirun-connector-sheet` — 1 commit
- `urirun-connectors/urirun-connector-smart-crop` — 1 commit
- `urirun-connectors/urirun-connector-sqlite-context` — 1 commit
- `urirun-connectors/urirun-connector-time-tools` — 1 commit
- `urirun-connectors/urirun-connector-twin` — 1 commit
- `urirun-connectors/urirun-connector-urifix` — 1 commit
- `urirun-connectors/urirun-connector-urivision` — 1 commit
- `urirun-connectors/urirun-connector-urivision-runtime` — 3 commity
- `urirun-connectors/urirun-connector-usb` — 1 commit
- `urirun-connectors/urirun-connector-vdisplay` — 1 commit
- `urirun-connectors/urirun-connector-view` — 1 commit
- `urirun-connectors/urirun-connector-vql` — 1 commit
- `urirun-connectors/urirun-connector-webnode` — 3 commity
- `urirun-connectors/urirun-connector-youtube` — 1 commit
- `wellmanifest/new-project` — 96 commitów
