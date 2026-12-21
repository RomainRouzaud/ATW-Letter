# 🚀 **Tech Watch S50: Autonomous agents, sovereign cloud and technical debt in the spotlight**

Deze week markeert een keerpunt: Agentic AI assists de ontwikkelaar niet langer alleen, maar transformeert onze CI/CD-pipelines, onze infrastructuursstrategieën (van bare-metal tot sovereign cloud) en onze governance-verplichtingen radicaal. Tussen de aankondiging van modellen die 24 uur achter elkaar kunnen redeneren, supply chain-incidenten gericht op AI-coderingstools, en regelgevingsdruk (DORA, EU AI Act, MiCA), staat de bancaire IT-afdeling voor een ongekende versnelling. Hier is onze strategische analyse.

## 1. 🔄 Rationalisatie & Vereenvoudiging van het IS

Rationalisatie is niet langer een optie: het wordt een economische overlevingsvoorwaarde. **Railway** toont aan dat je met slechts 48 medewerkers 5 miljoen gebruikers kunt bedienen door eigen bare-metal racks te combineren met gehuurde cloudcapaciteit, aangestuurd door een intelligente orchestrator die de plaatsing van workloads bepaalt op basis van kosten ([lees het artikel](https://newsletter.pragmaticengineer.com/p/building-a-bare-metal-cloud-provider)). Deze hybride 'FinOps native'-aanpak daagt ons direct uit op onze eigen hostingstrategieën.

Wat observability betreft, heeft **Bajaj General Insurance** de log-zoeklatentie van 40-60 seconden teruggebracht tot minder dan één seconde op 15 TB aan data door te migreren naar Amazon OpenSearch Service met tiered storage, waardoor een kritieke SPOF werd geëlimineerd ([AWS Architecture Blog](https://aws.amazon.com/blogs/architecture/how-bajaj-general-insurance-achieved-sub-second-log-search-with-amazon-opensearch-service/)). **Capital One** stimuleert standaardisatie met OpenTelemetry om het verzamelen van telemetry te ontkoppelen van de visualisatie, waardoor vendor lock-in wordt vermeden in het hele gedistribueerde IS ([Capital One Tech](https://medium.com/capital-one-tech/centralized-observability-with-opentelemetry-e2ac6ad5a998)).

AWS vergemakkelijkt de rationalisatie van service mesh-architecturen met **ELB for Envoy** in GA: beheerd patchen, Nitro-isolatie in de klant-VPC, terwijl de xDS-configuratie behouden blijft ([InfoQ](https://www.infoq.com/news/2026/12/elb-envoy-generally-available/)). Tot slot beschrijft **GitHub** zijn migratie naar multi-regionale Azure (46 primaire MySQL-databases overgedragen, Kubernetes-clusters >1000 nodes) met load shedding-strategieën op basis van prioriteit en DR-oefeningen in 4 minuten 40 ([GitHub Engineering](https://blog.github.com/news-insights/company-news/github-availability-report-november-2026/)).

## 2. 🏗️ Evoluerende Architectuur & Software Engineering

**Simon Wardley** herinnert ons eraan via zijn Wardley Maps dat de architecturenstrategie moet steunen op het in kaart brengen van de evolutie van componenten (Genesis → Commodity) om te beslissen waar te investeren en waar te commoditiseren ([Better for Less](https://medium.com/wardleymaps/better-for-less-58fe8c0a3aaa), [A good enough map](https://blog.gardeviance.org/2024/02/a-good-enough-map.html)). Deze aanpak hekelt de anti-patronen van massale outsourcing via LOTs en kostbare change control.

Voor bedrijfsmodellering blijft **Domain-Driven Design** (Bounded Contexts, Ubiquitous Language) essentieel om code af te stemmen op complexe bancaire bedrijfsregels, ongeacht monolithische of microservices-architectuur ([ByteByteGo](https://blog.bytebytego.com/p/domain-driven-design-ddd-demystified-182)). Wat betreft de consistentie van gedistribueerde data biedt **ByteByteGo** een volledige mapping van modellen (eventual, causal, linearizability) om te arbitreren tussen sterke consistentie (rekening saldi) en relaxte consistentie (analytics) ([The Full Spectrum Of Data Consistency Models](https://blog.bytebytego.com/p/the-full-spectrum-of-data-consistency)).

**Capital One** beschrijft zijn cell-based architectuur voor langlopende gedistribueerde compute workloads (Ray, Spark) met drainagemanagement en multi-AZ checkpointing ([Capital One Tech](https://medium.com/capital-one-tech/cell-architecture-for-distributed-compute-79ef14a94a33)). **Netflix** externaliseert zijn inferentie via Triton Inference Server en het Open Inference Protocol, waarbij 1 miljoen requests per seconde worden verwerkt over honderden modeltypes (klassieke ML tot LLM) in een van de JVM ontkoppelde architectuur ([Netflix Tech Blog](https://netflixtechblog.com/inference-in-netflixs-model-serving-from-classical-ml-to-llms-28ba6b9b08f1)). Tot slot anticipeert **Cloudflare** de dringende migratie naar post-quantum cryptografie (PQC) tegen januari 2027 voor TLS-certificaten, naar aanleiding van door AI ontdekte wiskundige kwetsbaarheden in P-256 ([Cloudflare Blog](https://blog.cloudflare.com/pq-your-domain/)).

## 3. 🧠 Data & Agentic AI

Datagovernance ontmoet generatieve AI met **IBM watsonx.data Intelligence**: semantische verrijking van DB2-metagegevens en Text-to-SQL waarmee in natuurlijke taal bevraagd kan worden op gevoelige bancaire data (risico-exposities, transacties) op traceerbare en conforme wijze ([IBM Data & AI](https://medium.com/ibm-data-ai/ibm-watsonx-data-intelligence-metadata-enrichment-text-to-sql-bf03eef1451b)).

Voor fraude- en AML-detectie introduceert **Neo4j GraphAware Hume 3.3** Agentic GraphRAG met tot de bron traceerbare antwoorden (Maestro Deep Read) en "Bring Your Own Data" om CSV-bestanden te integreren in de onderzoeksgrafiek zonder te programmeren ([Neo4j Blog](https://neo4j.com/blog/news/graphaware-hume-3-3/)). **AWS Neptune** beveiligt multi-team grafen via Tag-Based Access Control (TBAC) voor de segregatie tussen AML en KYC ([AWS Neptune Blog](https://aws.amazon.com/blogs/database/securing-multi-team-amazon-neptune-with-tag-based-access-control/)).

Wat soevereiniteit betreft kondigt **Microsoft Ignite 2026** Azure Foundry Local aan op Azure Local met confidential computing (AMD SEV-SNP, Intel TDX, vertrouwelijke GPU's binnenkort beschikbaar) om AI-agents (fraude, KYC, scoring) lokaal uit te voeren, wat data-residentie en DORA-compliancy garandeert ([Azure Blog](https://azure.microsoft.com/en-us/blog/from-sovereign-datacenters-to-the-factory-floor-azure-on-your-terms-at-microsoft-ignite-2026/)). **Meltwater** illustreert de multi-tier Elasticsearch-architectuur (hot/warm/cold/vector) op Graviton4 voor miljarden documenten met sub-seconde latentie ([AWS Architecture Blog](https://aws.amazon.com/blogs/architecture/how-meltwater-boosted-elasticsearch-performance-with-aws-graviton4/)). **IBM Instana** biedt observability van AI-agents via Task Hierarchy en Trajectory (ReAct: Thought/Action/Observation) om redeneringen te traceren en anomalieën te detecteren ([IBM Cloud](https://medium.com/ibm-cloud/a-walkthrough-of-task-hierarchy-and-trajectory-in-instana-6d5ef8f92dd6)). Tot slot voegt **AWS AgentCore Memory** attribuutfiltering toe voor agents op grote schaal (200 interacties, 5000 gelijktijdige sessies) ([Off-by-none](https://offbynone.io/issues/371/)).

## 4. 💻 Ontwikkelagent & Geaugmenteerde Ontwikkelaar

Deze week bevestigt de opschaling van autonome softwareagents (SWE agents). **OpenAI GPT-6.3 Astra** blinkt uit op Terminal-Bench 4.1 met een kostprijs per taak gedeeld door 10 en een "persistent reasoning"-modus die 24 uur autonoom werk aan complexe refactorisaties mogelijk maakt ([Simon Willison](https://simonwillison.net/2026/Dec/11/gpt-63-astra/)). **JetBrains** beschrijft de integratie van een RAG pipeline voor semantisch codezoeken in Claude Code/Codex, inclusief instructiebestanden (CLAUDE.md), prefetch-hooks en offline benchmarks om de werkelijke winst te meten ([JetBrains AI](https://blog.jetbrains.com/ai/2026/12/building-a-rag-pipeline-for-semantic-code-search-a-developer-diary-and-field-notes-2/)). Hun model **Mellum2.1 Instruct** (MoE 12B/2.5B) levert 1,8x snellere antwoorden voor eenvoudige agenttaken, ideaal voor lokale inferentie ([JetBrains AI](https://blog.jetbrains.com/ai/2026/11/mellum2-1-instruct-is-out-bringing-faster-answers-for-coding-agents/)).

CI/CD-pipelines moeten mee evolueren: **Stripe** genereert meer dan 1000 samengevoegde PR's via zijn "Minions"-agents met 50.000 builds per week, wat korte feedbacklussen, content-based caching en DAG's voor pipelines vereist ([Refactoring.fm](https://refactoring.fm/p/how-ai-is-changing-cicd)). **Anthropic** legt uit hoe reviewkwaliteit te behouden terwijl het PR-volume elke 45 dagen verdubbelde: geautomatiseerde triage van wijzigingen die menselijke review vereisen, tweederde reductie van reverts, zevenvoudige toename van opgeleverde wijzigingen ([Claude Blog](https://claude.dev/blog/our-prs-doubled-every-45-days/)). Ze waarschuwen tevens voor de anti-patronen van "agent harnesses" om de enterprise-deployment van Claude Code te beveiligen ([Claude Blog](https://claude.dev/blog/unhobbling-agent-harnesses/)).

**Mozilla** gebruikte GPT-6 Cyber om in 3 weken 146 bugs in Firefox te vinden, met menselijke validatie van de patches (human-in-the-loop) ([OpenAI](https://openai.com/business/customer-stories/mozilla-firefox-security)). **Addy Osmani** waarschuwt voor "agentic skill decay": zonder bewuste leerinspanning verliezen ontwikkelaars hun expertise door te veel te delegeren aan AI, wat de onderhoudbaarheid van het informatiesysteem verzwakt ([Addy Osmani](https://addyosmani.com/blog/agentic-skill-decay/)). Voor brownfield detailleert hij strategieën om agents te deployen op legacy bancaire codebases zonder de technische schuld te verergeren ([Addy Osmani](https://addyosmani.com/blog/brownfield-agentic-engineering/)).

De beveiliging van de supply chain is kritiek: het **GitHub**-incident van mei 2026 (kwaadaardige VS Code-extensie Nx Console die een OAuth-token stal en 4300 repositories kopieerde) onderstreept het belang van credential-rotatie en toegangsgovernance in DevSecOps-omgevingen ([GitHub Blog](https://blog.github.com/security/update-on-the-may-2026-github-security-incident/)). **Sourcegraph** biedt AI-queries om snel applicaties te identificeren die kwetsbaar zijn voor CVE-2026-142748 (NemesIIS) gericht op ASP.NET ([Sourcegraph](https://sourcegraph.com/blog/dotnet-framework-aspnet-cve-2026-142748-find-affected-apps)).

Wat evaluatie betreft onderzoekt **Qodo** de meting van false negatives in AI-codereviews en de signaal/ruis-verhouding via GitHub ReviewBench ([Qodo](https://www.qodo.ai/blog/how-much-should-a-code-reviewer-say-qodo-on-githubs-reviewbench/)). **Martin Fowler** rapporteert dat een hoge technische schuld (CodeScene-score 2,8 vs 9,7) de reviewkosten door AI-agents verhoogt van 22% naar 35%, waarbij "Complex Method" en "Complex Conditional" het kostbaarst zijn ([Martin Fowler](https://martinfowler.com/fragments/2026-11-20.html)). **Cursor** (60M$ opgehaald, integratie van Supermaven) consolideert de markt van agentische IDE's en bevraagt de governance van gegenereerde code en vendor risk ([Cursor](https://cursor.com/blog/supermaven), [Cursor](https://cursor.com/blog/series-a)). Tot slot open-sourcet **Cloudflare** Infire, zijn in Rust geschreven inferentiemotor geoptimaliseerd voor GPU-doorvoer en geheugenveiligheid, met ondersteuning voor Kimi K2.5 en "Agent Swarm" ([Cloudflare](https://blog.cloudflare.com/open-sourcing-infire/)).

## 5. 🏦 AI & Bankzaken: Retail, Asset Management, CIB & Digital Assets

### Retail Banking (Particulier bankieren)
**Entity resolution** op grote schaal (blocking, matching, clustering) maakt het mogelijk om betrouwbare klantreferenties (Customer 360) op te bouwen en KYC/AML-compliance te waarborgen door de werkelijke entiteiten achter meerdere beschrijvingen te identificeren ([The Morning Paper](https://blog.acolyer.org/2020/12/14/entity-resolution/)). Real-time transactiefraudedetectie is gebaseerd op graph-architecturen (Neptune/Neo4j) en inferentiemodellen met 1M RPS zoals bij Netflix ([Netflix Tech Blog](https://netflixtechblog.com/inference-in-netflixs-model-serving-from-classical-ml-to-llms-28ba6b9b08f1)). Real-time kredietscoring profiteert van soevereine infrastructuren (Azure Foundry Local) om gevoelige gegevens on-premise te verwerken met confidential computing ([Azure Blog](https://azure.microsoft.com/en-us/blog/from-sovereign-datacenters-to-the-factory-floor-azure-on-your-terms-at-microsoft-ignite-2026/)).

### Asset Management (Vermogensbeheer)
Agentic GraphRAG (Neo4j Hume 3.3) maakt het mogelijk om ongestructureerde documenten (financiële rapporten, earnings calls) te bevragen met traceerbare antwoorden, essentieel voor automatische synthese en marktsentimentanalyse ([Neo4j Blog](https://neo4j.com/blog/news/graphaware-hume-3-3/)). Beheerde Text-to-SQL (IBM watsonx) democratiseert de toegang tot gestructureerde gegevens (portefeuilles, blootstellingen) via natuurlijke taal, met volledige auditbaarheid voor ESG-compliance en regelgevende rapportage ([IBM Data & AI](https://medium.com/ibm-data-ai/ibm-watsonx-data-intelligence-metadata-enrichment-text-to-sql-bf03eef1451b)).

### Corporate & Investment Banking (CIB / Zakelijk & Investeringsbankieren)
Geautomatiseerde extractie en audit van complexe contracten (term sheets, prospectussen, 100-pagina's AV) door AI, zoals genoemd door Martin Fowler, verminderen de due diligence-termijnen drastisch ([Martin Fowler](https://martinfowler.com/fragments/2026-11-20.html)). Risicomodellering en real-time pricing van derivaten zijn gebaseerd op ontkoppelde inferentie-architecturen (Triton) en real-time datapijplijnen ([Netflix Tech Blog](https://netflixtechblog.com/inference-in-netflixs-model-serving-from-classical-ml-to-llms-28ba6b9b08f1)). Markttoezicht en detectie van marktmisbruik gebruiken datagraphs (Neptune TBAC) om relaties tussen entiteiten te traceren ([AWS Neptune Blog](https://aws.amazon.com/blogs/database/securing-multi-team-amazon-neptune-with-tag-based-access-control/)).

### Digital Assets & Crypto
**Bruce Schneier** beschrijft de oplichting via "address poisoning" (look-alike adressen) die 89M$ aan USDT heeft omgeleid over 3 jaar, wat het belang onderstreept van proactieve on-chain monitoring en rigoureuze adresverificatie voor institutionele custody ([Bruce Schneier](https://www.schneier.com/blog/archives/2026/12/stealing-cryptocurrency-using-look-alike-addresses.html)). MiCA-compliance en de Travel Rule vereisen geautomatiseerde rapportage-infrastructuren en on-chain anomaliedetectie, met deterministische safeguards voor liquiditeitsrisicobeheer in DeFi.

## 📊 De Technische Infographic van de Week

![IBM watsonx.data Intelligence: Text-to-SQL-architectuur met semantische verrijking van metagegevens](https://cdn-images-1.medium.com/max/1024/1*oLp0hUImLEn__rp5nDmLmA.png)

**Analyse voor een grote bankgroep:**
Deze architectuur illustreert het patroon **Semantic Layer + governed Text-to-SQL**, cruciaal voor onze compliance-uitdagingen. We onderscheiden hierin:
- **De ingestielaag**: verbinding met DB2-bronnen (core banking, risico, transacties) via beveiligde connectoren.
- **Semantische verrijking**: toepassing van zakelijke termen, beschrijvingen en kwaliteitsscores op de metagegevens (Metadata Enrichment), wat een gedeeld zakelijk "woordenboek" creëert tussen IT en business.
- **De Text-to-SQL-engine**: vertaling van natuurlijke taal naar geoptimaliseerde SQL-queries, met een governancelaag (audit logs, maskering van gevoelige gegevens volgens autorisaties).
- **De FastAPI-API**: beveiligde ontsluiting van de service naar AI-agents of zakelijke interfaces (KYC-chatbot, risico-copiloot).

**Operationele uitdagingen:** Deze architectuur maakt het mogelijk om betrouwbare AI-agents te implementeren op onze gevoelige bankgegevens zonder de complexe technische schema's direct bloot te stellen. Governance is vanaf het ontwerp geïntegreerd (AVG, auditbaarheid van queries). Voor de schaalbaarheid op IBM Cloud moet aandacht worden besteed aan de latentie van metagegevensverrijking bij grote volumes en aan het cachen van semantische embeddings.

*Bron: [IBM Data & AI - watsonx.data Intelligence](https://medium.com/ibm-data-ai/ibm-watsonx-data-intelligence-metadata-enrichment-text-to-sql-bf03eef1451b)*

## 🗺️ De Strategische Kaart (Wardley Map) van de Week

![Wardley Map - Pedagogisch voorbeeld van de theesalon door Simon Wardley](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgdDK7_kvC0fkbYJNouIDIUHo0yfvBugq5bKMmUxavEs3YKYzMNHZok1ibhTtU4jGlaRGeElExA0dVfmajAKTQHNdZJFaQbzx3RgYnMX3z2I0q9KX5ITL5ViB6f6LoXYv2aCslodOxxKJXmZdq0EeL6TBFMWUO-frYqS-M3UDfMe5JgLiodljA1Rg/w400-h145/map04.png)

**Strategische analyse volgens de Wardley-methodologie:**
Deze kaart illustreert de verticale waardeketen (van de gebruikersbehoefte "thee drinken" bovenaan, tot de infrastructuurcomponenten onderaan) en de horizontale evolutie-as (Genesis links → Commodity rechts).

- **Waardeketen**: We zien hoe de zakelijke behoefte wordt gedecomposeerd in componenten (water, waterkoker, kop, thee) tot aan de basisvoorzieningen (elektriciteit, stromend water).
- **Evolutie**: De componenten links (Genesis/Custom) zijn degene waarmee we ons kunnen onderscheiden (bijv. een custom waterkoker voor een specifieke thee), terwijl die rechts (Commodity) gestandaardiseerd moeten worden (bijv. elektriciteit, water).
- **Banktoepassing**: In ons IS evolueert LLM-inferentie snel naar commodity (open-source modellen, gestandaardiseerde API's), terwijl de zakelijke semantische laag (bankontologieën, compliance-regels) "Custom" blijft en onze differentiatie vormt. Wardley Maps helpen ons te beslissen waar we investeren (genesis/custom-componenten) en waar we inkopen (commodity cloud, beheerde services zoals ELB Envoy of OpenSearch).

*Bron: [Simon Wardley - A good enough map](https://blog.gardeviance.org/2024/02/a-good-enough-map.html)*

## 🚀 Pilotprojecten te lanceren binnen 3 maanden

### Project 1: Beveiligde Ontwikkelagent op Legacy Codebase (Brownfield)
- **Doel**: Valideren dat een SWE-agent (Claude Code/Codex) een kritieke legacy-module (bijv. kredietrisicoberekening) kan refactoren zonder de kwaliteit of beveiliging aan te tasten, met versterkte menselijke governance.
- **Teamomvang**: 10 personen — 3 senior backend-ontwikkelaars, 2 frontend-ontwikkelaars, 1 SI-architect, 1 RSSI, 1 PO métier risico, 1 data engineer, 1 DevOps.
- **Duur & Mijlpalen**:
  - **M1**: Opzetten van de beveiligde agent harness (anti-patterns Anthropic), integratie van RAG semantic code search op de repo, definitie van safeguards (non-regressietests, IA + menselijke review).
  - **M2**: Eerste refactoring-sprint op een geïsoleerde module, meting van de "code health" (CodeScene) voor/na, aanpassing van de prompts (CLAUDE.md).
  - **M3**: Uitbreiding naar een tweede module, evaluatie van de gegenereerde technische schuld, compliance-rapport (auditbaarheid van IA-code).
- **Succescriteria**: 30% reductie van de ontwikkeltijd op de doelmodule; revert-rate < 2%; CodeScene-score behouden of verbeterd; 100% van de PR's gereviewd door mens + IA.
- **Risico's**: Agentic skill decay (verlies van vaardigheden van de devs) → mitigatie door systematische reviews en wekelijkse retrospectives; Lek van gevoelige code naar het model → mitigatie door lokale inferentie (Mellum2.1) of soevereine omgeving (Azure Foundry Local).

### Project 2: Semantic Code Search RAG op Applicatielandschap
- **Doel**: Een semantische zoekmachine (type JetBrains Air Context) deployen op ons monolithische applicatielandschap om het begrip van legacy-code door nieuwe ontwikkelaars en agents te versnellen.
- **Teamomvang**: 8 personen — 2 backend-ontwikkelaars, 1 data engineer (vector DB), 1 architect, 1 PO, 2 "ambassadeur"-ontwikkelaars métier, 1 beveiligingsexpert.
- **Duur & Mijlpalen**:
  - **M1**: Vectorindexering (Merkle-tree Git-aware) van een métierdomein (bijv. betalingen), Einrichtung van prefetch-hooks.
  - **M2**: Integratie in de IDE (VS Code/Cursor) met agent-instructies (AGENTS.md), offline benchmarks (aantal turns, latentie, kosten).
  - **M3**: Uitbreiding naar 3 extra domeinen, meting van de productiviteitswinst (zoekduur van een functie).
- **Succescriteria**: 40% reductie van de zoektijd naar informatie in de code; adoptiegraad > 70% van de devs in de scope; 0 incidenten met datalekken.
- **Risico's**: Hallucinaties van de agent op de code → mitigatie door systematische verificatie van bronnen (bestands-/regelcitaten); Kosten van de indexering → mitigatie door incrementele indexering.

### Project 3: GraphRAG voor AML-compliance-onderzoek
- **Doel**: Valideren van Agentic GraphRAG (Neo4j Hume of Neptune) om fraude-/AML-onderzoeken te versnellen met traceerbare en regelgevend verdedigbare antwoorden.
- **Teamomvang**: 10 personen — 2 data engineers (graph DB), 2 AML-compliance-analisten, 1 data-architect, 1 compliance-RSSI, 1 juridisch PO, 2 ontwikkelaars, 1 fraude-expert.
- **Duur & Mijlpalen**:
  - **M1**: Modellering van de graaf (entiteiten, transacties, relaties) op een sample van geanonimiseerde data, Einrichtung van TBAC (tag-based access control).
  - **M2**: Deployen van de GraphRAG-agent met "Bring Your Own Data" (snelle CSV-integratie), tests van traceerbaarheid van antwoorden (tot aan de bron).
  - **M3**: Real-life onderzoekscasus (synthetische data), meting van onderzoekstijd vs handmatig proces, juridische validatie van de uitlegbaarheid.
- **Succescriteria**: 50% reductie van de AML-onderzoekstijd; 100% van de antwoorden traceerbaar tot aan de brondata; compliance gevalideerd door interne compliance (DORA, auditbaarheid).
- **Risico's**: Bias in de graafdata → mitigatie door regelmatige audit van de algoritmes; Blootstelling van gevoelige data → mitigatie door encryptie at rest en strikte TBAC.

### Project 4: Hybride FinOps Bare-Metal/Cloud voor AI-workloads
- **Doel**: Evalueren van het Railway-model (eigen racks + gehuurde cloud) voor onze AI-inferentieworkloads om de kosten per gegenereerde token te optimaliseren.
- **Teamomvang**: 8 personen — 2 infra-architecten, 1 FinOps, 1 data scientist (ML), 1 RSSI, 1 IT-inkoopverantwoordelijke, 2 DevOps, 1 platform-PO.
- **Duur & Mijlpalen**:
  - **M1**: Audit van de huidige inferentiekosten (public cloud), berekening van de TCO bare-metal vs cloud voor onze modellen (GPU).
  - **M2**: Opzetten van een workload-placement-orchestrator (beslissingsregels kosten/latentie), test op een niet-kritiek model.
  - **M3**: Uitbreiding naar een kritiek model (ontwikkelaarsassistent), meting van de gerealiseerde besparingen en de latentie.
- **Succescriteria**: 30-40% reductie van de inferentiekosten op de geteste scope; latentie behouden < 200ms; beschikbaarheid > 99,9%.
- **Risico's**: Operationele complexiteit van de hybride → mitigatie door automatisering van de orchestratie; Risico op onderbenutting van de bare-metal → mitigatie door voorspelbare workloads (batch) op bare-metal, burst op cloud.

## 🏢 Praktijkprojecten opgeschaald

### Railway: Bare-Metal Cloud op schaal met 48 medewerkers
- **Categorie**: Rationalisatie & vereenvoudiging van het IT-landschap
- **Context & initiële blokkade**: Een performant en kostenefficiënt PaaS leveren aan 5 miljoen gebruikers zonder de exponentiële kosten van pure public cloud.
- **Architectuur & uitrol**: Hybride infrastructuur (eigen bare-metal racks aangevuld met gehuurde cloudcapaciteit), custom orchestrator die workloadplaatsing bepaalt op basis van kosten en latentie. Lean team van 48 medewerkers.
- **Cijfermatige impact & resultaten**: Infrastructuurkosten met meerdere factoren verlaagd ten opzichte van pure cloud; capaciteit om 5M gebruikers te bedienen met een gereduceerd team; bewijs dat bare-metal relevant blijft voor voorspelbare workloads.
- **Publieke referentie**: [The Pragmatic Engineer - Building a bare-metal cloud provider with 48 people](https://newsletter.pragmaticengineer.com/p/building-a-bare-metal-cloud-provider)

### Netflix: Unified inference-platform op 1M RPS
- **Categorie**: Schaalbare architectuur & software-engineering
- **Context & initiële blokkade**: Van in-process JVM-uitvoering naar een geëxternaliseerde inferentiedienst die klassieke ML, deep learning en LLM op zeer grote schaal ondersteunt.
- **Architectuur & uitrol**: Triton Inference Server + Open Inference Protocol, ontkoppelde out-of-process architectuur, volledige workflow (contextverzameling, feature-encoding, inferentie, post-processing). ~1 miljoen requests/seconde, honderden modeltypen.
- **Cijfermatige impact & resultaten**: Latentie geoptimaliseerd voor realtime (content ranking, fraudedetectie); lineaire schaalbaarheid; governance van versiebeheerde modellen (enkel artifact).
- **Publieke referentie**: [Netflix Tech Blog - Inference in Netflix's Model Serving](https://netflixtechblog.com/inference-in-netflixs-model-serving-from-classical-ml-to-llms-28ba6b9b08f1)

### Neo4j GraphAware Hume 3.3: Agentic GraphRAG voor financiële compliance
- **Categorie**: Data & Agentic AI
- **Context & initiële blokkade**: AML/fraude-analisten in staat stellen om ongestructureerde data en complexe grafen te bevragen met traceerbare en regelgevingstechnisch verdedigbare antwoorden.
- **Architectuur & uitrol**: Maestro Deep Read (Agentic GraphRAG), “Bring Your Own Data”-functionaliteit (visuele no-code CSV-integratie), 13 architectuurpatronen voor onderzoeksworkflows. GraphAware Financial Crime Intelligence-oplossing in productie.
- **Cijfermatige impact & resultaten**: Versnelling van financiële onderzoeken; 100% traceerbare antwoorden tot aan de bron (uitlegbaarheid vereist door toezichthouders); democratisering van data-analyse (analisten zelfstandig zonder te wachten op data engineers).
- **Publieke referentie**: [Neo4j Developer Blog - GraphAware Hume 3.3](https://neo4j.com/blog/news/graphaware-hume-3-3/)

### Anthropic: AI-codereview op schaal (PRs verdubbelen elke 45 dagen)
- **Categorie**: Developer Agent & augmented developer
- **Context & initiële blokkade**: Codekwaliteit en -beveiliging waarborgen terwijl het aantal Pull Requests elke 45 dagen verdubbelde dankzij Claude Code, met strikte compliance-eisen.
- **Architectuur & uitrol**: Intelligente automatisering van de triage van wijzigingen die menselijke review vereisen, SWE agents voor codegeneratie, systematische human-in-the-loop. Uitrol op.enterprise-schaal (duizenden ontwikkelaars).
- **Cijfermatige impact & resultaten**: Reverts met twee derde verminderd (-66%); aantal geleverde wijzigingen verzevenvoudigd; kwaliteitsbehoud ondanks de explosie van AI-gegenereerde code.
- **Publieke referentie**: [Claude Developer Blog - Our PRs doubled every 45 days](https://claude.dev/blog/our-prs-doubled-every-45-days/)

### Bajaj General Insurance: Sub-seconde observability op 15 TB logs
- **Categorie**: AI & bancaire métiers (verzekering/finance) - Observability
- **Context & initiële blokkade**: 40-60 seconden latentie voor logzoekopdrachten op zelfbeheerde PostgreSQL/Redis, SPOF op de custom correlatie-API, hoge MTTR tijdens incidenten.
- **Architectuur & uitrol**: Migratie naar Amazon OpenSearch Service met multi-tier architectuur (hot/warm/cold), automatische tiered storage, ECS voor microservices. 15 TB data, latentie < 1 seconde.
- **Cijfermatige impact & resultaten**: Drastische MTTR-reductie; kostenoptimalisatie via tiering; eliminatie van de SPOF; verbeterde realtime anomaliedetectie (fraude, incidenten).
- **Publieke referentie**: [AWS Architecture Blog - Bajaj General Insurance OpenSearch](https://aws.amazon.com/blogs/architecture/how-bajaj-general-insurance-achieved-sub-second-log-search-with-amazon-opensearch-service/)

---

**💬 Vraag om het gesprek te starten:** Nu autonome agents (SWE agents) in sommige teams meer code produceren dan mensen, hoe structureer je bij BNP Paribas de governance zodat velocity niet ten koste gaat van technische schuld en beveiliging — en welke rol speelt de enterprise architect in deze nieuwe “mens-machine”-equatie?
