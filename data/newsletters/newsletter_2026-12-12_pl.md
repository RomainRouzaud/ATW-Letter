# 🚀 **Monitoring Technologiczny T50: Agenci autonomiczni, chmura suwerenna i dług techniczny w centrum uwagi**

W tym tygodniu następuje przełom: agentowa AI nie tylko wspiera dewelopera, ale radykalnie transformuje nasze pipeline'y CI/CD, strategie infrastruktury (od bare-metal po chmurę suwerenną) oraz obowiązki związane z governance. Między ogłoszeniem modeli zdolnych do rozumowania przez 24 godziny z rzędu, incydentami supply chain wymierzonymi w narzędzia do kodowania AI oraz presją regulacyjną (DORA, EU AI Act, MiCA), bankowe CIO staje w obliczu bezprecedensowego przyspieszenia. Oto nasza strategiczna analiza.

## 1. 🔄 Racjonalizacja i Upraszczanie SI

Racjonalizacja nie jest już opcją: staje się warunkiem ekonomicznego przetrwania. **Railway** pokazuje, że mając zaledwie 48 pracowników, można obsługiwać 5 milionów użytkowników, łącząc własne szafy bare-metal z wynajmowaną pojemnością chmurową, zarządzane przez inteligentny orkiestrator decydujący o rozmieszczeniu workloadów zgodnie z kosztami ([czytaj artykuł](https://newsletter.pragmaticengineer.com/p/building-a-bare-metal-cloud-provider)). To hybrydowe podejście "FinOps native" bezpośrednio nas skłania do refleksji nad własnymi strategiami hostingu.

W zakresie obserwowalności, **Bajaj General Insurance** zredukował opóźnienie wyszukiwania logów z 40-60 sekund do poniżej jednej sekundy na 15 TB danych, migrując do Amazon OpenSearch Service z tiered storage, eliminując krytyczny SPOF ([AWS Architecture Blog](https://aws.amazon.com/blogs/architecture/how-bajaj-general-insurance-achieved-sub-second-log-search-with-amazon-opensearch-service/)). **Capital One** promuje standaryzację z OpenTelemetry, aby oddzielić zbieranie telemetrii od jej wizualizacji, unikając vendor lock-in w całym rozproszonym SI ([Capital One Tech](https://medium.com/capital-one-tech/centralized-observability-with-opentelemetry-e2ac6ad5a998)).

AWS ułatwia racjonalizację architektur service mesh dzięki **ELB for Envoy** w GA: zarządzane patchowanie, izolacja Nitro w VPC klienta, przy zachowaniu konfiguracji xDS ([InfoQ](https://www.infoq.com/news/2026/12/elb-envoy-generally-available/)). Wreszcie, **GitHub** szczegółowo opisuje swoją migrację do Azure multi-region (przeniesiono 46 głównych baz MySQL, klastry Kubernetes >1000 węzłów) ze strategiami load shedding według priorytetów i ćwiczeniami DR w 4 minuty 40 ([GitHub Engineering](https://blog.github.com/news-insights/company-news/github-availability-report-november-2026/)).

## 2. 🏗️ Architektura Ewolucyjna i Inżynieria Oprogramowania

**Simon Wardley** przypomina nam poprzez swoje Wardley Maps, że strategia architektoniczna powinna opierać się na mapowaniu ewolucji komponentów (Genesis → Commodity), aby podejmować decyzje, gdzie inwestować, a gdzie komodytyzować ([Better for Less](https://medium.com/wardleymaps/better-for-less-58fe8c0a3aaa), [A good enough map](https://blog.gardeviance.org/2024/02/a-good-enough-map.html)). Takie podejście obnaża antywzorce masowego outsourcingu przez LOT-y oraz kosztownego change control.

W zakresie modelowania biznesowego **Domain-Driven Design** (Bounded Contexts, Ubiquitous Language) pozostaje niezbędny do wyrównania kodu ze złożonymi regułami biznesowymi bankowości, niezależnie od tego, czy architektura jest monolityczna, czy mikrousługowa ([ByteByteGo](https://blog.bytebytego.com/p/domain-driven-design-ddd-demystified-182)). Jeśli chodzi o spójność danych rozproszonych, **ByteByteGo** przedstawia kompleksową mapę modeli (eventual, causal, linearizability), aby arbitrażować między silną spójnością (salda kont) a rozluźnioną (analityka) ([The Full Spectrum Of Data Consistency Models](https://blog.bytebytego.com/p/the-full-spectrum-of-data-consistency)).

**Capital One** szczegółowo opisuje swoją architekturę cell-based dla workloads długotrwałego distributed compute (Ray, Spark) z zarządzaniem drainage i checkpointing multi-AZ ([Capital One Tech](https://medium.com/capital-one-tech/cell-architecture-for-distributed-compute-79ef14a94a33)). **Netflix** eksternalizuje inference poprzez Triton Inference Server i Open Inference Protocol, obsługując 1 milion requests/sekundę na setkach typów modeli (od classical ML po LLM) w architekturze odsprzężonej od JVM ([Netflix Tech Blog](https://netflixtechblog.com/inference-in-netflixs-model-serving-from-classical-ml-to-llms-28ba6b9b08f1)). Wreszcie **Cloudflare** prognozuje pilną migrację do PQC (post-quantum cryptography) do stycznia 2027 w przypadku certyfikatów TLS, po wykryciu przez AI luk matematycznych w P-256 ([Cloudflare Blog](https://blog.cloudflare.com/pq-your-domain/)).

## 3. 🧠 Data & Agentic AI

Governance danych spotyka się z generatywną AI w **IBM watsonx.data Intelligence**: semantic enrichment metadanych DB2 oraz Text-to-SQL umożliwiają zapytania w języku naturalnym do wrażliwych danych bankowych (ekspozycje ryzyka, transakcje) w sposób traceable i zgodny z regulacjami ([IBM Data & AI](https://medium.com/ibm-data-ai/ibm-watsonx-data-intelligence-metadata-enrichment-text-to-sql-bf03eef1451b)).

W obszarze wykrywania oszustw i AML **Neo4j GraphAware Hume 3.3** wprowadza Agentic GraphRAG z odpowiedziami traceable aż do źródła (Maestro Deep Read) oraz "Bring Your Own Data" do integracji plików CSV z grafem dochodzeniowym bez konieczności kodowania ([Neo4j Blog](https://neo4j.com/blog/news/graphaware-hume-3-3/)). **AWS Neptune** zabezpiecza multi-team graphs poprzez Tag-Based Access Control (TBAC) w celu segregacji AML vs KYC ([AWS Neptune Blog](https://aws.amazon.com/blogs/database/securing-multi-team-amazon-neptune-with-tag-based-access-control/)).

W kontekście suwerenności **Microsoft Ignite 2026** zapowiada Azure Foundry Local na Azure Local z confidential computing (AMD SEV-SNP, Intel TDX, confidential GPUs wkrótce), umożliwiając lokalne uruchamianie agentów AI (fraud, KYC, scoring) z gwarancją data residency i zgodności z DORA ([Azure Blog](https://azure.microsoft.com/en-us/blog/from-sovereign-datacenters-to-the-factory-floor-azure-on-your-terms-at-microsoft-ignite-2026/)). **Meltwater** ilustruje multi-tier architecture Elasticsearch (hot/warm/cold/vector) na Graviton4 dla miliardów documents z sub-second latency ([AWS Architecture Blog](https://aws.amazon.com/blogs/architecture/how-meltwater-boosted-elasticsearch-performance-with-aws-graviton4/)). **IBM Instana** zapewnia observability agentów AI poprzez Task Hierarchy i Trajectory (ReAct: Thought/Action/Observation) do śledzenia rozumowania i wykrywania anomalies ([IBM Cloud](https://medium.com/ibm-cloud/a-walkthrough-of-task-hierarchy-and-trajectory-in-instana-6d5ef8f92dd6)). Na koniec **AWS AgentCore Memory** wprowadza attribute filtering dla agentów na dużą skalę (200 interactions, 5000 concurrent sessions) ([Off-by-none](https://offbynone.io/issues/371/)).

## 4. 💻 Agent deweloperski i deweloper wspomagany

W tym tygodniu potwierdza się skalowanie autonomicznych agentów oprogramowania (SWE agents). **OpenAI GPT-6.3 Astra** wyróżnia się w Terminal-Bench 4.1 kosztem zadania podzielonym przez 10 oraz trybem "persistent reasoning" umożliwiającym 24h autonomicznej pracy nad złożonymi refaktoryzacjami ([Simon Willison](https://simonwillison.net/2026/Dec/11/gpt-63-astra/)). **JetBrains** szczegółowo opisuje integrację RAG pipeline do semantycznego wyszukiwania kodu w Claude Code/Codex, z plikami instrukcji (CLAUDE.md), hooks prefetch oraz benchmarkami offline do mierzenia rzeczywistych zysków ([JetBrains AI](https://blog.jetbrains.com/ai/2026/12/building-a-rag-pipeline-for-semantic-code-search-a-developer-diary-and-field-notes-2/)). Ich model **Mellum2.1 Instruct** (MoE 12B/2.5B) oferuje odpowiedzi 1,8x szybsze dla prostych zadań agentów, idealny do wnioskowania lokalnego ([JetBrains AI](https://blog.jetbrains.com/ai/2026/11/mellum2-1-instruct-is-out-bringing-faster-answers-for-coding-agents/)).

Pipeline'y CI/CD muszą się dostosować: **Stripe** produkuje ponad 1000 scalonych PR przez swoich agentów "Minions" przy 50 000 buildów/tydzień, wymagając krótkich pętli feedbacku, cache'owania opartego na treści oraz DAG dla pipeline'ów ([Refactoring.fm](https://refactoring.fm/p/how-ai-is-changing-cicd)). **Anthropic** wyjaśnia, jak utrzymać jakość przeglądu, gdy wolumen PR podwajał się co 45 dni: automatyczne sortowanie zmian wymagających przeglądu przez człowieka, redukcja revertów o dwie trzecie, siedmiokrotne zwiększenie dostarczonych zmian ([Claude Blog](https://claude.dev/blog/our-prs-doubled-every-45-days/)). Ostrzegają również przed antywzorcami "agent harnesses" w celu zabezpieczenia wdrożenia Claude Code w przedsiębiorstwie ([Claude Blog](https://claude.dev/blog/unhobbling-agent-harnesses/)).

**Mozilla** wykorzystała GPT-6 Cyber do znalezienia 146 błędów w Firefoxie w 3 tygodnie, z walidacją poprawek przez człowieka (human-in-the-loop) ([OpenAI](https://openai.com/business/customer-stories/mozilla-firefox-security)). **Addy Osmani** ostrzega przed "agentic skill decay": bez celowego uczenia się deweloperzy tracą swoją ekspertyzę, delegując zbyt wiele do AI, osłabiając utrzymywalność SI ([Addy Osmani](https://addyosmani.com/blog/agentic-skill-decay/)). W kontekście brownfield szczegółowo opisuje strategie wdrażania agentów na legacy codebase bankowych bez pogarszania długu technicznego ([Addy Osmani](https://addyosmani.com/blog/brownfield-agentic-engineering/)).

Bezpieczeństwo łańcucha dostaw jest krytyczne: incydent **GitHub** z maja 2026 (złośliwe rozszerzenie VS Code Nx Console kradnące token OAuth i kopiujące 4300 repozytoriów) podkreśla znaczenie rotacji credentials i zarządzania dostępem w środowiskach DevSecOps ([GitHub Blog](https://blog.github.com/security/update-on-the-may-2026-github-security-incident/)). **Sourcegraph** proponuje zapytania AI do szybkiego wykrywania aplikacji podatnych na CVE-2026-142748 (NemesIIS) ukierunkowanych na ASP.NET ([Sourcegraph](https://sourcegraph.com/blog/dotnet-framework-aspnet-cve-2026-142748-find-affected-apps)).

W zakresie ewaluacji **Qodo** kwestionuje pomiar fałszywych negatywów w przeglądach kodu AI oraz równowagę sygnał/szum poprzez GitHub ReviewBench ([Qodo](https://www.qodo.ai/blog/how-much-should-a-code-reviewer-say-qodo-on-githubs-reviewbench/)). **Martin Fowler** donosi, że wysoki dług techniczny (CodeScene score 2.8 vs 9.7) zwiększa koszt przeglądu przez agentów AI z 22 do 35%, przy czym "Complex Method" i "Complex Conditional" są najbardziej kosztowne ([Martin Fowler](https://martinfowler.com/fragments/2026-11-20.html)). **Cursor** (pozyskanie 60M$, integracja z Supermaven) konsoliduje rynek agentowych IDE, kwestionując governance generowanego kodu i vendor risk ([Cursor](https://cursor.com/blog/supermaven), [Cursor](https://cursor.com/blog/series-a)). Wreszcie **Cloudflare** udostępnia open-source Infire, swój silnik wnioskowania w Rust zoptymalizowany pod kątem przepustowości GPU i bezpieczeństwa pamięci, wspierający Kimi K2.5 i "Agent Swarm" ([Cloudflare](https://blog.cloudflare.com/open-sourcing-infire/)).

## 5. 🏦 IA & Métiers Bancaires : Retail, Asset Management, CIB & Digital Assets

### Retail Banking (Bankowość detaliczna)
**Entity resolution** na dużą skalę (blocking, matching, clustering) pozwala budować wiarygodne repozytoria klientów (Customer 360) i zapewniać zgodność KYC/AML poprzez identyfikację rzeczywistych podmiotów kryjących się za wieloma opisami ([The Morning Paper](https://blog.acolyer.org/2020/12/14/entity-resolution/)). Wykrywanie oszustw transakcyjnych w czasie rzeczywistym opiera się na architekturach grafowych (Neptune/Neo4j) oraz modelach inferencji na poziomie 1M RPS, jak w Netflix ([Netflix Tech Blog](https://netflixtechblog.com/inference-in-netflixs-model-serving-from-classical-ml-to-llms-28ba6b9b08f1)). Scoring kredytowy w czasie rzeczywistym korzysta z suwerennych infrastruktur (Azure Foundry Local) do przetwarzania wrażliwych danych on-premise z wykorzystaniem confidential computing ([Azure Blog](https://azure.microsoft.com/en-us/blog/from-sovereign-datacenters-to-the-factory-floor-azure-on-your-terms-at-microsoft-ignite-2026/)).

### Asset Management (Zarządzanie aktywami)
Agentic GraphRAG (Neo4j Hume 3.3) umożliwia odpytywanie nieustrukturyzowanych dokumentów (raporty finansowe, rozmowy o wynikach) z odpowiedziami możliwymi do prześledzenia, co jest kluczowe dla automatycznej syntezy i analizy sentymentu rynkowego ([Neo4j Blog](https://neo4j.com/blog/news/graphaware-hume-3-3/)). Zarządzany Text-to-SQL (IBM watsonx) demokratyzuje dostęp do danych strukturalnych (portfele, ekspozycje) za pomocą języka naturalnego, z pełną audytowalnością na potrzeby zgodności ESG i raportowania regulacyjnego ([IBM Data & AI](https://medium.com/ibm-data-ai/ibm-watsonx-data-intelligence-metadata-enrichment-text-to-sql-bf03eef1451b)).

### Corporate & Investment Banking (CIB / Bankowość korporacyjna i inwestycyjna)
Automatyczna ekstrakcja i audyt złożonych kontraktów (term sheets, prospekty emisyjne, 100-stronicowe OWU) przez IA, jak wspomina Martin Fowler, drastycznie skracają czas Due Diligence ([Martin Fowler](https://martinfowler.com/fragments/2026-11-20.html)). Modelowanie ryzyka i wycena instrumentów pochodnych w czasie rzeczywistym opierają się na rozłączonych architekturach inferencji (Triton) i strumieniach danych czasu rzeczywistego ([Netflix Tech Blog](https://netflixtechblog.com/inference-in-netflixs-model-serving-from-classical-ml-to-llms-28ba6b9b08f1)). Monitorowanie rynków i wykrywanie nadużyć rynkowych wykorzystują grafy danych (Neptune TBAC) do śledzenia relacji między podmiotami ([AWS Neptune Blog](https://aws.amazon.com/blogs/database/securing-multi-team-amazon-neptune-with-tag-based-access-control/)).

### Digital Assets & Crypto
**Bruce Schneier** opisuje oszustwo typu „address poisoning" (adresy podobne do oryginału), które w ciągu 3 lat détournowało 89 mln USD w USDT, podkreślając znaczenie proaktywnego monitoringu on-chain i rygorystycznej weryfikacji adresów dla custody instytucjonalnego ([Bruce Schneier](https://www.schneier.com/blog/archives/2026/12/stealing-cryptocurrency-using-look-alike-addresses.html)). Zgodność z MiCA i Travel Rule wymagają zautomatyzowanych infrastruktur raportowania i wykrywania anomalii on-chain, z deterministycznymi zabezpieczeniami dla zarządzania ryzykiem płynności DeFi.

## 📊 Infografika Techniczna Tygodnia

![IBM watsonx.data Intelligence: Architektura Text-to-SQL z semantycznym wzbogacaniem metadanych](https://cdn-images-1.medium.com/max/1024/1*oLp0hUImLEn__rp5nDmLmA.png)

**Analiza dla dużej grupy bankowej :**
Ta architektura ilustruje wzorzec **Semantic Layer + zarządzany Text-to-SQL**, krytyczny dla naszych wyzwań związanych z zgodnością. Widać tu :
- **Warstwa ingestii** : połączenie ze źródłami DB2 (core banking, ryzyko, transakcje) za pośrednictwem bezpiecznych konektorów.
- **Wzbogacenie semantyczne** : stosowanie terminów biznesowych, opisów i ocen jakości do metadanych (Metadata Enrichment), tworząc "słownik" biznesowy współdzielony między IT a biznesem.
- **Silnik Text-to-SQL** : tłumaczenie języka naturalnego na zoptymalizowane zapytania SQL, z warstwą zarządzania (audit logs, maskowanie danych wrażliwych zgodnie z uprawnieniami).
- **API FastAPI** : bezpieczna ekspozycja usługi dla agentów AI lub interfejsów biznesowych (chatbot KYC, kopilot ryzyka).

**Wyzwania operacyjne :** Ta architektura pozwala wdrażać niezawodnych agentów AI na naszych wrażliwych danych bankowych bez bezpośredniego ujawniania złożonych schematów technicznych. Zarządzanie jest wbudowane od fazy projektowania (RODO, audytowalność zapytań). W przypadku skalowania na IBM Cloud należy zwrócić uwagę na opóźnienia wzbogacania metadanych przy dużych wolumenach oraz na buforowanie embeddingów semantycznych.

*Źródło : [IBM Data & AI - watsonx.data Intelligence](https://medium.com/ibm-data-ai/ibm-watsonx-data-intelligence-metadata-enrichment-text-to-sql-bf03eef1451b)*

## 🗺️ Mapa Strategiczna Tygodnia (Wardley Map)

![Wardley Map - Przykład edukacyjny salonu herbacianego Simona Wardleya](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgdDK7_kvC0fkbYJNouIDIUHo0yfvBugq5bKMmUxavEs3YKYzMNHZok1ibhTtU4jGlaRGeElExA0dVfmajAKTQHNdZJFaQbzx3RgYnMX3z2I0q9KX5ITL5ViB6f6LoXYv2aCslodOxxKJXmZdq0EeL6TBFMWUO-frYqS-M3UDfMe5JgLiodljA1Rg/w400-h145/map04.png)

**Analiza strategiczna według metodologii Wardleya :**
Ta mapa ilustruje pionowy łańcuch wartości (od potrzeby użytkownika "picia herbaty" na górze, do komponentów infrastruktury na dole) oraz poziomą oś ewolucji (Geneza po lewej → Towar po prawej).

- **Łańcuch wartości** : Widać, jak potrzeba biznesowa rozkłada się na komponenty (woda, czajnik, filiżanka, herbata) aż do podstawowych usług (elektryczność, bieżąca woda).
- **Ewolucja** : Komponenty po lewej (Geneza/niestandardowe) to te, w których można się różnicować (np. niestandardowy czajnik do konkretnej herbaty), podczas gdy te po prawej (Commodity) muszą być standaryzowane (np. elektryczność, woda).
- **Zastosowanie bankowe** : W naszym SI wnioskowanie LLM szybko ewoluuje w kierunku commodity (modele open-source, ustandaryzowane API), podczas gdy warstwa semantyczna biznesowa (ontologie bankowe, reguły zgodności) pozostaje "na zamówienie" i stanowi naszą przewagę konkurencyjną. Wardley Maps pomagają nam decydować, gdzie inwestować (komponenty genesis/custom), a gdzie kupować (commodity cloud, usługi zarządzane takie jak ELB Envoy czy OpenSearch).

*Źródło : [Simon Wardley - A good enough map](https://blog.gardeviance.org/2024/02/a-good-enough-map.html)*

## 🚀 Projekty pilotażowe do uruchomienia w ciągu 3 miesięcy

### Projekt 1: Zabezpieczony Agent Deweloperski na Legacy Codebase (Brownfield)
- **Cel**: Zweryfikować, czy agent SWE (Claude Code/Codex) może refaktoryzować krytyczny moduł legacy (np. kalkulacja ryzyka kredytowego) bez pogorszenia jakości i bezpieczeństwa, przy wzmocnionym nadzorze ludzkim.
- **Skład zespołu**: 10 osób — 3 seniorów backend, 2 frontend developerów, 1 architekt SI, 1 RSSI, 1 PO biznesowy ds. ryzyka, 1 data engineer, 1 DevOps.
- **Czas trwania i kamienie milowe**:
  - **M1**: Wdrożenie zabezpieczonego harnessu agenta (anti-wzorce Anthropic), integracja RAG semantic code search na repozytorium, definicja guardrails (testy regresyjne, przegląd przez AI + człowieka).
  - **M2**: Pierwszy sprint refaktoryzacji na izolowanym module, pomiar "code health" (CodeScene) przed/po, dostosowanie promptów (CLAUDE.md).
  - **M3**: Rozszerzenie na drugi moduł, ocena wygenerowanego długu technicznego, raport zgodności (auditowalność kodu AI).
- **Kryteria sukcesu**: Redukcja czasu developmentu o 30% na module docelowym; wskaźnik revertów < 2%; wynik CodeScene utrzymany lub poprawiony; 100% PR przeglądanych przez człowieka + AI.
- **Ryzyka**: Agentic skill decay (utrata kompetencji deweloperów) → mitygacja poprzez systematyczne przeglądy i cotygodniowe retrospektywy; Wyciek wrażliwego kodu do modelu → mitygacja poprzez inferencję lokalną (Mellum2.1) lub środowisko suwerenne (Azure Foundry Local).

### Projekt 2: Semantic Code Search RAG na Majątku Aplikacyjnym
- **Cel**: Wdrożenie silnika wyszukiwania semantycznego (typu JetBrains Air Context) na naszym monolicie aplikacyjnym, aby przyspieszyć zrozumienie kodu legacy przez nowych deweloperów i agentów.
- **Skład zespołu**: 8 osób — 2 deweloperów backend, 1 data engineer (vector DB), 1 architekt, 1 PO, 2 deweloperów "ambasadorów" biznesowych, 1 ekspert bezpieczeństwa.
- **Czas trwania i kamienie milowe**:
  - **M1**: Indeksacja wektorowa (Merkle-tree Git-aware) domeny biznesowej (np. płatności), wdrożenie hooków prefetch.
  - **M2**: Integracja z IDE (VS Code/Cursor) z instrukcjami agenta (AGENTS.md), benchmarki offline (liczba tur, opóźnienie, koszt).
  - **M3**: Rozszerzenie na 3 kolejne domeny, pomiar zysku produktywności (czas wyszukiwania funkcji).
- **Kryteria sukcesu**: Redukcja czasu wyszukiwania informacji w kodzie o 40%; wskaźnik adopcji > 70% deweloperów w zakresie; 0 incydentów wycieku danych.
- **Ryzyka**: Halucynacje agenta dotyczące kodu → mitygacja poprzez systematyczną weryfikację źródeł (cytowania plików/linii); Koszt indeksacji → mitygacja poprzez indeksację przyrostową.

### Projekt 3: GraphRAG do Dochodzeń Zgodności AML
- **Cel**: Zweryfikować Agentic GraphRAG (Neo4j Hume lub Neptune) w celu przyspieszenia dochodzeń ws. oszustw/AML z odpowiedziami śledzonymi i możliwymi do obrony regulacyjnej.
- **Skład zespołu**: 10 osób — 2 data engineerów (graph DB), 2 analityków zgodności AML, 1 architekt danych, 1 RSSI ds. zgodności, 1 PO prawny, 2 deweloperów, 1 ekspert ds. oszustw.
- **Czas trwania i kamienie milowe**:
  - **M1**: Modelowanie grafu (encje, transakcje, relacje) na próbce zanonimizowanych danych, wdrożenie TBAC (tag-based access control).
  - **M2**: Wdrożenie agenta GraphRAG z "Bring Your Own Data" (szybka integracja CSV), testy śledzenia odpowiedzi (aż do źródła).
  - **M3**: Rzeczywisty przypadek dochodzenia (dane syntetyczne), pomiar czasu dochodzenia vs proces ręczny, walidacja prawna wyjaśnialności.
- **Kryteria sukcesu**: Redukcja czasu dochodzenia AML o 50%; 100% odpowiedzi śledzonych aż do danych źródłowych; zgodność zatwierdzona przez wewnętrzną zgodność (DORA, auditowalność).
- **Ryzyka**: Stronniczość w danych grafu → mitygacja poprzez regularny audyt algorytmów; Ekspozycja danych wrażliwych → mitygacja poprzez szyfrowanie w spoczynku i ścisły TBAC.

### Projekt 4: Hybrydowy FinOps Bare-Metal/Cloud dla Workloads AI
- **Cel**: Ocena modelu Railway (własne szafy + wynajęta chmura) dla naszych workloadów inferencji AI w celu optymalizacji kosztu na wygenerowany token.
- **Skład zespołu**: 8 osób — 2 architektów infrastruktury, 1 FinOps, 1 data scientist (ML), 1 RSSI, 1 kierownik zakupów IT, 2 DevOps, 1 PO platformy.
- **Czas trwania i kamienie milowe**:
  - **M1**: Audyt bieżących kosztów inferencji (chmura publiczna), kalkulacja TCO bare-metal vs chmura dla naszych modeli (GPU).
  - **M2**: Wdrożenie orkiestratora rozmieszczania workloadów (reguły decyzyjne koszt/opóźnienie), test na modelu niekrytycznym.
  - **M3**: Rozszerzenie na model krytyczny (asystent deweloperski), pomiar zrealizowanych oszczędności i opóźnienia.
- **Kryteria sukcesu**: Redukcja kosztu inferencji o 30-40% w testowanym zakresie; opóźnienie utrzymane < 200ms; dostępność > 99,9%.
- **Ryzyka**: Złożoność operacyjna hybrydy → mitygacja poprzez automatyzację orkiestracji; Ryzyko niedostatecznego wykorzystania bare-metal → mitygacja poprzez przewidywalne workloady (batch) na bare-metal, burst w chmurze.

## 🏢 Rzeczywiste projekty wdrożone na dużą skalę

### Railway: Chmura bare-metal na skalę z 48 osobami
- **Kategoria**: Racjonalizacja i uproszczenie systemu informatycznego
- **Kontekst i początkowa blokada**: Dostarczenie wydajnej i ekonomicznej platformy PaaS dla 5 milionów użytkowników bez wykładniczych kosztów czystej chmury publicznej.
- **Architektura i wdrożenie**: Infrastruktura hybrydowa (własne szafy bare-metal uzupełnione o wynajmowaną pojemność chmurową), niestandardowy orchestrator decydujący o rozmieszczeniu obciążeń w zależności od kosztów i opóźnień. Zespół lean liczący 48 pracowników.
- **Wymierne efekty i rezultaty**: Koszt infrastruktury podzielony przez kilka czynników w porównaniu z czystą chmurą; zdolność obsługi 5 mln użytkowników przy ograniczonym zespole; dowód, że bare-metal pozostaje adekwatny dla przewidywalnych obciążeń.
- **Publiczne źródło**: [The Pragmatic Engineer - Building a bare-metal cloud provider with 48 people](https://newsletter.pragmaticengineer.com/p/building-a-bare-metal-cloud-provider)

### Netflix: Ujednolicona platforma inferencji na poziomie 1 mln RPS
- **Kategoria**: Skalowalna architektura i inżynieria oprogramowania
- **Kontekst i początkowa blokada**: Przejście od wykonywania osadzonego w JVM do zewnętrznej usługi inferencji obsługującej klasyczne ML, deep learning i LLM na bardzo dużą skalę.
- **Architektura i wdrożenie**: Triton Inference Server + Open Inference Protocol, rozłączona architektura out-of-process, kompletny workflow (zbieranie kontekstu, kodowanie cech, inferencja, post-processing). ~1 milion zapytań na sekundę, setki typów modeli.
- **Wymierne efekty i rezultaty**: Zoptymalizowana latencja dla czasu rzeczywistego (ranking treści, wykrywanie oszustw); liniowa skalowalność; zarządzanie wersjonowanymi modelami (pojedynczy artefakt).
- **Publiczne źródło**: [Netflix Tech Blog - Inference in Netflix's Model Serving](https://netflixtechblog.com/inference-in-netflixs-model-serving-from-classical-ml-to-llms-28ba6b9b08f1)

### Neo4j GraphAware Hume 3.3: Agentic GraphRAG dla zgodności finansowej
- **Kategoria**: Data & Agentic AI
- **Kontekst i początkowa blokada**: Umożliwienie analitykom AML/oszustw odpytywania danych nieustrukturyzowanych i złożonych grafów z odpowiedziami identyfikowalnymi i możliwymi do obrony przed regulatorami.
- **Architektura i wdrożenie**: Maestro Deep Read (Agentic GraphRAG), funkcja „Bring Your Own Data" (wizualna, bezkodowa integracja CSV), 13 wzorców architektonicznych dla workflow dochodzeniowych. Rozwiązanie GraphAware Financial Crime Intelligence wdrożone produkcyjnie.
- **Wymierne efekty i rezultaty**: Przyspieszenie dochodzeń finansowych; odpowiedzi w 100% identyfikowalne aż do źródła (wyjaśnialność wymagana przez regulatorów); demokratyzacja analizy danych (analitycy autonomiczni bez czekania na inżynierów danych).
- **Publiczne źródło**: [Neo4j Developer Blog - GraphAware Hume 3.3](https://neo4j.com/blog/news/graphaware-hume-3-3/)

### Anthropic: Przegląd kodu wspierany przez AI na dużą skalę (PR-y podwajające się co 45 dni)
- **Kategoria**: Agent deweloperski i deweloper wspomagany
- **Kontekst i początkowa blokada**: Utrzymanie jakości i bezpieczeństwa kodu przy wolumenie Pull Requestów podwajającym się co 45 dni dzięki Claude Code, przy rygorystycznych wymaganiach zgodności.
- **Architektura i wdrożenie**: Inteligentna automatyzacja triażu zmian wymagających przeglądu przez człowieka, agenci SWE do generowania kodu, systematyczny human-in-the-loop. Wdrożenie na skalę przedsiębiorstwa (tysiące deweloperów).
- **Wymierne efekty i rezultaty**: Redukcja revertów o dwie trzecie (-66%); siedmiokrotne zwiększenie liczby dostarczanych zmian; utrzymanie jakości mimo eksplozji wolumenu kodu generowanego przez AI.
- **Publiczne źródło**: [Claude Developer Blog - Our PRs doubled every 45 days](https://claude.dev/blog/our-prs-doubled-every-45-days/)

### Bajaj General Insurance: Obserwowalność poniżej sekundy na 15 TB logów
- **Kategoria**: AI i biznes bankowy (ubezpieczenia/finanse) - Obserwowalność
- **Kontekst i początkowa blokada**: Latencja 40–60 sekund przy wyszukiwaniu logów w samodzielnie zarządzanym PostgreSQL/Redis, SPOF w niestandardowym API korelacji, wysokie MTTR podczas incydentów.
- **Architektura i wdrożenie**: Migracja do Amazon OpenSearch Service z architekturą wielowarstwową (hot/warm/cold), automatyczny tiered storage, ECS dla mikroserwisów. 15 TB danych, latencja < 1 sekundy.
- **Wymierne efekty i rezultaty**: Drastyczna redukcja MTTR; optymalizacja kosztów dzięki tieringowi; eliminacja SPOF; poprawa wykrywania anomalii w czasie rzeczywistym (oszustwa, incydenty).
- **Publiczne źródło**: [AWS Architecture Blog - Bajaj General Insurance OpenSearch](https://aws.amazon.com/blogs/architecture/how-bajaj-general-insurance-achieved-sub-second-log-search-with-amazon-opensearch-service/)

---

**💬 Pytanie otwierające dyskusję:** W miarę jak autonomiczni agenci (SWE agents) zaczynają produkować więcej kodu niż ludzie w niektórych zespołach, jak ustrukturyzować w BNP Paribas zarządzanie (governance), aby zagwarantować, że prędkość nie odbywa się kosztem długu technicznego i bezpieczeństwa — oraz jaką rolę odgrywa architekt przedsiębiorstwa w tym nowym równaniu „człowiek–maszyna"?
