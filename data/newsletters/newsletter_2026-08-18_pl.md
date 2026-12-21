# 🚀 Zarządzanie eksplozją kodu AI, suwerennością LLM i odpornością operacyjną

Jako architekci w dużej europejskiej grupie bankowej, stajemy tej tygodniu przed podwójnym wyzwaniem. Z jednej strony, nadchodzące wejście w życie regulacji **DORA** narzuca nam konieczność zapewnienia odporności operacyjnej i absolutnej kontroli nad naszymi przepływami. Z drugiej strony, fala generatywnej AI wywraca do góry nogami nasz model inżynierii i zarządzania. Tego tygodnia moje monitorowanie skupia się na dynamice AI w produkcji, kryzysie wzrostu, który dotyka nasze cykle dostarczania kodu, oraz nowych podejściach infrastrukturalnych, aby zagwarantować naszą suwerenność i odporność.

## 1. 🔄 Racjonalizacja i uproszczenie SI

Jako instytucja finansowa, solidność naszych fundamentów pozostaje priorytetem nienegocjowalnym.

*   **Obserwowalność i dynamiczne topologie:** Netflix szczegółowo opisuje, jak mapuje zależności usług w dużych skalach w czasie rzeczywistym, łącząc strumienie **eBPF** i Kafka ([Building Service Topology at Scale](https://netflixtechblog.com/building-service-topology-at-scale-architecture-challenges-and-lessons-learned-f4b792f3f0d8?source=rss----2615bd06b42e---4)). Ich główna lekcja dotyczy zarządzania reaktywnym przeciwciśnieniem (*reactive backpressure*), aby zapobiec zawaleniu się systemów obserwowalności podczas poważnych incydentów.
*   **Prywatność przez projekt (Zero Trust):** Cloudflare udostępnia na licencji open-source narzędzie `pvcli` ([We’re open-sourcing our privacy proxy CLI](https://blog.cloudflare.com/open-sourcing-our-privacy-proxy-cli/)), które ułatwia wdrożenie **Oblivious HTTP (OHTTP)**. Protokół ten pozwala oddzielić tożsamość użytkownika (IP) od żądania aplikacyjnego dzięki zaufanemu pośrednikowi trzeciej strony. Technologia przyszłości dla naszych architektur anonimizowanych transakcji lub wysokiej poufności telemetrii.
*   **Odporność wieloregionalna:** AWS proponuje rygorystyczny przewodnik dotyczący wysokiej dostępności aktywnej-aktywnej naszych wdrożeń infrastruktury ([Building multi-Region resiliency for AWS CloudFormation custom resource deployment](https://aws.amazon.com/blogs/architecture/building-multi-Region-resiliency-for-AWS-CloudFormation-custom-resource-deployment/)). Wykorzystując rozproszone blokady za pomocą DynamoDB Global Tables, zabezpieczają wieloregionalne wdrożenia infrastruktury bez ryzyka niszczących wykonań współbieżnych.

## 2. 🏗️ Skalowalna architektura i inżynieria oprogramowania

W obliczu zmienności modeli i API AI, InfoQ proponuje niezbędny wzorzec ewolucyjnej architektury: **AI Gateway** ([An Evolutionary Architecture Pattern for Managing AI’s Pace of Change](https://www.infoq.com/articles/evolutionary-architecture-pattern/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=Architecture)). Komponent ten działa jako warstwa abstrakcji i odsprzęgania. Centralizuje zabezpieczenia (*guardrails*), routing semantyczny, audytowalność zapytań oraz zarządzanie tożsamością agentów, nie wpływając na aplikacje biznesowe.

## 3. 🧠 Data & Agentic AI

Czas Proof of Concept (POC) opartych na zewnętrznych API już minął. Dla dużych grup finansowych kwestie suwerenności danych, zgodności regulacyjnej i kontroli kosztów narzucają konieczność przejścia na architektury w pełni kontrolowane od początku do końca.

*   **Suwerenne hostowanie w skali:** Doświadczenia Netfliksa dotyczące wewnętrznego hostowania swoich LLM ([In-House LLM Serving at Netflix](https://netflixtechblog.com/in-house-llm-serving-at-netflix-a5a8e799ea2c?source=rss----2615bd06b42e---4)) są niezwykle cenne. Wykorzystując architekturę vLLM i Triton Inference Server, udowadniają, że możliwe jest precyzyjne oddzielenie artefaktów modeli od infrastruktury usług. Dla naszych banków to dowód, że hostowanie własnych modeli (otwartych lub wyspecjalizowanych) na prywatnych chmurach lub w środowiskach hybrydowych nie jest jedynie wymogiem bezpieczeństwa, ale także opcją technicznie i ekonomicznie uzasadnioną.
*   **Podatek orchestracji i "Human-in-the-Loop":** Projektując złożone systemy agentowe, Martin Fowler wprowadza kluczowe pojęcie: *"The Orchestrator's Tax"* ([The Orchestrator's Tax](https://martinfowler.com/articles/orchestrator-tax.html)). Wykorzystanie podagentów służy nie tylko równoległemu przetwarzaniu zadań, ale przede wszystkim ochronie okna kontekstowego (*context window*) głównego orchestratora. Niewłaściwa delegacja obciąża centralny model, pogarsza trafność odpowiedzi i powoduje gwałtowny wzrost kosztów transakcyjnych (tokenów). Aby zintegrować te agenty z naszymi regulowanymi procesami, architektura zdarzeniowa i serverless zaproponowana przez AWS ([Building a serverless AI assistant at Pelago](https://aws.amazon.com/blogs/architecture/building-a-serverless-ai-assistant-at-pelago-concept-to-care-in-two-weeks/)) pokazuje, jak osadzić obowiązkową kontrolę ludzką (*Human-in-the-Loop*) w sposób asynchroniczny, gwarantując zgodność bez blokowania doświadczenia użytkownika.

## 4. 💻 Agent Deweloper & Deweloper Rozszerzony

Jeśli generatywna AI obiecuje wielokrotne zwiększenie produktywności naszych deweloperów, to jednocześnie krytycznie przesuwa wąskie gardła w naszym cyklu życia oprogramowania (SDLC).

```
[Przed AI]  Rozwój (Wolny) ──> Przegląd Kodu (Szybki) ──> Wdrożenie
[Z AI]      Rozwój (Ultra-Szybki) ──> PRZEGLĄD KODU (WĄSKIE GARDŁO) ──> Wdrożenie
```

*   **Prawdziwy koszt „Tak” się zmienił:** Jak doskonale podkreśla inżynieria GitHub ([The cost of saying yes has changed](https://github.blog/engineering/the-cost-of-saying-yes-has-changed/)), wygenerowanie pierwszej wersji kodu nie kosztuje już nic. Prawdziwy koszt kryje się obecnie w długoterminowej konserwacji, zgodności, bezpieczeństwie i długu technicznym (*Total Cost of Ownership*). Zarządzanie zakresem projektu musi ewoluować: zamiast dyskutować o wykonalności technicznej, musimy rozstrzygać kwestie odpowiedzialności i zdolności człowieka do utrzymania wygenerowanego kodu.
*   **Wąskie gardło Pull Requestów:** Gergely Orosz bije na alarm ([The Pulse: concern about massive increase in code review load](https://blog.pragmaticengineer.com/the-pulse-new-trend-concern-about-massive-increase-in-code-review-load/)): masowe wdrażanie asystentów kodu powoduje eksplozję ilości kodu do przeglądu. Starszy deweloperzy spędzają całe dni na recenzowaniu ogromnych PR-ów, narażając się na zmęczenie poznawcze i bezkrytyczne zatwierdzanie (*rubber-stamping*). Firmy takie jak Uber czy Cloudflare aktywnie wdrażają narzędzia AI do wstępnej analizy ryzyka PR-ów. Uwaga jednak na uboczne efekty słabych narzędzi AI. GitHub dzieli się swoimi doświadczeniami dotyczącymi poprawy własnego agenta przeglądu kodu ([Better tools made Copilot code review worse](https://github.blog/ai-and-ml/github-copilot/better-tools-made-copilot-code-review-worse-heres-how-we-actually-improved-it/)). Dostarczając zbyt wiele kontekstu agentowi (szerokie przeszukiwanie całego repozytorium), narzędzie uległo pogorszeniu, wpadając w nieskończone pętle analizy (*browsing loops*). Dopiero skupienie AI na zachowaniu typowym dla ludzkiego recenzenta (ścisła analiza *diff*) pozwoliło zmniejszyć koszty o 20%, jednocześnie znacznie poprawiając trafność uwag.
*   **Modernizacja architektur legacy:** AI to nie tylko fabryka nowych funkcjonalności, ale także dźwignia modernizacji. Studium przypadku dotyczące przepisania runtime’u Bun z Zig na Rust ([The Pulse: What can we learn from Bun’s rapid Rust rewrite with AI?](https://blog.pragmaticengineer.com/the-pulse-what-can-we-learn-from-buns-rapid-rust-rewrite-with-ai/)) dowodzi, że AI radykalnie zmienia równanie ekonomiczne dotyczące całkowitego przepisywania złożonych systemów, umożliwiając przyjęcie języków gwarantujących bezpieczeństwo pamięci (*memory safety*) przy kosztach dotąd zabronionych.

## 5. 🏦 AI & Bankowość

Nadchodzące wejście w życie regulacji **DORA** narzuca nam operacyjną odporność i absolutną kontrolę nad przepływami. W tym ściśle regulowanym kontekście suwerenność LLM oraz zgodność systemów agentowych stają się kluczowymi zagadnieniami strategicznymi, wymagającymi architektonicznej kontroli od początku do końca oraz zintegrowanych mechanizmów kontroli ludzkiej już na etapie projektowania.

## 🏢 Rzeczywiste Projekty Skalowane

*   **Netflix** : Hosting wewnętrzny LLM na dużą skalę za pomocą vLLM i Triton Inference Server oraz dynamiczne mapowanie topologii usług z wykorzystaniem eBPF i Kafka.
*   **GitHub** : Optymalizacja agenta przeglądu kodu Copilot poprzez ograniczenie kontekstu dostarczanego AI, zmniejszając koszty o 20% przy jednoczesnej poprawie trafności uwag.
*   **Cloudflare** : Wdrażanie narzędzi AI do wstępnej analizy ryzyka Pull Requestów oraz udostępnianie na zasadach open source `pvcli` dla technologii ochrony prywatności (OHTTP).
*   **AWS** : Architektura serverless dla asystenta AI z asynchronicznym Human-in-the-Loop u Pelago oraz odporność wieloregionalna dla wdrożeń CloudFormation.
*   **Uber** : Wykorzystanie narzędzi AI do wstępnej analizy ryzyka PR-ów w obliczu eksplozji ilości generowanego kodu.

## 🚀 Projekty pilotażowe do uruchomienia w ciągu 3 miesięcy

Aby przekształcić te spostrzeżenia w konkretną wartość dla naszej grupy bankowej, oto 4 propozycje projektów pilotażowych, które można szybko wdrożyć:

### Projekt 1: **Bramka AI dla Suwerennej Architektury Przedsiębiorstwa**
- **Cel**: Zweryfikować zdolność do scentralizowania, audytowania i zabezpieczania korzystania z LLM (zewnętrznych i wewnętrznych) za pośrednictwem pojedynczej bramki, bez dodawania krytycznego opóźnienia (> 50 ms).
- **Zakres zespołu**: ~10 osób (1 Architekt Przedsiębiorstwa, 1 Ekspert SecOps, 2 Inżynierów DevOps, 3 Deweloperów Backend, 1 Data Engineer, 1 Product Owner, 1 QA).
- **Czas trwania i kamienie milowe**:
  - Miesiąc 1: Wybór technologii i podstawowe routowanie semantyczne;
  - Miesiąc 2: Maskowanie wrażliwych danych (PII) i ślad audytu;
  - Miesiąc 3: Integracja z 2 aplikacjami pilotażowymi i testy obciążeniowe.
- **Kryteria sukcesu**:
  - 100% wycieków danych identyfikacyjnych (PII) zablokowanych z wyprzedzeniem;
  - Dodatkowe opóźnienie < 40 ms.
- **Ryzyka**: Nadmierne opóźnienie związane z przetwarzaniem semantycznym.
  *Mitigacja*: Ultra-lekkie modele filtrowania działające lokalnie na bramce.

---

### Projekt 2: **AI-Assisted Code Guard – Automatyzacja przeglądów kodu**
- **Cel**: Odciążyć przeglądy kodu poprzez zintegrowanie agenta AI skoncentrowanego na zgodności ze standardami bezpieczeństwa bankowego i *Clean Code* w *diff*.
- **Zakres zespołu**: ~10 osób (1 Lead Developer, 1 Architekt Oprogramowania, 4 Senior Developerów, 1 Inżynier AppSec, 1 Inżynier DevOps, 1 PO, 1 QA).
- **Czas trwania i kamienie milowe**:
  - Miesiąc 1: Definicja krytycznych zasad kodowania i konfiguracja agenta;
  - Miesiąc 2: Integracja z platformą Git w celu automatycznych komentarzy;
  - Miesiąc 3: Wdrożenie w 3 zespołach pilotażowych i dostrojenie promptów.
- **Kryteria sukcesu**:
  - Średni czas weryfikacji PR skrócony o 30%;
  - Wskaźnik trafności komentarzy AI > 80%.
- **Ryzyka**: Odrzucenie przez deweloperów z powodu fałszywych alarmów.
  *Mitigacja*: Ścisły zakres reguł faktograficznych na starcie.

---
### Projekt 3: **Dynamiczna mapa Zero-Trust za pomocą eBPF**
- **Cel**: Uzyskać widoczność w czasie rzeczywistym topologii mikrousług oraz identyfikować nieautoryzowane przepływy bez modyfikacji kodu aplikacyjnego.
- **Zakres zespołu**: ~10 osób (1 Architekt Infrastruktury/Sieci, 3 Inżynierów Platformy/Kubernetes, 2 Specjalistów SecOps, 2 SRE, 1 Deweloper Backend, 1 PO).
- **Czas trwania i kamienie milowe**:
  - Miesiąc 1: Wdrożenie agentów eBPF na klastrze non-production;
  - Miesiąc 2: Zbieranie przepływów i tworzenie dynamicznej topologii;
  - Miesiąc 3: Symulacja incydentów i walidacja automatycznej kontrowersji.
- **Kryteria sukcesu**:
  - Automatyczne wykrywanie 100% komunikacji między usługami;
  - Obciążenie CPU < 1,5%.
- **Ryzyka**: Opór zespołów bezpieczeństwa wobec narzędzi kernel.
  *Mitigacja*: Gwarancje eBPF w trybie tylko do odczytu i wczesne zaangażowanie zespołów bezpieczeństwa.

---
### Projekt 4: **Modernizacja legacy mikrousługi do wersji zabezpieczonej**
- **Cel**: Oceń przyspieszenie zapewniane przez AI przy migracji krytycznego komponentu legacy do nowoczesnego języka (Rust/Java 21) z zwiększonym bezpieczeństwem pamięci.
- **Zakres zespołu**: ~10 osób (1 Architekt Aplikacji, 4 Deweloperów, 2 Inżynierów QA, 1 DevOps, 1 Ekspert ds. Bezpieczeństwa, 1 PO).
- **Czas trwania i kamienie milowe**:
  - Miesiąc 1: Izolacja komponentu i szkielet testów zautomatyzowanych;
  - Miesiąc 2: Przepisywanie z pomocą AI;
  - Miesiąc 3: Testy różnicowe i wdrożenie w trybie *Shadow*.
- **Kryteria sukcesu**:
  - 100% pokrycie testami regresyjnymi;
  - Redukcja zużycia CPU/pamięci o co najmniej 40%;
  - Czas migracji skrócony o połowę.
- **Ryzyka**: Subtelne błędy logiczne wprowadzone przez AI.
  *Mitigacja*: Testy end-to-end wykonywane równolegle na starym i nowym systemie.

---
**💬 Pytanie do dyskusji:** Jak Wasza organizacja radzi sobie ze wzrostem liczby Pull Requestów generowanych przez AI? Czy podjęliście już kroki w kierunku przeglądów wspomaganych przez AI lub wdrażania AI Gateways?
