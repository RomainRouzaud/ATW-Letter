# 🚀 **Tech Watch S50: Autonome Agenten, souveräne Cloud und technische Schulden im Rampenlicht**

Diese Woche markiert einen Wendepunkt: Agentische KI unterstützt Entwickler nicht mehr nur, sondern transformiert grundlegend unsere CI/CD-Pipelines, Infrastrukturstrategien (vom Bare-Metal bis zur souveränen Cloud) und Governance-Verpflichtungen. Angesichts der Ankündigung von Modellen, die 24 Stunden am Stück schlussfolgern können, von Supply-Chain-Vorfällen gegen KI-Coding-Tools und des regulatorischen Drucks (DORA, EU AI Act, MiCA) steht die Bank-IT vor einer beispiellosen Beschleunigung. Hier unsere strategische Einordnung.

## 1. 🔄 Rationalisierung & Vereinfachung des IS

Die Rationalisierung ist längst keine Option mehr – sie wird zur wirtschaftlichen Überlebensbedingung. **Railway** beweist, dass mit nur 48 Mitarbeitern 5 Millionen Nutzer bedient werden können, indem eigene Bare-Metal-Racks mit gemieteter Cloud-Kapazität kombiniert werden – gesteuert durch einen intelligenten Orchestrator, der die Workload-Platzierung kostenbasiert entscheidet ([Artikel lesen](https://newsletter.pragmaticengineer.com/p/building-a-bare-metal-cloud-provider)). Dieser hybride „FinOps-native“-Ansatz stellt unsere eigenen Hosting-Strategien direkt infrage.

Im Bereich Observability senkte **Bajaj General Insurance** die Log-Suchlatenz von 40–60 Sekunden auf unter eine Sekunde bei 15 TB Daten durch Migration zu Amazon OpenSearch Service mit Tiered Storage – und eliminierte damit einen kritischen SPOF ([AWS Architecture Blog](https://aws.amazon.com/blogs/architecture/how-bajaj-general-insurance-achieved-sub-second-log-search-with-amazon-opensearch-service/)). **Capital One** treibt die Standardisierung mit OpenTelemetry voran, um Telemetrie-Erfassung und -Visualisierung zu entkoppeln und Vendor Lock-in im gesamten verteilten IS zu vermeiden ([Capital One Tech](https://medium.com/capital-one-tech/centralized-observability-with-opentelemetry-e2ac6ad5a998)).

AWS erleichtert die Rationalisierung von Service-Mesh-Architekturen mit **ELB for Envoy** in GA: gemanagtes Patching, Nitro-Isolation im Kunden-VPC – bei voller Beibehaltung der xDS-Konfiguration ([InfoQ](https://www.infoq.com/news/2026/12/elb-envoy-generally-available/)). Schließlich beschreibt **GitHub** seine Migration zu Azure Multi-Region (46 primäre MySQL-Datenbanken migriert, Kubernetes-Cluster mit >1000 Knoten) inklusive prioritätsbasiertem Load Shedding und DR-Übungen in 4 Minuten 40 ([GitHub Engineering](https://blog.github.com/news-insights/company-news/github-availability-report-november-2026/)).

## 2. 🏗️ Evolutionäre Architektur & Software-Engineering

**Simon Wardley** erinnert uns über seine Wardley Maps daran, dass die Architekturstrategie auf der Kartierung der Komponentenentwicklung (Genesis → Commodity) basieren muss, um zu entscheiden, wo investiert und wo kommodifiziert werden soll ([Better for Less](https://medium.com/wardleymaps/better-for-less-58fe8c0a3aaa), [A good enough map](https://blog.gardeviance.org/2024/02/a-good-enough-map.html)). Dieser Ansatz prangert die Anti-Patterns des massiven Outsourcings durch LOTs und des kostspieligen Change Controls an.

Für die Geschäftsmodellierung bleibt **Domain-Driven Design** (Bounded Contexts, Ubiquitous Language) essenziell, um den Code an komplexen Bankgeschäftsregeln auszurichten, unabhängig von monolithischer oder Microservices-Architektur ([ByteByteGo](https://blog.bytebytego.com/p/domain-driven-design-ddd-demystified-182)). Zur Konsistenz verteilter Daten bietet **ByteByteGo** eine vollständige Kartierung der Modelle (eventual, causal, linearizability) an, um zwischen starker Konsistenz (Kontostände) und relaxierter Konsistenz (Analytics) abzuwägen ([The Full Spectrum Of Data Consistency Models](https://blog.bytebytego.com/p/the-full-spectrum-of-data-consistency)).

**Capital One** beschreibt seine zellbasierte Architektur (cell-based) für langlaufende verteilte Compute-Workloads (Ray, Spark) mit Drainage-Management und Multi-AZ-Checkpointing ([Capital One Tech](https://medium.com/capital-one-tech/cell-architecture-for-distributed-compute-79ef14a94a33)). **Netflix** externalisiert seine Inferenz über Triton Inference Server und das Open Inference Protocol und verarbeitet 1 Million Anfragen/Sekunde über Hunderte von Modelltypen (klassisches ML bis LLM) in einer von der JVM entkoppelten Architektur ([Netflix Tech Blog](https://netflixtechblog.com/inference-in-netflixs-model-serving-from-classical-ml-to-llms-28ba6b9b08f1)). Schließlich antizipiert **Cloudflare** die dringende Migration zur Post-Quanten-Kryptographie (PQC) bis Januar 2027 für TLS-Zertifikate, nach den durch KI entdeckten mathematischen Schwachstellen in P-256 ([Cloudflare Blog](https://blog.cloudflare.com/pq-your-domain/)).

## 3. 🧠 Data & Agentic AI

Die Daten-Governance trifft auf generative KI mit **IBM watsonx.data Intelligence**: semantische Anreicherung von DB2-Metadaten und Text-to-SQL, die die Abfrage sensibler Bankdaten (Risikoexposures, Transaktionen) in natürlicher Sprache auf nachvollziehbare und konforme Weise ermöglichen ([IBM Data & AI](https://medium.com/ibm-data-ai/ibm-watsonx-data-intelligence-metadata-enrichment-text-to-sql-bf03eef1451b)).

Für Betrugserkennung und AML führt **Neo4j GraphAware Hume 3.3** Agentic GraphRAG mit bis zur Quelle nachvollziehbaren Antworten (Maestro Deep Read) und "Bring Your Own Data" ein, um CSVs ohne Codierung in den Untersuchungsgraphen zu integrieren ([Neo4j Blog](https://neo4j.com/blog/news/graphaware-hume-3-3/)). **AWS Neptune** sichert Multi-Team-Graphen über Tag-Based Access Control (TBAC) für die Trennung AML vs. KYC ([AWS Neptune Blog](https://aws.amazon.com/blogs/database/securing-multi-team-amazon-neptune-with-tag-based-access-control/)).

Im Hinblick auf Souveränität kündigt **Microsoft Ignite 2026** Azure Foundry Local auf Azure Local mit Confidential Computing (AMD SEV-SNP, Intel TDX, vertrauliche GPUs in Kürze) an, um KI-Agenten (Betrug, KYC, Scoring) lokal auszuführen und Datenresidenz sowie DORA-Konformität zu gewährleisten ([Azure Blog](https://azure.microsoft.com/en-us/blog/from-sovereign-datacenters-to-the-factory-floor-azure-on-your-terms-at-microsoft-ignite-2026/)). **Meltwater** veranschaulicht die mehrstufige Elasticsearch-Architektur (hot/warm/cold/vector) auf Graviton4 für Milliarden von Dokumenten mit Sub-Sekunden-Latenz ([AWS Architecture Blog](https://aws.amazon.com/blogs/architecture/how-meltwater-boosted-elasticsearch-performance-with-aws-graviton4/)). **IBM Instana** bietet Observability für KI-Agenten über Task Hierarchy und Trajectory (ReAct: Thought/Action/Observation), um das Reasoning nachzuverfolgen und Anomalien zu erkennen ([IBM Cloud](https://medium.com/ibm-cloud/a-walkthrough-of-task-hierarchy-and-trajectory-in-instana-6d5ef8f92dd6)). Schließlich fügt **AWS AgentCore Memory** Attribut-Filterung für Agenten im großen Maßstab hinzu (200 Interaktionen, 5000 gleichzeitige Sessions) ([Off-by-none](https://offbynone.io/issues/371/)).

## 4. 💻 Entwickler-Agent & Augmentierter Entwickler

Diese Woche bestätigt die Skalierung autonomer Software-Agenten (SWE agents). **OpenAI GPT-6.3 Astra** glänzt bei Terminal-Bench 4.1 mit um den Faktor 10 reduzierten Kosten pro Aufgabe und einem „persistent reasoning“-Modus, der 24 Stunden autonome Arbeit an komplexen Refaktorisierungen ermöglicht ([Simon Willison](https://simonwillison.net/2026/Dec/11/gpt-63-astra/)). **JetBrains** beschreibt die Integration einer RAG-Pipeline für die semantische Codesuche in Claude Code/Codex, mit Anweisungsdateien (CLAUDE.md), Prefetch-Hooks und Offline-Benchmarks zur Messung der tatsächlichen Gewinne ([JetBrains AI](https://blog.jetbrains.com/ai/2026/12/building-a-rag-pipeline-for-semantic-code-search-a-developer-diary-and-field-notes-2/)). Ihr Modell **Mellum2.1 Instruct** (MoE 12B/2.5B) liefert 1,8x schnellere Antworten für einfache Agenten-Aufgaben, ideal für lokales Inference ([JetBrains AI](https://blog.jetbrains.com/ai/2026/11/mellum2-1-instruct-is-out-bringing-faster-answers-for-coding-agents/)).

CI/CD-Pipelines müssen sich anpassen: **Stripe** produziert über 1000 von seinen Agenten „Minions“ gemergte PRs mit 50.000 Builds/Woche, was kurze Feedback-Schleifen, content-basiertes Caching und DAGs für Pipelines erfordert ([Refactoring.fm](https://refactoring.fm/p/how-ai-is-changing-cicd)). **Anthropic** erklärt, wie die Review-Qualität aufrechterhalten wird, während sich das PR-Volumen alle 45 Tage verdoppelte: automatisierte Sortierung von Änderungen, die menschliche Review erfordern, Reduzierung der Reverts um zwei Drittel, Versiebenfachung der ausgelieferten Änderungen ([Claude Blog](https://claude.dev/blog/our-prs-doubled-every-45-days/)). Sie warnen außerdem vor Anti-Patterns bei „agent harnesses“, um den sicheren Einsatz von Claude Code in Unternehmen zu gewährleisten ([Claude Blog](https://claude.dev/blog/unhobbling-agent-harnesses/)).

**Mozilla** nutzte GPT-6 Cyber, um in 3 Wochen 146 Bugs in Firefox zu finden, mit menschlicher Validierung der Patches (human-in-the-loop) ([OpenAI](https://openai.com/business/customer-stories/mozilla-firefox-security)). **Addy Osmani** warnt vor „agentic skill decay“: ohne bewusstes Lernen verlieren Entwickler ihre Expertise, indem sie zu viel an die KI delegieren, was die Wartbarkeit des IS schwächt ([Addy Osmani](https://addyosmani.com/blog/agentic-skill-decay/)). Im Brownfield-Bereich detailliert er Strategien, um Agenten auf Legacy-Banking-Codebasen zu deployen, ohne die technische Schuld zu verschlimmern ([Addy Osmani](https://addyosmani.com/blog/brownfield-agentic-engineering/)).

Die Sicherheit der Lieferkette ist kritisch: der **GitHub**-Vorfall vom Mai 2026 (bösartige VS-Code-Erweiterung Nx Console, die ein OAuth-Token stahl und 4300 Repositories kopierte) unterstreicht die Bedeutung der Credential-Rotation und der Zugriffs-Governance in DevSecOps-Umgebungen ([GitHub Blog](https://blog.github.com/security/update-on-the-may-2026-github-security-incident/)). **Sourcegraph** bietet KI-Abfragen, um schnell Anwendungen zu erkennen, die anfällig für CVE-2026-142748 (NemesIIS) sind, die auf ASP.NET abzielt ([Sourcegraph](https://sourcegraph.com/blog/dotnet-framework-aspnet-cve-2026-142748-find-affected-apps)).

Zur Evaluierung hinterfragt **Qodo** die Messung von False Negatives in KI-Code-Reviews und das Signal-Rausch-Verhältnis über GitHub ReviewBench ([Qodo](https://www.qodo.ai/blog/how-much-should-a-code-reviewer-say-qodo-on-githubs-reviewbench/)). **Martin Fowler** berichtet, dass eine hohe technische Schuld (CodeScene-Score 2,8 vs. 9,7) die Review-Kosten durch KI-Agenten von 22 auf 35 % erhöht, wobei „Complex Method“ und „Complex Conditional“ am kostspieligsten sind ([Martin Fowler](https://martinfowler.com/fragments/2026-11-20.html)). **Cursor** (60 Mio. $ Funding, Integration von Supermaven) konsolidiert den Markt der agentischen IDEs und wirft Fragen zur Governance des generierten Codes und zum Vendor Risk auf ([Cursor](https://cursor.com/blog/supermaven), [Cursor](https://cursor.com/blog/series-a)). Schließlich open-sourct **Cloudflare** Infire, seine Rust-basierte Inferenz-Engine, optimiert für GPU-Durchsatz und Speichersicherheit, mit Unterstützung für Kimi K2.5 und „Agent Swarm“ ([Cloudflare](https://blog.cloudflare.com/open-sourcing-infire/)).

## 5. 🏦 KI & Bankgeschäftsfelder: Retail, Asset Management, CIB & Digital Assets

### Retail Banking (Privatkundengeschäft)
Die **Entity Resolution** im großen Maßstab (Blocking, Matching, Clustering) ermöglicht den Aufbau zuverlässiger Kundenreferenzsysteme (Customer 360) und gewährleistet die KYC/AML-Compliance durch Identifizierung realer Entitäten hinter mehreren Beschreibungen ([The Morning Paper](https://blog.acolyer.org/2020/12/14/entity-resolution/)). Die Echtzeit-Erkennung von Transaktionsbetrug basiert auf Graph-Architekturen (Neptune/Neo4j) und Inferenzmodellen mit 1M RPS wie bei Netflix ([Netflix Tech Blog](https://netflixtechblog.com/inference-in-netflixs-model-serving-from-classical-ml-to-llms-28ba6b9b08f1)). Das Echtzeit-Kreditscoring profitiert von souveränen Infrastrukturen (Azure Foundry Local), um sensible Daten on-premise mit Confidential Computing zu verarbeiten ([Azure Blog](https://azure.microsoft.com/en-us/blog/from-sovereign-datacenters-to-the-factory-floor-azure-on-your-terms-at-microsoft-ignite-2026/)).

### Asset Management (Vermögensverwaltung)
Agentic GraphRAG (Neo4j Hume 3.3) ermöglicht die Abfrage unstrukturierter Dokumente (Finanzberichte, Earnings Calls) mit nachvollziehbaren Antworten, essenziell für automatische Zusammenfassungen und Marktstimmungsanalysen ([Neo4j Blog](https://neo4j.com/blog/news/graphaware-hume-3-3/)). Governance-basiertes Text-to-SQL (IBM watsonx) demokratisiert den Zugriff auf strukturierte Daten (Portfolios, Exposures) mittels natürlicher Sprache, mit vollständiger Auditierbarkeit für ESG-Compliance und regulatorisches Reporting ([IBM Data & AI](https://medium.com/ibm-data-ai/ibm-watsonx-data-intelligence-metadata-enrichment-text-to-sql-bf03eef1451b)).

### Corporate & Investment Banking (CIB / Unternehmens- und Investmentbanking)
Die automatisierte Extraktion und Prüfung komplexer Verträge (Term Sheets, Prospekte, 100-seitige AGB) durch KI, wie von Martin Fowler beschrieben, reduziert die Due-Diligence-Fristen drastisch ([Martin Fowler](https://martinfowler.com/fragments/2026-11-20.html)). Risikomodellierung und Echtzeit-Pricing von Derivaten basieren auf entkoppelten Inferenzarchitekturen (Triton) und Echtzeit-Datenpipelines ([Netflix Tech Blog](https://netflixtechblog.com/inference-in-netflixs-model-serving-from-classical-ml-to-llms-28ba6b9b08f1)). Marktüberwachung und Erkennung von Marktmissbrauch nutzen Datengraphen (Neptune TBAC), um Beziehungen zwischen Entitäten nachzuverfolgen ([AWS Neptune Blog](https://aws.amazon.com/blogs/database/securing-multi-team-amazon-neptune-with-tag-based-access-control/)).

### Digital Assets & Krypto
**Bruce Schneier** beschreibt den Betrug durch „Address Poisoning" (Look-alike-Adressen), bei dem über 3 Jahre 89 Mio. USDT umgeleitet wurden, und betont die Bedeutung proaktiver On-Chain-Überwachung und strenger Adressverifizierung für die institutionelle Custody ([Bruce Schneier](https://www.schneier.com/blog/archives/2026/12/stealing-cryptocurrency-using-look-alike-addresses.html)). Die MiCA-Konformität und die Travel Rule erfordern automatisierte Reporting-Infrastrukturen und On-Chain-Anomalieerkennung, mit deterministischen Guardrails für das Liquiditätsrisikomanagement im DeFi-Bereich.

## 📊 Die technische Infografik der Woche

![IBM watsonx.data Intelligence: Text-to-SQL-Architektur mit semantischer Metadaten-Anreicherung](https://cdn-images-1.medium.com/max/1024/1*oLp0hUImLEn__rp5nDmLmA.png)

**Analyse für eine große Bankengruppe:**
Diese Architektur illustriert das Pattern **Semantic Layer + Governed Text-to-SQL**, kritisch für unsere Compliance-Anforderungen. Darin unterscheidet man:
- **Die Ingestion-Schicht**: Verbindung zu DB2-Quellen (Core Banking, Risiko, Transaktionen) über sichere Konnektoren.
- **Die semantische Anreicherung**: Anwendung von Fachbegriffen, Beschreibungen und Qualitäts-Scores auf die Metadaten (Metadata Enrichment), wodurch ein zwischen IT und Fachbereichen geteiltes „Fachwörterbuch“ entsteht.
- **Die Text-to-SQL-Engine**: Übersetzung natürlicher Sprache in optimierte SQL-Abfragen, mit Governance-Schicht (Audit-Logs, Maskierung sensibler Daten gemäß Berechtigungen).
- **Die FastAPI-API**: sichere Bereitstellung des Dienstes für KI-Agenten oder Fachinterfaces (KYC-Chatbot, Risiko-Copilot).

**Operative Herausforderungen:** Diese Architektur ermöglicht den Einsatz zuverlässiger KI-Agenten auf unseren sensiblen Bankdaten, ohne die komplexen technischen Schemata direkt zu exponieren. Die Governance ist von Beginn an integriert (DSGVO, Nachvollziehbarkeit der Abfragen). Für die Skalierung auf IBM Cloud muss auf die Latenz der Metadaten-Anreicherung bei großen Volumina und auf das Caching der semantischen Embeddings geachtet werden.

*Quelle: [IBM Data & AI - watsonx.data Intelligence](https://medium.com/ibm-data-ai/ibm-watsonx-data-intelligence-metadata-enrichment-text-to-sql-bf03eef1451b)*

## 🗺️ Die strategische Karte (Wardley Map) der Woche

![Wardley Map - Pädagogisches Beispiel des Teesalons von Simon Wardley](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgdDK7_kvC0fkbYJNouIDIUHo0yfvBugq5bKMmUxavEs3YKYzMNHZok1ibhTtU4jGlaRGeElExA0dVfmajAKTQHNdZJFaQbzx3RgYnMX3z2I0q9KX5ITL5ViB6f6LoXYv2aCslodOxxKJXmZdq0EeL6TBFMWUO-frYqS-M3UDfMe5JgLiodljA1Rg/w400-h145/map04.png)

**Strategische Analyse nach der Wardley-Methodik:**
Diese Karte illustriert die vertikale Wertschöpfungskette (vom Benutzerbedarf „Tee trinken“ oben bis zu den Infrastrukturkomponenten unten) und die horizontale Evolutionsachse (Genesis links → Commodity rechts).

- **Wertschöpfungskette**: Man sieht, wie sich der Fachbedarf in Komponenten (Wasser, Wasserkocher, Tasse, Tee) bis zu den Basis-Utilities (Strom, Leitungswasser) zerlegt.
- **Evolution**: Die Komponenten links (Genesis/Custom) sind diejenigen, bei denen man differenzieren kann (z. B. ein maßgeschneiderter Wasserkocher für eine spezifische Teesorte), während die rechts (Commodity) standardisiert werden müssen (z. B. Strom, Wasser).
- **Bankanwendung**: In unserem IS entwickelt sich die LLM-Inferenz schnell zur Commodity (Open-Source-Modelle, standardisierte APIs), während die fachliche semantische Schicht (Bankontologien, Compliance-Regeln) „Custom“ bleibt und unsere Differenzierung darstellt. Wardley Maps helfen uns zu entscheiden, wo wir investieren (Genesis/Custom-Komponenten) und wo wir kaufen (Commodity Cloud, Managed Services wie ELB Envoy oder OpenSearch).

*Quelle: [Simon Wardley - A good enough map](https://blog.gardeviance.org/2024/02/a-good-enough-map.html)*

## 🚀 Pilotprojekte zur Einführung innerhalb von 3 Monaten

### Projekt 1: Sicherer Entwickler-Agent auf Legacy-Codebase (Brownfield)
- **Ziel**: Validierung, dass ein SWE-Agent (Claude Code/Codex) ein kritisches Legacy-Modul (z. B. Kreditrisikoberechnung) ohne Qualitäts- oder Sicherheitseinbußen refaktorisieren kann – mit verstärkter menschlicher Governance.
- **Teamumfang**: 10 Personen — 3 Senior Backend-Entwickler, 2 Frontend-Entwickler, 1 IT-Architekt, 1 CISO, 1 Product Owner Risikomanagement, 1 Data Engineer, 1 DevOps.
- **Dauer & Meilensteine**:
  - **M1**: Einrichtung des sicheren Agent-Harness (Anti-Patterns Anthropic), Integration von RAG Semantic Code Search im Repository, Definition der Guardrails (Non-Regression-Tests, KI- + menschliche Review).
  - **M2**: Erster Refactoring-Sprint auf einem isolierten Modul, Messung des „Code Health“ (CodeScene) vorher/nachher, Anpassung der Prompts (CLAUDE.md).
  - **M3**: Erweiterung auf ein zweites Modul, Bewertung der generierten technischen Schulden, Compliance-Bericht (Auditierbarkeit des KI-Codes).
- **Erfolgskriterien**: 30 % Reduzierung der Entwicklungszeit im Zielmodul; Revert-Rate < 2 %; CodeScene-Score gehalten oder verbessert; 100 % der PRs durch Mensch + KI geprüft.
- **Risiken**: Agentic Skill Decay (Kompetenzverlust der Entwickler) → Mitigation durch systematische Reviews und wöchentliche Retrospektiven; Leck sensibler Code zum Modell → Mitigation durch lokale Inferenz (Mellum2.1) oder souveräne Umgebung (Azure Foundry Local).

### Projekt 2: Semantic Code Search RAG auf Anwendungsbestand
- **Ziel**: Einsatz einer semantischen Suchmaschine (Typ JetBrains Air Context) auf unserem Anwendungsmonolithen, um das Verständnis des Legacy-Codes für neue Entwickler und Agenten zu beschleunigen.
- **Teamumfang**: 8 Personen — 2 Backend-Entwickler, 1 Data Engineer (Vector DB), 1 Architekt, 1 Product Owner, 2 „Botschafter“-Entwickler Fachbereich, 1 Sicherheitsexperte.
- **Dauer & Meilensteine**:
  - **M1**: Vektorindexierung (Merkle-Tree Git-aware) einer Fachdomäne (z. B. Zahlungen), Einrichtung von Prefetch-Hooks.
  - **M2**: Integration in die IDE (VS Code/Cursor) mit Agent-Anweisungen (AGENTS.md), Offline-Benchmarks (Anzahl der Durchläufe, Latenz, Kosten).
  - **M3**: Erweiterung auf 3 weitere Domänen, Messung des Produktivitätsgewinns (Suchzeit einer Funktion).
- **Erfolgskriterien**: 40 % Reduzierung der Informationssuchzeit im Code; Adoptionsrate > 70 % der Entwickler im Umfang; 0 Datenleck-Vorfälle.
- **Risiken**: Halluzinationen des Agenten am Code → Mitigation durch systematische Quellenprüfung (Datei-/Zeilen-Zitate); Kosten der Indexierung → Mitigation durch inkrementelle Indexierung.

### Projekt 3: GraphRAG für AML-Compliance-Untersuchungen
- **Ziel**: Validierung des Agentic GraphRAG (Neo4j Hume oder Neptune) zur Beschleunigung von Betrugs-/AML-Ermittlungen mit nachvollziehbaren und regulatorisch vertretbaren Antworten.
- **Teamumfang**: 10 Personen — 2 Data Engineers (Graph DB), 2 AML-Compliance-Analysten, 1 Data-Architekt, 1 Compliance-CISO, 1 Juristischer Product Owner, 2 Entwickler, 1 Betrugsexperte.
- **Dauer & Meilensteine**:
  - **M1**: Graph-Modellierung (Entitäten, Transaktionen, Relationen) auf einer Stichprobe anonymisierter Daten, Einrichtung von TBAC (Tag-Based Access Control).
  - **M2**: Deployment des GraphRAG-Agenten mit „Bring Your Own Data“ (schnelle CSV-Integration), Tests der Antwort-Rückverfolgbarkeit (bis zur Quelle).
  - **M3**: Realer Untersuchungsfall (synthetische Daten), Messung der Ermittlungszeit vs. manueller Prozess, juristische Validierung der Erklärbarkeit.
- **Erfolgskriterien**: 50 % Reduzierung der AML-Ermittlungszeit; 100 % der Antworten bis zu den Quelldaten rückverfolgbar; Compliance validiert durch interne Compliance (DORA, Auditierbarkeit).
- **Risiken**: Bias in den Graph-Daten → Mitigation durch regelmäßiges Algorithmus-Audit; Exposition sensibler Daten → Mitigation durch Verschlüsselung at rest und striktes TBAC.

### Projekt 4: Hybrides FinOps Bare-Metal/Cloud für KI-Workloads
- **Ziel**: Bewertung des Railway-Modells (eigene Racks + gemietete Cloud) für unsere KI-Inferenz-Workloads zur Optimierung der Kosten pro generiertem Token.
- **Teamumfang**: 8 Personen — 2 Infrastruktur-Architekten, 1 FinOps, 1 Data Scientist (ML), 1 CISO, 1 IT-Einkaufsverantwortlicher, 2 DevOps, 1 Plattform-Product Owner.
- **Dauer & Meilensteine**:
  - **M1**: Audit der aktuellen Inferenzkosten (Public Cloud), Berechnung des TCO Bare-Metal vs. Cloud für unsere Modelle (GPU).
  - **M2**: Einrichtung eines Workload-Placement-Orchestrators (Entscheidungsregeln Kosten/Latenz), Test auf einem nicht-kritischen Modell.
  - **M3**: Erweiterung auf ein kritisches Modell (Entwickler-Assistent), Messung der erzielten Einsparungen und der Latenz.
- **Erfolgskriterien**: 30–40 % Reduzierung der Inferenzkosten im Testumfang; Latenz gehalten < 200 ms; Verfügbarkeit > 99,9 %.
- **Risiken**: Operative Komplexität des Hybriden → Mitigation durch Automatisierung der Orchestrierung; Risiko der Unterauslastung von Bare-Metal → Mitigation durch vorhersehbare Workloads (Batch) auf Bare-Metal, Burst auf Cloud.

## 🏢 Reale Projekte im großen Maßstab

### Railway: Bare-Metal-Cloud im Maßstab mit 48 Mitarbeitern
- **Kategorie**: Rationalisierung & Vereinfachung des IS
- **Kontext & anfängliche Hürde**: Eine leistungsfähige und wirtschaftliche PaaS für 5 Millionen Nutzer bereitstellen – ohne die exponentiellen Kosten einer reinen Public Cloud.
- **Architektur & Deployment**: Hybride Infrastruktur (eigene Bare-Metal-Racks, ergänzt durch gemietete Cloud-Kapazität), Custom-Orchestrator, der das Workload-Placement anhand von Kosten und Latenz entscheidet. Lean-Team mit 48 Mitarbeitern.
- **Quantifizierter Impact & Ergebnisse**: Infrastrukturkosten um mehrere Faktoren gesenkt gegenüber reiner Cloud; Fähigkeit, 5 Mio. Nutzer mit einem reduzierten Team zu bedienen; Nachweis, dass Bare-Metal für vorhersehbare Workloads weiterhin relevant bleibt.
- **Öffentliche Referenz**: [The Pragmatic Engineer - Building a bare-metal cloud provider with 48 people](https://newsletter.pragmaticengineer.com/p/building-a-bare-metal-cloud-provider)

### Netflix: Einheitliche Inferenzplattform mit 1 Mio. RPS
- **Kategorie**: Skalierbare Architektur & Software Engineering
- **Kontext & anfängliche Hürde**: Von der In-JVM-Ausführung zu einem externalisierten Inferenzdienst wechseln, der klassisches ML, Deep Learning und LLMs in sehr großem Maßstab unterstützt.
- **Architektur & Deployment**: Triton Inference Server + Open Inference Protocol, entkoppelte Out-of-Process-Architektur, vollständiger Workflow (Kontextsammlung, Feature-Encoding, Inferenz, Post-Processing). ~1 Million Anfragen/Sekunde, Hunderte von Modelltypen.
- **Quantifizierter Impact & Ergebnisse**: Latenz für Echtzeit optimiert (Content-Ranking, Betrugserkennung); lineare Skalierbarkeit; Governance versionierter Modelle (einheitliches Artefakt).
- **Öffentliche Referenz**: [Netflix Tech Blog - Inference in Netflix's Model Serving](https://netflixtechblog.com/inference-in-netflixs-model-serving-from-classical-ml-to-llms-28ba6b9b08f1)

### Neo4j GraphAware Hume 3.3: Agentic GraphRAG für die Finanz-Compliance
- **Kategorie**: Data & Agentic AI
- **Kontext & anfängliche Hürde**: AML-/Betrugsanalysten ermöglichen, unstrukturierte Daten und komplexe Graphen abzufragen – mit nachvollziehbaren und regulatorisch vertretbaren Antworten.
- **Architektur & Deployment**: Maestro Deep Read (Agentic GraphRAG), „Bring Your Own Data"-Funktion (visuelle No-Code-CSV-Integration), 13 Architekturschemata für Untersuchungs-Workflows. GraphAware Financial Crime Intelligence im Produktivbetrieb.
- **Quantifizierter Impact & Ergebnisse**: Beschleunigung von Finanzermittlungen; zu 100 % bis zur Quelle nachvollziehbare Antworten (von den Aufsichtsbehörden geforderte Erklärbarkeit); Demokratisierung der Datenanalyse (autonome Analysten, ohne auf Data Engineers warten zu müssen).
- **Öffentliche Referenz**: [Neo4j Developer Blog - GraphAware Hume 3.3](https://neo4j.com/blog/news/graphaware-hume-3-3/)

### Anthropic: KI-Code-Review im Maßstab (PRs verdoppeln sich alle 45 Tage)
- **Kategorie**: Developer Agent & Augmented Developer
- **Kontext & anfängliche Hürde**: Code-Qualität und -Sicherheit aufrechterhalten, während sich das Volumen der Pull Requests dank Claude Code alle 45 Tage verdoppelte – bei strengen Compliance-Anforderungen.
- **Architektur & Deployment**: Intelligente Automatisierung der Triage von Änderungen, die eine menschliche Review erfordern, SWE-Agenten für die Code-Generierung, systematischer Human-in-the-Loop. Enterprise-weites Deployment (Tausende von Entwicklern).
- **Quantifizierter Impact & Ergebnisse**: Rückrollungen um zwei Drittel reduziert (-66 %); siebenfache Steigerung der ausgelieferten Änderungen; Qualität trotz der Explosion KI-generierten Codes gewahrt.
- **Öffentliche Referenz**: [Claude Developer Blog - Our PRs doubled every 45 days](https://claude.dev/blog/our-prs-doubled-every-45-days/)

### Bajaj General Insurance: Sub-Sekunden-Observability bei 15 TB Logs
- **Kategorie**: KI & Bankgeschäft (Versicherung/Finanzen) – Observability
- **Kontext & anfängliche Hürde**: 40–60 Sekunden Latenz bei der Log-Suche auf selbstverwaltetem PostgreSQL/Redis, SPOF in der Custom-Korrelations-API, hoher MTTR bei Incidents.
- **Architektur & Deployment**: Migration zu Amazon OpenSearch Service mit Multi-Tier-Architektur (hot/warm/cold), automatisches Tiered Storage, ECS für die Microservices. 15 TB Daten, Latenz < 1 Sekunde.
- **Quantifizierter Impact & Ergebnisse**: Drastische MTTR-Reduzierung; Kostenoptimierung durch Tiering; Eliminierung des SPOF; verbesserte Echtzeit-Anomalieerkennung (Betrug, Incidents).
- **Öffentliche Referenz**: [AWS Architecture Blog - Bajaj General Insurance OpenSearch](https://aws.amazon.com/blogs/architecture/how-bajaj-general-insurance-achieved-sub-second-log-search-with-amazon-opensearch-service/)

---

**💬 Diskussionsfrage:** Während autonome Agenten (SWE Agents) in manchen Teams bereits mehr Code produzieren als Menschen: Wie strukturiert man bei BNP Paribas die Governance, um sicherzustellen, dass Velocity nicht auf Kosten technischer Schulden und Sicherheit geht – und welche Rolle spielt der Enterprise Architect in dieser neuen „Mensch-Maschine"-Gleichung?
