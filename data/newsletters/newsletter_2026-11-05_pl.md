# 🚀 Veille Technologique #124: Era Architektury Agentowej i Inżynierii Wzmocnionej

Tegodniowy przegląd technologiczny potwierdza istotną zmianę w naszych praktykach: przechodzimy od eksperymentów opartej na czacie do **przemysłowej inżynierii agentowej**. Główne zagadnienia to nie tylko generowanie kodu, ale także zarządzanie (governance), koszt jednostkowy (FinOps) oraz kontrola łańcuchów zależności w złożonych systemach.

## 1. 🔄 Racjonalizacja i Uproszczenie Systemu Informacyjnego

Główna lekcja płynąca z doświadczeń Netflix i Cloudflare jest jasna: wydajność jest funkcją prostoty. Cloudflare zaoszczędził 100 To pamięci RAM dzięki optymalizacji algorytmicznej (spójne hashowanie w Rust), natomiast Netflix ponownie ocenia swoje systemy autoskalowania Flink, aby standaryzować się na otwartym oprogramowaniu społecznościowym. Dla dużych grup bankowych podkreśla to znaczenie unikania proliferacji własnych komponentów ("build vs adopt") i skupienia się na solidnych, standaryzowanych fundamentach.

- [Optymalizacja pamięci w Cloudflare](https://blog.cloudflare.com/saving-100-tb-of-ram-with-math/)
- [Autoskalowanie Apache Flink w Netflix](https://netflixtechblog.com/a-tale-of-two-flink-autoscalers-e9f6a1b1492b)

## 2. 🏗️ Architektura Ewolucyjna i Inżynieria Oprogramowania

Pojawienie się **AI Gateways** i **Model Context Protocol (MCP)** to kluczowy temat dla naszej architektury. Te wzorce pozwalają odseparować modele AI od naszych aplikacji, oferując jednolity punkt kontroli do audytu, zgodności i bezpieczeństwa. Przejście na architektury *stateless* dla protokołu MCP to kluczowa okazja dla naszych wdrożeń serverless (AWS Lambda, Bedrock), umożliwiająca skalowalność horyzontalną bez zarządzania złożonymi sesjami.

- [AI Gateway i Architektura Ewolucyjna](https://www.infoq.com/articles/evolutionary-architecture-pattern/)
- [MCP i Architektura Stateless](https://aws.amazon.com/blogs/architecture/mcp-went-stateless-is-your-aws-mcp-server-deployment-well-architected/)

## 3. 🧠 Dane i Agentic AI

Dane pozostają paliwem, ale ich struktura jest teraz dyktowana przez potrzeby agentów. Doświadczenia z **GraphRAG** (połączenie baz danych opartych na grafach, takich jak Amazon Neptune, z LLM) pokazują drastyczną redukcję (do 90%) nakładu pracy na modelowanie biznesowe. Kotwicząc LLM w rygorystycznych ontologiach, eliminujemy ryzyko halucynacji i gwarantujemy zgodność regulacyjną niezbędną w procesach KYC/AML.

- [Bank MUFG: 90% zysków w modelowaniu](https://aws.amazon.com/blogs/database/how-mufg-bank-aims-to-cut-flowchart-work-by-up-to-90-with-ontology-grounded-ai-on-amazon-neptune-and-amazon-bedrock/)
- [Pobieranie kontekstowe i GraphRAG](https://neo4j.com/blog/agentic-ai/contextual-retrieval/)

## 4. 💻 Agent Deweloperski i Deweloper Wzmocniony

Wchodzimy w erę **wzmocnionej inżynierii oprogramowania**. Agenci nie są już tylko narzędziami wspomagającymi wprowadzanie danych, ale orchestratorami (np. Claude Code, Qodo).

- **Paradoks produktywności**: Narzędzia takie jak GitHub Copilot (poprzez jego SDK dla Javy) lub Cursor zmieniają naturę pracy. Wąskie gardło przesunęło się z kodowania na przegląd kodu.
- **Zarządzanie i Bezpieczeństwo**: Automatyzacja przeglądów i testów przez agentów (np. Google Mantis) staje się obecnie koniecznością. Musimy jednak zachować czujność wobec *Skill Decay* (zanik umiejętności technicznych): człowiek musi pozostać „pilotem”, który weryfikuje strukturę architektoniczną.
- **Infrastruktura**: GitHub i Anthropic redefiniują kontrolę wersji, aby wspierać agentów, którzy „kodują ciągłe” bez blokowania repozytoriów.

- [GitHub Copilot SDK dla Javy](https://github.blog/engineering/using-the-github-copilot-sdk-for-java/)
- [Zarządzanie agentami deweloperskimi z JetBrains](https://blog.jetbrains.com/ai/2026/11/livestream-scaling-agentic-development-with-air-governance/)

## 5. 🏦 AI & Bankowość

W regulowanym sektorze takim jak bankowość, wdrażanie agentycznej AI niesie ze sobą specyficzne wyzwania związane z zgodnością i zarządzaniem. Przykład MUFG Bank pokazuje, jak zakotwiczenie LLM w rygorystycznych ontologiach pozwala zagwarantować niezbędną zgodność regulacyjną w procesach KYC/AML, jednocześnie drastycznie redukując nakłady na modelowanie biznesowe. Dla dużych grup bankowych podkreśla to znaczenie unikania proliferacji własnościowych komponentów i skupienia się na solidnych, standaryzowanych fundamentach.

## 📊 Infografika Techniczna Tygodnia

![Analiza walidacji modeli AI za pomocą testów deterministycznych (Google Cloud/Vertex AI)](https://cdn-images-1.medium.com/max/1024/1*L-sfIHDoKW1COd8Dyq7Pkg.png)

*Źródło: [Google Cloud Community - A New Model Is Not an Upgrade Until Your Evals Say So](https://medium.com/google-cloud/a-new-model-is-not-an-upgrade-until-your-evals-say-so-3bdd72d1d97e)*

**Analiza**: Schemat ten ilustruje kluczowe znaczenie testów deterministycznych (opartych na schematach Pydantic i testach zgodności) podczas integracji nowych LLM. Przed poprawką schematu stopień dopasowania do oczekiwań biznesowych był niski. Po niej wydajność gwałtownie wzrosła.
**Wniosek operacyjny**: Nigdy nie wdrażaj agenta do produkcji bez zestawu testów strukturalnych (canary, kontrola schematu). W banku agent, który „halucynuje” format pliku transakcyjnego, stanowi krytyczne ryzyko.

## 🗺️ Strategiczna Mapa Wardleya Tygodnia

![Wardley Map - Ewolucja Stacku Aplikacyjnego i Serverless](https://cdn-images-1.medium.com/max/1024/1*-oZD4wPJkqOPQbuLPSCF0Q.jpeg)

*Źródło: [Simon Wardley — On playing chess (Wardley Maps Publication)](https://medium.com/wardleymaps/on-playing-chess-2634b825dbac)*

**Analiza**: Mapa ta uwypukla odwrócenie grawitacji inżynierii oprogramowania: poprzez przesunięcie obliczeń i runtime’ów w kierunku dóbr publicznych (*Commodity/Utility* za sprawą Serverless i platform zarządzanych), infrastruktura całkowicie znika z perspektywy deweloperów. Czas tradycyjnie tracony na *Yak Shaving* (konfiguracja serwerów, łatanie systemów operacyjnych, planowanie pojemności) ustępuje miejsca bezpośredniej logice biznesowej.
**Ruch strategiczny**: Z pojawieniem się deweloperskich agentów, sama produkcja kodu zaczyna przesuwać się w kierunku towaru przemysłowego. Dodana wartość inżyniera nie polega już na pisaniu linii kodu, lecz przesuwa się na szczyt łańcucha wartości: orkiestracja przepływów agentów, kontekstowe bezpieczeństwo i globalna odporność systemu informatycznego.

## 🚀 Projekty Pilotażowe do Uruchomienia w Ciagu 3 Miesięcy

### Projekt 1: Pilot Agent Deweloperski (Zarządzany)
- **Cel**: Zweryfikować użycie agentycznego IDE (np. Cursor/Continue) w repozytorium Legacy z Air Governance w celu monitorowania kosztów.
- **Zakres zespołu**: 1 zespół (10 osób).
- **Czas i Kamienie milowe**: M1 (Instalacja/Polityki), M2 (Proste zadania konserwacyjne), M3 (Pomiar wydajności).
- **Kryteria sukcesu**: Redukcja czasu debugowania o 20%, przestrzeganie budżetu tokenów.
- **Ryzyka**: Utrata umiejętności, niekontrolowany wzrost kosztów tokenów.

### Projekt 2: Pilot GraphRAG dla Zgodności
- **Cel**: Zautomatyzować ekstrakcję UBO (*Ultimate Beneficial Owner*) z dokumentów KYC za pomocą Amazon Neptune.
- **Zakres zespołu**: Inżynier Danych, Data Scientist, Ekspert ds. Zgodności.
- **Czas i Kamienie milowe**: 3 miesiące (projekt ontologii, integracja Neptune, testy zgodności).
- **Kryteria sukcesu**: Dokładność > 95% w porównaniu z analizą manualną.
- **Ryzyka**: Jakość danych źródłowych, zgodność z RGPD.

### Projekt 3: Pilot AI Gateway
- **Cel**: Scentralizować wszystkie wywołania LLM poprzez Gateway w celu monitorowania kosztów i treści.
- **Zakres zespołu**: Architekt, Ops.
- **Czas i Kamienie milowe**: M1 (Wybór rozwiązania), M2 (Wdrożenie), M3 (Integracja aplikacji).
- **Kryteria sukcesu**: 100% widoczność zapytań, kontrolowany koszt/token.
- **Ryzyka**: Dodatkowe opóźnienia, zależność od dostawcy gateway.

## 🏢 Rzeczywiste projekty skalowane

1. **MUFG Bank (Racjonalizacja)**:
   - **Projekt**: Ontology-grounded AI do standaryzacji globalnych przepływów operacyjnych (Amazon Neptune/Bedrock).
   - **Rezultat**: Redukcja czasu dokumentowania procedur o 90% (z 11 dni do 1 dnia). [Źródło: AWS Database Blog](https://aws.amazon.com/blogs/database/how-mufg-bank-aims-to-cut-flowchart-work-by-up-to-90-with-ontology-grounded-ai-on-amazon-neptune-and-amazon-bedrock/)

2. **Netflix (Architektura skalowalna)**:
   - **Projekt**: Stratum Resource Tuner (Automated Right-Sizing).
   - **Rezultat**: Automatyczna optymalizacja zasobów kontenerowych, drastycznie obniżająca koszty uruchomienia. [Źródło: Netflix Tech Blog](https://netflixtechblog.medium.com/netflix-stratum-media-processing-automated-container-right-sizing-ddf9aa68a801)

3. **Capital One (Dane & Agentic AI)**:
   - **Projekt**: Wdrożenie systemów agentowych do wiarygodnego rozumowania kodu.
   - **Rezultat**: Industrializacja bezpieczeństwa w cyklu życia oprogramowania za pomocą narzędzi takich jak FinRT. [Źródło: Capital One Tech](https://medium.com/capital-one-tech/advancing-safe-agentic-ai-asks-symposium-highlights-bbba40b19784)

4. **Dynata (Rozwój wspomagany AI)**:
   - **Projekt**: Metodologia AI-DLC połączona z Kiro IDE.
   - **Rezultat**: Dostarczanie złożonych funkcjonalności w 1 sprincie zamiast 4, dzięki ścisłej integracji dokumentacji (Jira/Confluence) i kodu. [Źródło: AWS Architecture Blog](https://aws.amazon.com/blogs/architecture/how-dynata-scaled-ai-across-the-development-lifecycle-with-ai-dlc-and-kiro-ide/)

---
**💬 Pytanie do dyskusji:** Czy jesteśmy gotowi zaakceptować, że nasza przyszła wartość dodana nie będzie tkwiła w pisaniu kodu, lecz w zdolności do orchestracji agentów, które go piszą i weryfikują?
