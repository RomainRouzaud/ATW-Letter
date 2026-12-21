# 🚀 Przemysłowa Biegłość w AI: Zarządzanie Generowanym Kodem i Autonomnymi Agentami

Drodzy zespoły, drodzy koledzy,

W tym tygodniu monitoring technologiczny koncentruje się wokół niepodważalnej obserwacji: **era kreatywnego odkrywania AI ustępuje miejsca wymogom przemysłowej, budżetowej i bezpieczeństwowej kontroli.** Choć koszt „pierwszego diffa” drastycznie spada dzięki automatycznej generacji kodu, prawdziwe obciążenie dla Systemu Informatycznego polega teraz na zarządzaniu kontekstem, krytycznej recenzji kodu oraz kontroli **TCO (Total Cost of Ownership)** aplikacji.

W obliczu pojawienia się architektur autonomicznych agentów z **stopniowaną autonomią**, przejścia protokołów integracji AI na model **stateless** oraz konieczności **aktywnej odporności** na ryzyko degradacji usług Cloud i LLM, nasza trajektoria architektoniczna musi łączyć pragmatyzm z inżynierską rygorystycznością.

Miłej lektury!

---

## 1. 🔄 Racjonalizacja i Uproszczenie SI

Główne wyzwanie modernizacji dużych grup finansowych nie polega na adoptowaniu nowych technologii, ale na zdolności do ewolucji modeli operacyjnych i infrastruktury przyjmowania bez nakładania na nie „legacy’owych” nawyków.

* **Przekroczenie błędu transpozycji „Legacy na Cloud”**: W swoim wpisie [*The digital grass isn’t greener. It isn’t grass.*](https://architectelevator.com/transformation/digital-grass-greener/), Gregor Hohpe ostrzega przed klasycznym błędem, jakim jest przenoszenie tradycyjnych ograniczeń kontroli na chmurę i cyfryzację. Dla banków transformacja cyfrowa wymaga przemyślenia samej natury kosztów i kompromisów w zarządzaniu, zamiast odtwarzania silosów zatwierdzeń na nowoczesnych architekturach.
* **Aktywna odporność wobec dryfu architektonicznego**: Microsoft Azure podkreśla w [*Your architecture diagram is not your resilience*](https://azure.microsoft.com/en-us/blog/your-architecture-diagram-is-not-your-resilience/), że odporność SI nie jest statycznym stanem ujętym na schemacie, ale dynamiczną właściwością, którą należy ciągłe testować. Z integracją zależności AI (API inferencji, pipeline’y RAG) systemy muszą być zaprojektowane tak, aby działały sprawnie nawet w przypadku niedostępności lub halucynacji modelu AI partnera.
* **Suwerenność Cyfrowa i Chmura Bankowa**: AWS formalizuje [*Digital Sovereignty Lens for the Well-Architected Framework*](https://aws.amazon.com/blogs/architecture/announcing-the-aws-digital-sovereignty-well-architected-lens/), oparty na 5 filarach: lokalizacja danych, kontrole dostępu, ciągłość działania, przenośność i audytowalność. Kluczowy framework dla naszych decyzji dotyczących hostingu hybrydowego.
* **FinOps i Efektywność na Poziomie Sprzętowym**: Cloudflare demonstruje w [*Saving another 100TB of RAM with math (and Rust)*](https://blog.cloudflare.com/saving-100-tb-of-ram-with-math/) i [*DNS Cache Memory Optimization*](https://blog.cloudflare.com/dns-cache-memory-optimization-1111/), że niskopoziomowa re-inżynieria algorytmiczna (spójne hashowanie, struktury Rust) pozwala zaoszczędzić setki terabajtów RAM. Z kolei Netflix dzieli się [*Stratum Container Right-Sizing*](https://netflixtechblog.medium.com/netflix-stratum-media-processing-automated-container-right-sizing-ddf9aa68a801?source=rss-c3aeaf49d8a4------2), systemem automatycznego dostosowywania pamięci i CPU w celu zwalczania nadmiernego, „zapobiegawczego” przydzielania zasobów kontenerom.

---

## 2. 🏗️ Architektura Skalowalna & Inżynieria Oprogramowania

Powszechne stosowanie kodu generowanego przez AI przesuwa wąskie gardło inżynierii oprogramowania z *kodowania* na *przegląd kodu* i *zarządzanie kontekstem*.

* **Wzorzec AI Gateway do odsprzęgania ewolucji LLM**: InfoQ przedstawia w artykule [*An Evolutionary Architecture Pattern for Managing AI’s Pace of Change*](https://www.infoq.com/articles/evolutionary-architecture-pattern/) centralną rolę AI Gateway. Ten wzorzec umożliwia scentralizowane routowanie semantyczne, filtrowanie zabezpieczeń i audytowalność bez wpływu na komponenty biznesowe aplikacji.
* **MCP Stateless: Znaczące uproszczenie skalowalności**: AWS Architecture analizuje kluczową aktualizację protokołu [*Model Context Protocol (MCP went stateless)*](https://aws.amazon.com/blogs/architecture/mcp-went-stateless-is-your-aws-mcp-server-deployment-well-architected/). Poprzez usunięcie zarządzania stanem sesji z protokołu bazowego, architektury agentów eliminują *sticky sessions* i integrują się teraz z prostymi, horyzontalnymi bramkami routingu (Round-Robin). Luca Rossi omawia również najlepsze praktyki projektowe w [*How to Design a Good MCP Server*](https://refactoring.fm/p/how-to-design-a-good-mcp-server/).
* **Obserwowalność w czasie rzeczywistym i odporność zależności**: Netflix dzieli się doświadczeniami dotyczącymi dynamicznego mapowania topologii usług za pomocą strumieni eBPF i Kafka w [*Building Service Topology at Scale*](https://netflixtechblog.com/building-service-topology-at-scale-architecture-challenges-and-lessons-learned-f4b792f3f0d8?source=rss-c3aeaf49d8a4------2), podkreślając znaczenie *reactive backpressure* w ochronie systemów podczas poważnych incydentów.

---

## 3. 🧠 Dane & Agentic AI

AI agentowe ewoluuje z gadżetu konwersacyjnego w autonomiczny system rozproszony, wymagający rygorystycznej inżynierii porównywalnej do systemów transakcyjnych.

* **"Podatek Orchestratora" i odsprzęganie kontekstu**: W artykule [*The Orchestrator's Tax*](https://martinfowler.com/articles/orchestrator-tax.html) Martin Fowler przypomina, że główna zaleta architektury multi-agent nie polega jedynie na równoległym wykonywaniu zadań, ale na ochronie okna kontekstowego (*context window*) głównego orchestratora przed przeciążeniem poznawczym.
* **Zaufanie i Stopniowa Autonomia**: AWS Architecture formalizuje framework [*Closing the AI agent trust gap with graduated autonomy*](https://aws.amazon.com/blogs/architecture/closing-the-ai-agent-trust-gap-with-graduated-autonomy/). Zamiast przyznawać agentom autonomnym binarne uprawnienia (wszystko albo nic), system dynamicznie przypisuje im permisje na podstawie zmierzonego poziomu niezawodności i odwracalności ich działań.
* **Platformy Agent-First i Zarządzanie Tożsamością**: Microsoft wprowadza koncepcję platform *Agent-First* w [*Designing agent-first platforms*](https://azure.microsoft.com/en-us/blog/designing-agent-first-platforms-what-changes-when-agents-do-the-work/), opartych na Entra Agent ID, aby wyposażyć agentów w własną, weryfikowalną i audytowalną tożsamość w dziennikach przedsiębiorstwa.
* **Powiązanie AI z determinantami i kontekstem**: Neo4j demonstruje w [*What is contextual retrieval?*](https://neo4j.com/blog/agentic-ai/contextual-retrieval/) wkład grafu wiedzy (GraphRAG) w zasilanie długoterminowej pamięci i śladowalności decyzji agentów.
* **Industrializacja ewaluacji (LLM-as-a-Judge)**: Netflix opisuje swój kompleksowy framework ciągłej ewaluacji w [*The Lifecycle of LLM-as-a-Judge*](https://netflixtechblog.medium.com/the-lifecycle-of-llm-as-a-judge-building-aligning-and-monitoring-at-scale-c95bd8283508?source=rss-c3aeaf49d8a4------2), kładąc nacisk na pętlę sprzężenia zwrotnego z udziałem człowieka (*Human-in-the-Loop*), aby zapobiegać cichej derywacji modeli oceniających.

## 4. 💻 Agent Deweloper & Programista Wzmocniony

Koszt przeglądu kodu w erze LLM przesuwa wartość inżynierii w kierunku opanowania kontekstu i jakości recenzji.

* **Koszt przeglądu kodu w erze LLM**: GitHub Engineering analizuje przesunięcie kosztów inżynierii w artykułach [*The cost of saying yes has changed*](https://github.blog/engineering/the-cost-of-saying-yes-has-changed/) oraz [*Better tools made Copilot code review worse*](https://github.blog/ai-and-ml/github-copilot/better-tools-made-copilot-code-review-worse-heres-how-we-actually-improved-it/). Podczas gdy napisanie pierwszej wersji nie generuje już kosztów, kluczowym kryterium decyzyjnym człowieka pozostaje **Total Cost of Ownership** (safety, compliance, maintenance). GitHub zredukował o 20% koszty automatycznego przeglądu, ograniczając zbędne gromadzenie kontekstu, aby naśladować skupioną uwagę ludzkiego recenzenta.

---

## 5. 🏦 AI & Bankowość

W silnie regulowanym sektorze, probabilistyczna AI musi być ściśle otoczona mechanizmami deterministycznymi i audytowalnymi.

* **Powiązanie AI z determinizmem**: Capital One przypomina w [*Beyond the hallucination: Why AI needs deterministic math*](https://medium.com/capital-one-tech/beyond-the-hallucination-why-ai-needs-deterministic-math-aa9c448479ab?source=rss----3db3a67cb648---4), że probabilistyczna AI nigdy nie powinna bezpośrednio wykonywać obliczeń finansowych. Prawidłowa architektura otacza LLM **deterministycznymi wrapperami**, gwarantującymi zgodność regulacyjną (BCBS 239, RODO) oraz śledzalność decyzji.

---

## 📊 Infografika Techniczna Tygodnia

![Running Apache Spark Jobs on IBM watsonx.data](https://cdn-images-1.medium.com/max/1024/1*iEnJfBaAgT9D6-V7aF5WxQ.png)
*Źródło: [IBM Data & watsonx — Running Apache Spark Jobs on IBM watsonx.data](https://medium.com/ibm-data-ai/running-apache-spark-jobs-on-ibm-watsonx-data-1467f3b7b1f0?source=rss----59d66ec33f83---4)*

### Analiza dla Architektury Bankowej:

Przedstawiona powyżej architektura ilustruje modernizację przetwarzania danych na dużą skalę na platformie **IBM watsonx.data** – wzorzec szczególnie dostosowany do wymagań sektora bankowego.

1. **Oddzielenie API REST & Asynchroniczna Ingestia**: W przeciwieństwie do podejść legacy opartych na `spark-submit` z bezpośrednim dostępem do węzłów obliczeniowych, punkt wejścia realizowany jest tutaj poprzez **zabezpieczone tokenem IAM API REST**. Pozwala to na orchestrację zadań analitycznych z naszych planistów przedsiębiorczych (np. Control-M lub Airflow) bez narażania infrastruktury wykonawczej.
2. **Architektura Lakehouse & Otwarty Format (Apache Iceberg)**: Zadania PySpark przeprowadzają transformację i ładują dane strukturalne bezpośrednio do **Cloud Object Storage (COS)** w formacie **Apache Iceberg**. Dla naszej grupy wzorzec ten zapewnia pełną interoperacyjność między silnikami analitycznymi (Presto, Spark, Db2) bez fizycznej duplikacji danych, odpowiadając bezpośrednio na nasze wyzwania FinOps.
3. **Bezpieczeństwo, Audytowalność & Śledzalność**: Natywna integracja kontroli dostępu IAM na każdym etapie (zgłaszanie zadania, dostęp do bucketu z kodem Python, zapis do tabeli docelowej) gwarantuje śledzalność zgodną z wymogami regulacyjnymi (BCBS 239 i RODO), kluczową podczas audytów naszych regulacyjnych pipeline’ów.

## 🗺️ Strategiczna Mapa Wardleya Tygodnia

![Wardley Map - A good enough map](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEis7Jrf_1Hy_mo_wV3aRbkan8-1IbQI1YhzuyWJt4soGNWFQvA6tL1tV5QKk_-A0iRR1HcyEzpGqZkHGU0AGpn390Y5hR2DB20-nwrbNfEqrmrK5rrjLjdeofZfCzs6CHyrXVSaH8lFMT9UdSkLM7DfCbt2zDrIXqkLFadV4Xg6H4sTn-StJzlWKQ/w400-h281/graph.png)
*Źródło: [Simon Wardley (Gardeviance) — A good enough map](https://blog.gardeviance.org/2024/02/a-good-enough-map.html)*

### Strategiczna Analiza Architektury:

Zastosowanie metody mapowania Simona Wardleya do naszej infrastruktury Cloud i AI ujawnia kluczowe ruchy przemysłowe:

1. **Komodytyzacja komponentów infrastrukturalnych i obliczeniowych**: Oś pozioma (od *Początku* do *Komodytyzacji*) potwierdza, że obliczenia inferencyjne, pamięć masowa obiektowa i wykonywanie kontenerów są dzisiaj usługami powszechnymi (*Commodities*). Próba odbudowy platform hostingowych na zamówienie zamiast wykorzystania zarządzanych usług chmurowych (na GCP, AWS lub IBM Cloud) generuje szkodliwy dług organizacyjny.

2. **Przesunięcie wartości w kierunku danych biznesowych i kontekstu**: Podczas gdy bazowe modele językowe (LLM) szybko migrują w kierunku standardowych produktów/komodytów (wspierane przez rozwój modeli *open-weight*), prawdziwa wartość różnicująca banku przesuwa się w górę pionowego łańcucha wartości. Wartość tkwi obecnie w naszych **grafach wiedzy (GraphRAG)**, **repozytoriach semantycznych** oraz zdolności do zabezpieczania kontekstu aplikacyjnego.

3. **Inercja organizacyjna i odpowiedź architektoniczna**: Mapa uwypukla inercję spowodowaną tradycyjnymi procesami zatwierdzania, gdy stosuje się je do komponentów ewoluujących w kierunku komodytyzacji. Wdrożenie **bramek agnostycznych (AI Gateways)** oraz przyjęcie **standardów stateless (takich jak MCP)** stanowi strategiczny dźwignię, aby uwolnić zespoły developerskie, jednocześnie utrzymując barierę kontroli przedsiębiorstwa.

---

## 🏢 Rzeczywiste Projekty Skalowane

* **Netflix — Automatyczne Dopasowywanie Rozmiaru Kontenerów**: System [*Stratum*](https://netflixtechblog.medium.com/netflix-stratum-media-processing-automated-container-right-sizing-ddf9aa68a801?source=rss-c3aeaf49d8a4------2) dynamicznie reguluje CPU i pamięć, zwalczając nadmierne przydzielanie zasobów na skalę tysięcy usług.
* **Cloudflare — Niskopoziomowa Optymalizacja Pamięci**: Dzięki [*optymalizacji matematycznej i Rust*](https://blog.cloudflare.com/saving-100-tb-of-ram-with-math/), Cloudflare oszczędza 100 TB RAM-u w swojej globalnej infrastrukturze DNS.
* **GitHub — Przegląd Kodu AI w Skali**: Ograniczenie akumulacji kontekstu pozwoliło GitHubowi zredukować o 20% koszty automatycznego przeglądu kodu za pomocą [*Copilot*](https://github.blog/ai-and-ml/github-copilot/better-tools-made-copilot-code-review-worse-heres-how-we-actually-improved-it/), dowodząc, że skupiona uwaga lepiej imituje ludzką ekspertyzę.
* **Netflix — Topologia Usług w Czasie Rzeczywistym**: Za pomocą [*eBPF i Kafka*](https://netflixtechblog.com/building-service-topology-at-scale-architecture-challenges-and-lessons-learned-f4b792f3f0d8?source=rss-c3aeaf49d8a4------2), Netflix dynamicznie mapuje zależności z reaktywnym przeciwciśnieniem dla odporności.

## 🚀 Projekty pilotażowe do uruchomienia w ciągu 3 miesięcy

Aby przekształcić tę czuwanie w wartość operacyjną, oto 4 propozycje projektów pilotażowych (*PoC / MVP*), które są bezpośrednio zgodne z naszymi priorytetami strategicznymi:

### Projekt 1: Wdrożenie Bramy AI (AI Gateway) i MCP Stateless
- **Cel**: Zweryfikować zdolność scentralizowanej bramy do stosowania reguł routingu semantycznego, kontroli kosztów i bezpieczeństwa na serwerach narzędzi MCP *stateless* bez pogorszenia opóźnień (<15 ms narzutu).
- **Zakres zespołu**: 1 Architekt Rozwiązań, 2 Inżynierów DevOps/Cloud, 3 Deweloperów Backend (Go/Java), 2 Inżynierów Bezpieczeństwa, 1 Data Engineer, 1 Tech Lead (~10 osób).
- **Czas trwania i kamienie milowe**:
  - *M1*: Wdrożenie AI Gateway w środowisku Sandbox i implementacja protokołu MCP Stateless dla 2 wewnętrznych usług.
  - *M2*: Integracja dynamicznego routingu (wewnętrzny model *open-weight* vs zewnętrzne API zarządzane) oraz wstrzyknięcie zabezpieczeń.
  - *M3*: Testy obciążeniowe (1000 żądań/sek) i raportowanie metryk FinOps.
- **Kryteria sukcesu**: 100% żądań audytowanych z własną tożsamością; redukcja kosztów tokenów o 25% dzięki inteligentnemu routingowi; dodatkowy czas odpowiedzi < 15 ms.
- **Ryzyka**: Opóźnienia w routingu semantycznym ➔ Wykorzystanie ultra-lekkich modeli ambasadorów (np. *Small Language Models / MoE*) na poziomie proxy *edge*.

### Projekt 2: Framework Stopniowej Autonomii dla Agentów Wsparcia IT
- **Cel**: Przetestować model dynamicznego upoważniania (*Graduated Autonomy*), w którym agent AI dokonywałby napraw w systemie informatycznym w zależności od swojego wskaźnika zaufania i poziomu odwracalności działań.
- **Zakres zespołu**: 1 Architekt Bezpieczeństwa/IAM, 2 Deweloperów Python/AI, 2 Inżynierów SRE, 1 Tech Lead, 2 Ekspertów Dziedzinowych (IT Operations), 1 Product Owner, 1 UX Designer (~10 osób).
- **Czas trwania i kamienie milowe**:
  - *M1*: Modelowanie polityk dostępu Cedar/IAM i zdefiniowanie siatki odwracalności działań IT.
  - *M2*: Rozwój agenta infrastruktury podłączonego do Bedrock AgentCore / Azure Foundry oraz integracja zatwierdzenia ludzkiego (*HITL*).
  - *M3*: Wdrożenie w ograniczonym środowisku produkcyjnym dla zarządzania resetowaniem kont i diagnozowaniem drobnych incydentów.
- **Kryteria sukcesu**: Zero nieautoryzowanych działań destrukcyjnych; redukcja średniego czasu rozwiązywania problemów (*MTTR*) o 40% w zakresie pilotażu; 100% śladów audytu.
- **Ryzyka**: Ryzyko niekontrolowanej eskalacji uprawnień ➔ Ścisła izolacja procesu kontroli polityk poza czasem wykonania agenta (*out-of-process Policy Engine*).

### Projekt 3: Optymalizacja FinOps poprzez Automatyczne Dopasowanie Kontenerów (*Right-Sizing*)
- **Cel**: Wdrożyć mechanizm automatycznego dostosowywania zasobów CPU/pamięci (*Container Right-Sizing*) wzorowany na modelu Stratum Netflix na naszych klastrach Kubernetes (AKS/EKS).
- **Zakres zespołu**: 1 Architekt Cloud, 3 Inżynierów FinOps/Platform, 2 Deweloperów Kubernetes, 1 Ekspert ds. Wydajności, 1 Tech Lead, 1 Product Owner (~9 osób).
- **Czas trwania i kamienie milowe**:
  - *M1*: Wdrożenie sond obserwowalności i zbieranie rzeczywistych metryk zużycia dla niekrytycznej przestrzeni nazw aplikacji.
  - *M2*: Implementacja algorytmu analizy profili obciążenia i generowanie zautomatyzowanych rekomendacji dotyczących podziału kontenerów.
  - *M3*: Aktywacja automatycznego zmiany rozmiaru w środowiskach *staging* i *pre-production*.
- **Kryteria sukcesu**: Redukcja o co najmniej 20% zarezerwowanych, niewykorzystanych zasobów pamięci i CPU; brak incydentów *OOM* (*Out Of Memory*) podczas testów obciążeniowych.
- **Ryzyka**: Ryzyko niedostatecznego zaopatrzenia w zasoby przy nieoczekiwanych szczytach obciążenia ➔ Ustalenie minimalnych, niezmiennych progów bezpieczeństwa (*buffers*) i integracja z metrykami KEDA.

### Projekt 4: Ciągła Ocena Dryfu LLM za pomocą wzorca "LLM-as-a-Judge"
- **Cel**: Wdrożyć zautomatyzowany potok oceny jakości odpowiedzi generatywnych dla przypadku użycia bankowego (analiza zgodności regulacyjnej) z pętlą dostosowawczą z udziałem człowieka.
- **Zakres zespołu**: 1 Architekt Data/AI, 3 Data Scientists / ML Engineers, 2 Deweloperów Backend, 2 Ekspertów Biznesowych (Compliance), 1 Menedżer Governance Danych, 1 PO (~10 osób).
- **Czas trwania i kamienie milowe**:
  - *M1*: Utworzenie zbioru danych referencyjnych (*"Gold Dataset"*) we współpracy z zespołem Compliance i wybór modelu oceniającego.
  - *M2*: Wdrożenie zautomatyzowanego potoku oceny i ustalenie metryk wiarygodności, trafności i bezpieczeństwa.
  - *M3*: Symulacja dryfów behawioralnych i walidacja zdolności systemu do alertowania i blokowania niezgodnych odpowiedzi.
- **Kryteria sukcesu**: Wskaźnik zgodności między LLM-Judge a oceną ludzką > 90%; wykrywanie halucynacji w mniej niż 2 sekundy.
- **Ryzyka**: Stronniczość lub dryf samego modelu oceniającego ➔ Regularny audyt w trybie *blind* poprzez losowe próbkowanie przekazywane ekspertom biznesowym.

---
**💬 Pytanie do dyskusji:** W obliczu eksplozji kosztów związanych z nadmiernym obciążeniem okien kontekstowych, czy powinniście postawić na ścisłe ograniczenie kontekstu przesyłanego do głównego modelu, czy też zainwestować masowo w rozproszone architektury multi-agentowe, pomimo „opłaty koordynacyjnej”, jaką one pociągają?
