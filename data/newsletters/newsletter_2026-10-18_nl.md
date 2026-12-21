# 🚀 Governing Agentic AI, Cloud FinOps & Active SI Resilience

Deze week convergeren de ervaringen uit de techsector en van grote banken naar een onmisbare industriële volwassenheid: het is niet langer het moment voor geïsoleerde experimenten, maar voor het beheersen van complexiteit en kosten. Terwijl agentic AI de softwareproductie herdefinieert, introduceert het een "orkestratiebelasting" en een risico op cognitieve overbelasting van modellen die strikt moeten worden gekaderd door architectuurpatronen. Tegelijkertijd worden materiële soberheid en actieve governance van cloudomgevingen essentieel om de soevereiniteit en financiële duurzaamheid van onze informatiesystemen te waarborgen.

## 1. 🔄 Rationalisatie & Vereenvoudiging van het SI

De klassieke valkuil van grote transformaties is het willen kopiëren van de praktijken van "pure players" in het digitale domein zonder de governance aan te passen aan de regelgevende beperkingen en de technologische erfenis van het bedrijf.

*   **Het "Cloud Native Cargo Cult"-mirage overwinnen:** In zijn blogpost [*The digital grass isn’t greener. It isn’t grass.*](https://architectelevator.com/transformation/digital-grass-greener/) benadrukt Gregor Hohpe dat de digitale wereld niet eenvoudig werkt volgens geoptimaliseerde regels, maar volgens fundamenteel verschillende kostenstructuren en operationele modellen. Voor een bankgroep betekent het vereenvoudigen van het SI niet blindelings de processen van Big Tech kopiëren, maar een moderniseringstraject ontwerpen dat past bij de regelgevende realiteit.
*   **Materiële soberheid en FinOps-efficiëntie:** De teams van Cloudflare tonen in [*Saving another 100TB of RAM with math (and Rust)*](https://blog.cloudflare.com/saving-100-tb-of-ram-with-math/) en [*How we saved 100 terabytes of memory by optimizing 1.1.1.1’s DNS cache*](https://blog.cloudflare.com/dns-cache-memory-optimization-1111/) aan hoe het herzien van cruciale algoritmen (consistent hashing) en het kiezen van veilige talen zoals Rust een enorme geheugenvoetafdruk besparen, terwijl de doorvoersnelheid toeneemt. Netflix beschrijft in [*A Tale of Two Flink Autoscalers*](https://netflixtechblog.com/a-tale-of-two-flink-autoscalers-e9f6a1b1492b?source=rss-c3aeaf49d8a4------2) hoe ze ad-hocoplossingen hebben verlaten ten gunste van ingebouwde autoscaling in Apache Flink om 30.000 datastreaming-taken tegen beheerste kosten te beheren.
*   **Soevereiniteit en Actieve Resilientie:** AWS formaliseert de evaluatie van gereguleerde architecturen met zijn [*AWS Digital Sovereignty Lens*](https://aws.amazon.com/blogs/architecture/announcing-the-aws-digital-sovereignty-well-architected-lens/), onmisbaar voor het kaderen van onze multi-cloud-implementaties. Microsoft Azure benadrukt in [*Your architecture diagram is not your resilience*](https://azure.microsoft.com/en-us/blog/your-architecture-diagram-is-not-your-resilience/) dat resilientie geen statisch schema is, maar een dynamische eigenschap die continu moet worden gevalideerd, met name wanneer verwerkingsketens afhankelijk zijn van externe AI-diensten.

## 2. 🏗️ Schaalbare Architectuur & Software Engineering

De versnelling van codegeneratie door AI verplaatst de knelpunt in software-engineering naar de fasen van arbitrage, integratie en code-review.

*   **Het "AI Gateway"-patroon als architectonische naad:** InfoQ belicht [*An Evolutionary Architecture Pattern for Managing AI’s Pace of Change*](https://www.infoq.com/articles/evolutionary-architecture-pattern/), dat aanbeveelt om afhankelijkheden van LLM's te isoleren achter AI Gateways. Dit patroon maakt het mogelijk om semantische routing, FinOps-quotabeheer en auditabiliteit te centraliseren zonder de onderliggende bedrijfsapplicaties te hoeven herarchitectureren.
*   **Standaardisatie van agentische protocollen:** AWS documenteert de overgang van het Model Context Protocol in [*MCP went stateless*](https://aws.amazon.com/blogs/architecture/mcp-went-stateless-is-your-aws-mcp-server-deployment-well-architected/), waarbij sessie-staatopslag wordt verwijderd om horizontale schaalbaarheid van MCP-servers te vergemakkelijken. Cloudflare opent intussen de deur naar high-performance ontkoppeling met [*Cloudflare Workers Accept Inbound TCP with gRPC*](https://www.infoq.com/news/2026/08/workers-inbound-tcp-grpc/).

## 3. 🧠 Data & Agentic AI

De overgang van eenvoudige LLM-wrappers naar autonome agent-architecturen vereist een diepgaande herziening van de datalaag en de toegangcontrolemechanismen.

*   **De Orchestrator-Taks & Gefaseerde Autonomie:** In [*The Orchestrator's Tax*](https://martinfowler.com/articles/orchestrator-tax.html) legt Martin Fowler uit dat de waarde van sub-agenten voornamelijk ligt in de bescherming van de contextvenster van de orchestrator. Om deze sub-agenten te begeleiden, biedt AWS het framework [*Closing the AI agent trust gap with graduated autonomy*](https://aws.amazon.com/blogs/architecture/closing-the-ai-agent-trust-gap-with-graduated-autonomy/) aan, dat dynamisch de permissies aanpast op basis van het gemeten betrouwbaarheidsniveau van de agenten.
*   **Contextual Retrieval & GraphRAG:** Klassieke vectoriële databases stoten op grenzen bij de analyse van complexe netwerken (fraude, KYC, AML). Neo4j (*[What is contextual retrieval?](https://neo4j.com/blog/agentic-ai/contextual-retrieval/)*)) en AWS (*[Intuitive risk investigation with Amazon Neptune](https://aws.amazon.com/blogs/database/intuitive-risk-investigation-with-amazon-neptune-and-linkurious-enterprise/)*) tonen aan hoe de combinatie van kennisgraphen en RAG (GraphRAG) de traceerbaarheid van AI-agentbeslissingen herstelt.

## 4. 💻 Agent Ontwikkelaar & Versterkte Ontwikkelaar

De versnelling van codegeneratie door AI verplaatst de bottleneck in software-engineering naar de review- en validatiefases.

```
[ Door AI gegenereerde code (Volume ↗) ] ──> [ Bottleneck: Code Reviews ]
                                                 │
                                                 ▼
                  [ AI Gateway / Pattern Facade ] ──> [ Audit & Semantische Veiligheidsmaatregelen ]
```

*   **De bottleneck van code reviews:** GitHub Engineering (*[The cost of saying yes has changed](https://github.blog/engineering/the-cost-of-saying-yes-has-changed/)* en *[Better tools made Copilot code review worse](https://github.blog/ai-and-ml/github-copilot/better-tools-made-copilot-code-review-worse-heres-how-we-actually-improved-it/)*) en The Pragmatic Engineer (*[The Pulse: concern about massive increase in code review load](https://blog.pragmaticengineer.com/the-pulse-new-trend-concern-about-massive-increase-in-code-review-load/)*) analyseren de impact van AI op de DevSecOps-cyclus. Het genereren van code kost niets meer; de kosten zitten nu in eigendom, onderhoud en compliance. Om overbelasting van menselijke reviewers te voorkomen, moet governance steunen op risicoprofielen en een strikte contextafbakening.

## 5. 🏦 AI & Bankwezen

In een sterk gereguleerde sector zoals de onze kan AI geen directe financiële berekeningen uitvoeren zonder controle.

*   **Hybridatie: Probabilistische AI en Deterministische Berekeningen:** Capital One beschrijft in [*Beyond the hallucination: Why AI needs deterministic math*](https://medium.com/capital-one-tech/beyond-the-hallucination-why-ai-needs-deterministic-math-aa9c448479ab) een hybride architectuur die probabilistische modellen inkapselt in deterministische "wrappers" die absolute wiskundige nauwkeurigheid garanderen.

## 📊 De Technische Infographic van de Week

![Multi-region disaster recovery for Amazon API Gateway WebSocket APIs](https://d2908q01vomqb2.cloudfront.net/fc074d501302eb2b93e2554793fcaf50b3bf7291/2026/10/12/ARCHBLOG-1349-1-2.png)

### Architectuuranalyse:
Deze infographic, afkomstig uit het artikel [*Multi-region disaster recovery for Amazon API Gateway WebSocket APIs*](https://aws.amazon.com/blogs/architecture/multi-region-disaster-recovery-for-amazon-api-gateway-websocket-apis/) van AWS Architecture, presenteert een **multi-regio Disaster Recovery (DR)-patroon voor stateful, event-driven APIs (WebSockets)**.

*   **Opgelost architectonisch uitdaging:** In tegenstelling tot stateless REST APIs handhaven WebSocket-verbindingen een persistente sessietoestand. Bij een regionale storing moet de failover niet alleen het verkeer omleiden, maar ook de applicatietoestand herstellen.
*   **Kerncomponenten:**
    1. **Routing & Gezondheidscontrole:** Amazon Route 53 monitort de primaire regio (`us-east-1`) via Canary Health Checks (via EventBridge en CloudWatch).
    2. **Serverless Uitvoeringslaag:** API Gateway WebSocket gekoppeld aan AWS Lambda om de bedrijfslogica te isoleren.
    3. **Datareplicatie:** DynamoDB Global Tables zorgt voor asynchrone multi-regio replicatie met latenties onder de seconde naar de secundaire regio (`us-west-2`).
*   **Les voor onze Bank:** Dit patroon is direct toepasbaar op onze realtime bankplatforms (transactienotificaties, trading, beveiligde berichten) die een RTO/RPO dicht bij nul vereisen, zonder de complexiteit van fysieke infrastructuurbeheer.

## 🗺️ De Strategische Kaart (Wardley Map) van de Week

![Wardley Map - Strategische Positionering van Componenten](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiu57QR02tkbGRD-7d7sxw-sOXmZ6NYJ5jBvbBnzSSUugQx-Asn5OhFI-P3TU0VSd5ldgb4JcnOEvEIe9NzYA99VkgY-hr7MQeSGMX15R82NMdpwou7Jy48E-48MLqnw6IOto2-DQCQ829Ta_XB9igN6KAkyE8TqfPmWYhXBy7S2-nt8ymYxcv83Q/w400-h236/Map02.png)
*Bron: [Simon Wardley (Gardeviance)](https://blog.gardeviance.org/2024/02/a-good-enough-map.html)*

### Strategische Analyse van de Kaart:

1.  **Verticale As (Waardeketen):** Van de zichtbare gebruikersbehoefte aan de top tot de onzichtbare infrastructuurcomponenten onderaan de kaart.
2.  **Horizontale As (Evolutie):** Analyse van de technologische positionering (*Genesis -> Custom-Built -> Product/Dienst -> Commodity/Utility*).
3.  **Lessons & Strategische Bewegingen voor Enterprise AI:**
    *   **Commoditisering van LLMs en Compute:** De inferentie-infrastructuur (GPU’s, vLLM-containers, raw LLM API’s) schuift snel op naar *Commodity/Utility*. Er is geen concurrentievoordeel in het ontwikkelen van een eigen low-level inferentie-engine, behalve in gevallen van extreme soevereiniteit.
    *   **Verschuiving van AI Gateways naar productniveau:** Componenten voor semantische routing, contextcontrole en auditabiliteit verlaten het *Custom-Built*-stadium en worden standaardproducten (bv. Microsoft Foundry, Cloudflare AI Gateway).
    *   **Organisatorische Traagheid:** De echte differentiërende waarde voor de bank ligt nu op het hoogste niveau van de waardeketen: **de kwaliteit van bedrijfsdatamodellen, ontologieën (GraphRAG) en de controlelogica van agentautonomie**. Het op maat ontwikkelen van de low-level orchestratielaag is een verspilling van middelen in het licht van opkomende standaarden.

## 🚀 Pilotprojecten om binnen 3 maanden op te starten

Om deze inzichten te integreren in onze technologische roadmap, volgen hier 3 pragmatische pilotprojecten die dit kwartaal moeten worden opgestart.

### Project 1: AI Gateway & Control Plane FinOps voor LLM-modellen
*   **Doelstelling**: Valideren van de implementatie van een gecentraliseerde AI-gateway om tokenstromen (tokens) naar proprietary en open-source LLM's te intercepten, auditen en reguleren.
*   **Teamomvang**: ~10 personen (1 Lead Architect, 2 DevOps/Platform Engineers, 3 Backend Engineers (Go/Python), 1 FinOps Specialist, 1 SecOps Lead, 1 Product Owner, 1 QA Automation Engineer).
*   **Duur & Mijlpalen**:
    *   *Maand 1:* Implementatie van de routing-proxy (bv. AI Gateway) en interconnectie met Azure OpenAI / AWS Bedrock.
    *   *Maand 2:* Implementatie van realtime budgetplafonds (rate-limiting per applicatie) en PII/DLP-maskering.
    *   *Maand 3:* Testen van dynamische failover (Smart Model Routing naar open-weight modellen) en FinOps-dashboard.
*   **Succescriteria**: 100% van de LLM-verzoeken geaudit zonder PII-lekken; 20% kostenreductie op tokens door intelligente herrouting.
*   **Risico's**: Extra latentie door de proxy (Mitigatie: Edge-hosting van de proxy en semantische caching van terugkerende antwoorden).

### Project 2: Kader voor Gefaseerde Autonomie voor KYC-Compliance Agents
*   **Doelstelling**: Valideren van de "Graduated Autonomy"-architectuur om een AI-agent in staat te stellen KYC-regelmatige controles uit te voeren, met dynamische aanpassing van rechten op basis van het vertrouwensscore.
*   **Teamomvang**: ~10 personen (1 Solution Architect, 2 AI/LLM Engineers, 2 Backend Engineers (Java/Spring), 1 Data Engineer (Graph Databases), 1 Compliance/KYC Business Expert, 1 SecOps, 1 Product Owner, 1 QA Engineer).
*   **Duur & Mijlpalen**:
    *   *Maand 1:* Modelleren van beslissingsregels via een beveiligingsbeleidengine (bv. Cedar) en uitvoerings-sandbox.
    *   *Maand 2:* Integratie van deterministische wrappers voor financiële berekeningen en koppeling met GraphRAG (Amazon Neptune/Neo4j).
    *   *Maand 3:* Implementatie van de Human-in-the-Loop (HITL)-escalatielus en gedragsalignmentsaudit.
*   **Succescriteria**: Geen ongeautoriseerde acties uitgevoerd in volledige autonomie; 35% tijdsreductie bij de verwerking van eenvoudige KYC-dossiers.
*   **Risico's**: Hallucinaties van de agent over regelgevende criteria (Mitigatie: verplichte validatie door strikte deterministische functies vóór elke beslissing).

### Project 3: Contextuele Filter & Veiligheidsmaatregelen voor AI-gesteunde Code Reviews
*   **Doelstelling**: De bottleneck van Pull Requests aanpakken door integratie van een gerichte code-review agent (op de exacte diff) om ruis te elimineren vóór menselijke validatie.
*   **Teamomvang**: ~10 personen (1 Tech Lead / Engineering Architect, 4 Senior Developers (Java/TypeScript), 2 DevOps/CI-CD Engineers, 1 DevSecOps Engineer, 1 Product Owner, 1 Agile Coach).
*   **Duur & Mijlpalen**:
    *   *Maand 1:* Definiëren van contextuele afbakening (scoping op de diff) en verwijderen van woordrijke instructies volgens GitHub Copilot-patronen.
    *   *Maand 2:* Integratie in de CI/CD-pijplijn (GitHub Actions / GitLab CI) met automatische risicoscoring van PR's.
    *   *Maand 3:* Meten van de Developer Experience (DevEx) en analyse van de acceptatiegraad van gegenereerde opmerkingen.
*   **Succescriteria**: 25% reductie in de doorlooptijd van Pull Requests; geen kwaliteitsverlies gedetecteerd tijdens de acceptatiefase.
*   **Risico's**: Blind goedkeuren ("rubber-stamping") door ontwikkelaars (Mitigatie: verplichte expliciete uitleg door de reviewer bij high-risk PR's).

---
**💬 Discussievraag:** Hoe gaat uw organisatie om met de massale toename van AI-gegenereerde code en de complexiteit van multi-agent architecturen, met name de bottleneck in code reviews en de controle over LLM-kosten?
