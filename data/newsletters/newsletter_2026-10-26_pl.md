# 🚀 Industrializacja Agentic AI i Uproszczenie Systemu Bankowego

Tegodniowy przegląd technologiczny potwierdza kluczową zmianę: przechodzimy od eksperymentów z „chatbotami” do inżynierii „agentowej”. Dla dużych grup bankowych oznacza to, że naszym priorytetem nie jest już jedynie generowanie kodu lub treści, ale zabezpieczenie wykonania, kontrola zużycia tokenów (FinOps IA) oraz integracja tych agentów z solidną architekturą danych. Oto najważniejsze wnioski, które pomogą ukierunkować naszą strategię.

## 1. 🔄 Racjonalizacja i Uproszczenie Systemu Informatycznego

Lekcja Netfliksa i Cloudflare jest jasna: dług techniczny nie jest już opcją. Artykuł *[The Orchestrator's Tax](https://martinfowler.com/articles/orchestrator-tax.html)* Martina Fowlera przypomina, że wartość tkwi w delegowaniu zadań do podagentów, aby chronić okno kontekstu. Z kolei Netflix pokazuje za pomocą swoich [optymalizacji pamięci (100 TB zaoszczędzonych)](https://blog.cloudflare.com/cache-transcoding/), że wydajność algorytmiczna i przejście na język Rust są natychmiastowymi dźwigniami FinOps.

- **Wyzwanie dla nas**: Nie starajmy się robić wszystkiego za pomocą monolitycznych LLM. Zastosujmy zasadę Paracelsusa („to dawka czyni truciznę”): każde zadanie powinno używać najbardziej oszczędnego i deterministycznego komponentu (zob. *[Sensible Default](https://martinfowler.com/bliki/SensibleDefault.html)*).

## 2. 🏗️ Skalowalna Architektura i Inżynieria Oprogramowania

Integracja AI w cyklu życia oprogramowania (SDLC) zmienia nasze metody. Architektura „AI Gateway” staje się centralnym punktem naszej governancji. Pozwala scentralizować zabezpieczenia (Guardrails), tożsamość agentów oraz semantyczną audytowalność, jak opisano w artykule o [Evolutionary Architecture](https://www.infoq.com/articles/evolutionary-architecture-pattern/).

## 3. 🧠 Dane i Agentic AI

Przejście na systemy multi-agentowe (A2A) wymaga opanowania „LLM-as-a-Judge”. Netflix, dzięki swojemu cyklowi życia dla [ewaluatorów AI](https://netflixtechblog.medium.com/the-lifecycle-of-llm-as-a-judge-building-aligning-and-monitoring-at-scale-c95bd8283508), wytycza drogę: nigdy nie wprowadzaj AI do produkcji bez walidacji ludzkiej (HITL) osadzonej w ciągłym potoku monitoringu.

## 4. 💻 Agent Deweloperski i Rozszerzony Deweloper

Narzędzia do rozszerzonej inżynierii oprogramowania stają się standardem. [SDK GitHub Copilot dla Javy](https://github.blog/engineering/using-the-github-copilot-sdk-for-java/) oraz wykorzystanie serwerów MCP ([Model Context Protocol](https://refactoring.fm/p/how-to-design-a-good-mcp-server)) umożliwiają bezpieczne i standaryzowane udostępnianie naszych wewnętrznych zdolności agentom.

## 5. 🏦 AI i Procesy Bankowe

W ściśle regulowanym środowisku automatyzacja kluczowych procesów biznesowych (KYC, identyfikacja rzeczywistych beneficjentów, analiza kredytowa) wymaga ścisłej governancji. Wykorzystanie grafów wiedzy do wykrywania UBO oraz wdrożenie rygorystycznych potoków ewaluacyjnych są konieczne przed wprowadzeniem do produkcji.

## 📊 Infografika Techniczna Tygodnia

![Analiza ważności modeli za pomocą testów deterministycznych na platformie Google Cloud Platform](https://cdn-images-1.medium.com/max/1024/1*IdnKHO6yHV-y0VRXNn88YQ.png)
*(Źródło: [Google Cloud Community & Architecture](https://medium.com/google-cloud/a-new-model-is-not-an-upgrade-until-your-evals-say-so-3bdd72d1d97e?source=rss----e52cf94d98af---4))*

**Analiza:** Ta tabela pokazuje, dlaczego w środowisku bankowym ślepe zaufanie do nowego modelu jest niebezpieczne. Przed „naprawą” strukturalną (weryfikacja schematów Pydantic) modele zawodziły w 100% złożonych zadań.
**Wniosek:** W przypadku naszych projektów AI na GCP/Vertex AI sukces nie zależy od rozmiaru modelu, ale od **rygorystycznego ramowego systemu ewaluacji**. Obserwowalność nie powinna ograniczać się do monitoringu sieci, ale musi obejmować testy semantyczne. Jeśli schemat wyjściowy nie jest gwarantowany, system nie jest gotowy do produkcji.

## 🗺️ Strategiczna Mapa Wardleya Tygodnia

![Wardley Map - Wizualizacja łańcucha wartości i ewolucji komponentów](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgdDK7_kvC0fkbYJNouIDIUHo0yfvBugq5bKMmUxavEs3YKYzMNHZok1ibhTtU4jGlaRGeElExA0dVfmajAKTQHNdZJFaQbzx3RgYnMX3z2I0q9KX5ITL5ViB6f6LoXYv2aCslodOxxKJXmZdq0EeL6TBFMWUO-frYqS-M3UDfMe5JgLiodljA1Rg/w400-h145/map04.png)
*(Źródło: [Simon Wardley - Gardeviance](https://blog.gardeviance.org/2024/02/a-good-enough-map.html))*

**Analiza strategiczna:** Ta mapa ilustruje konieczną ewolucję komponentów.
- **Ruch:** Zdolności rozumowania AI szybko przesuwają się z fazy „Genesis” (własnościowe) do „Produktu” (zarządzane API AWS/GCP).
- **Szanse:** Automatyzując inferencję za pomocą gateway’ów, ustandaryzowujemy tę warstwę, aby skupić się na „Wartości dla Użytkownika” (u góry łańcucha). Inercja organizacyjna polega na utrzymywaniu systemów monolitycznych, podczas gdy wartość przesuwa się w kierunku bardziej zwinnych autonomicznych agentów.

## 🏢 Rzeczywiste Projekty Skalowane

- **Netflix:** Wdrożenie pełnego cyklu życia dla „LLM-as-a-Judge” z alignementem i monitorowaniem na dużą skalę, pokazujące znaczenie HITL w produkcji.
- **Cloudflare:** Ogromna optymalizacja pamięci (100 TB zaoszczędzone) dzięki przejściu na Rust i wydajności algorytmicznej, ilustrująca natychmiastowe korzyści FinOps z racjonalizacji technicznej.

## 🚀 Projekty Pilotażowe do Uruchomienia w Ciagu 3 Miesięcy

### Projekt 1: Obserwowalność „GenAI-first”
- **Cel:** Wdrożenie narzędzia do śledzenia tokenów i kosztów (typu IBM Instana lub wrapper OpenTelemetry) w istniejącej aplikacji LLM.
- **Zakres zespołu:** Zespół FinOps + Zespół DevOps + 1 zespół aplikacyjny (pilotażowy).
- **Czas i Kamienie Milowe:** M1 (Instrumentacja) / M2 (Benchmarking kosztów) / M3 (Optymalizacja).
- **Kryteria sukcesu:** 100% widoczność zużycia tokenów i identyfikacja 20% potencjalnych oszczędności.
- **Ryzyka:** Opór przed zmianami w zespołach, złożoność integracji z istniejącymi narzędziami.

### Projekt 2: Grupowy AI Gateway
- **Cel:** Scentralizowanie dostępu do LLM za pomocą platformy typu GCP Vertex AI z zintegrowanymi Guardrails.
- **Zakres zespołu:** Architektura przedsiębiorstwa + Bezpieczeństwo + Zespoły projektowe AI.
- **Czas i Kamienie Milowe:** M1 (Audyt obecnych dostępów) / M2 (Migracja endpointów) / M3 (Raportowanie finansowe).
- **Kryteria sukcesu:** 100% wywołań LLM przechodzących przez gateway z pełną audytowalnością.
- **Ryzyka:** Dodatkowe opóźnienia, zależność od pojedynczego dostawcy chmury.

### Projekt 3: Human-in-the-Loop dla Kodu
- **Cel:** Automatyzacja przeglądu kodu przez agenta AI z rygorystycznym workflow walidacji ludzkiej dla krytycznych branchy.
- **Zakres zespołu:** Zespoły developerskie (3 zespoły pilotażowe) + RSSI.
- **Czas i Kamienie Milowe:** M1 (Wybór modelu) / M2 (Konfiguracja reguł) / M3 (Test na 3 zespołach).
- **Kryteria sukcesu:** Redukcja czasu przeglądu kodu o 30% przy utrzymaniu równoważnego wskaźnika wykrywania podatności.
- **Ryzyka:** Fałszywe zaufanie do sugestii AI, omijanie procesu HITL.

### Projekt 4: Graf Wiedzy dla KYC
- **Cel:** Wykorzystanie grafu wiedzy (Amazon Neptune/Neo4j) do wykrywania UBO (Beneficjentów Rzeczywistych) w dokumentach KYC.
- **Zakres zespołu:** Zespół Compliance + Inżynierowie Danych + Zespół LLM.
- **Czas i Kamienie Milowe:** M1 (Modelowanie ontologii) / M2 (POC ekstrakcji LLM) / M3 (Walidacja compliance).
- **Kryteria sukcesu:** Wykrycie 95% UBO przy wskaźniku fałszywych pozytywów poniżej 5%.
- **Ryzyka:** Jakość danych źródłowych, złożoność regulacyjna walidacji.

---
**💬 Pytanie do dyskusji:** Jeśli jutro wasi agenci AI staną się autonomiczni w celu zatwierdzania linii kredytowej, jaki jest *jedyny* kryterium niepodlegający negocjacji, które narzucilibyście w swoim pipeline’ie oceny?
