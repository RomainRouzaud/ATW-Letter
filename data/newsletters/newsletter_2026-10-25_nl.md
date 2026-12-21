# 🚀 Industriële Beheersing van AI: Governeren van gegenereerde Code en Autonome Agenten

Beste teams, beste collega's,

Deze week draait de technologische waakzaamheid om een onverbiddelijke vaststelling: **het tijdperk van creatieve AI-ontdekkingen maakt plaats voor de eis van industriële, budgettaire en veiligheidsbeheersing.** Nu de kosten van de "eerste diff" dalen door geautomatiseerde codegeneratie, ligt de echte last voor het Informatiesysteem in het beheer van de context, de kritische codebeoordeling en de beheersing van de *TCO (Total Cost of Ownership)* van applicaties.

Met de opkomst van architecturen voor autonome agenten met **gegradueerde autonomie**, de verschuiving van AI-integratieprotocollen naar **stateless** en de noodzaak van **actieve veerkracht** tegenover het risico op degradatie van Cloud- en LLM-diensten, moet onze architectuurtrajectorie pragmatisme combineren met technische precisie.

Goede lectuur!

---

## 1. 🔄 Rationalisatie & Vereenvoudiging van het IS

De grootste uitdaging bij de modernisering van grote financiële groepen ligt niet in de adoptie van nieuwe technologieën, maar in ons vermogen om operationele modellen en ontvangstinfrastucturen te laten evolueren zonder er "legacy"-reflexen op te plakken.

* **Het vooroordeel van "Legacy op de Cloud" overstijgen**: In zijn artikel [*The digital grass isn’t greener. It isn’t grass.*](https://architectelevator.com/transformation/digital-grass-greener/), waarschuwt Gregor Hohpe tegen de klassieke fout om onze traditionele controlebeperkingen te projecteren op de Cloud en het digitale. Voor banken vereist digitale transformatie dat we de aard van kosten en governance-arbitrages heroverwegen, in plaats van goedkeuringssilo's te hercreëren op moderne architecturen.
* **Actieve veerkracht tegen architectuurafdrijving**: Microsoft Azure benadrukt in [*Your architecture diagram is not your resilience*](https://azure.microsoft.com/en-us/blog/your-architecture-diagram-is-not-your-resilience/) dat de veerkracht van een IS geen statische, theoretische toestand is die op een schema staat, maar een dynamische eigenschap die continu getest moet worden. Met de integratie van AI-afhankelijkheden (inferentie-API's, RAG-pipelines) moeten systemen zo ontworpen zijn dat ze soepel functioneren, zelfs bij onbeschikbaarheid of hallucinaties van een partner-AI-model.
* **Digitale Soevereiniteit en Bank-Cloud**: AWS formaliseert zijn [*Digital Sovereignty Lens for the Well-Architected Framework*](https://aws.amazon.com/blogs/architecture/announcing-the-aws-digital-sovereignty-well-architected-lens/), gestructureerd rond 5 pijlers: datalocatie, toegangcontroles, bedrijfscontinuïteit, draagbaarheid en auditbaarheid. Een essentieel kader voor onze hybride hosting-arbitrages.
* **FinOps & Efficiëntie op hardware-niveau**: Cloudflare toont in [*Saving another 100TB of RAM with math (and Rust)*](https://blog.cloudflare.com/saving-100-tb-of-ram-with-math/) en [*DNS Cache Memory Optimization*](https://blog.cloudflare.com/dns-cache-memory-optimization-1111/) aan dat een low-level algoritmische herontwerp (consistente hashing, Rust-structuren) honderden terabytes RAM kan besparen. Netflix deelt op zijn beurt [*Stratum Container Right-Sizing*](https://netflixtechblog.medium.com/netflix-stratum-media-processing-automated-container-right-sizing-ddf9aa68a801?source=rss-c3aeaf49d8a4------2), een geautomatiseerd systeem voor dynamische aanpassing van geheugen en CPU om overmatige voorzorgsmaatregelen bij containerformaten tegen te gaan.

## 2. 🏗️ Schaalbare Architectuur & Software Engineering

De proliferatie van door AI gegenereerde code verplaatst de knelpunt in software engineering van *codering* naar *code review* en *contextbeheer*.

* **Het AI Gateway-patroon om LLM-evoluties te ontkoppelen**: InfoQ presenteert in [*An Evolutionary Architecture Pattern for Managing AI’s Pace of Change*](https://www.infoq.com/articles/evolutionary-architecture-pattern/) de centrale rol van AI Gateways. Dit patroon maakt het mogelijk om semantische routing, beveiligingsfiltering en auditabiliteit te centraliseren zonder impact op de bedrijfsapplicatiecomponenten.
* **MCP Stateless: Belangrijke vereenvoudiging van schaalbaarheid**: AWS Architecture analyseert de grote update van [*Model Context Protocol (MCP went stateless)*](https://aws.amazon.com/blogs/architecture/mcp-went-stateless-is-your-aws-mcp-server-deployment-well-architected/). Door sessie-staatbeheer uit het basisprotocol te verwijderen, elimineren agent-architecturen *sticky sessions* en integreren ze nu via eenvoudige horizontale routing-gateways (Round-Robin). Luca Rossi beschrijft ook de beste ontwerpraktijken in [*How to Design a Good MCP Server*](https://refactoring.fm/p/how-to-design-a-good-mcp-server/).
* **Real-time observability en afhankelijkheidsresilientie**: Netflix deelt zijn ervaringen met dynamische service-topologiecartografie via eBPF-stromen en Kafka in [*Building Service Topology at Scale*](https://netflixtechblog.com/building-service-topology-at-scale-architecture-challenges-and-lessons-learned-f4b792f3f0d8?source=rss-c3aeaf49d8a4------2), met nadruk op reactieve backpressure om systemen te beschermen tijdens grote incidenten.

---

## 3. 🧠 Data & Agentic AI

Agentic AI evolueert van een conversationeel gadget naar een autonoom gedistribueerd systeem dat een engineeringrigor vereist die gelijkstaat aan die van transactiesystemen.

* **De "Orchestrator Tax" en het ontkoppelen van context**: In [*The Orchestrator's Tax*](https://martinfowler.com/articles/orchestrator-tax.html) benadrukt Martin Fowler dat het hoofdvoordeel van een multi-agent-architectuur niet alleen parallelle uitvoering is, maar ook de bescherming van het contextvenster (*context window*) van de hoofd-orchestrator tegen cognitieve overbelasting.
* **Vertrouwen en Gefaseerde Autonomie**: AWS Architecture formaliseert het framework [*Closing the AI agent trust gap with graduated autonomy*](https://aws.amazon.com/blogs/architecture/closing-the-ai-agent-trust-gap-with-graduated-autonomy/). In plaats van binaire toegang (alles of niets) voor autonome agenten, wijst het systeem dynamische permissies toe op basis van hun gemeten betrouwbaarheidsniveau en de omkeerbaarheid van hun acties.
* **Agent-First Platforms en Identiteitsbeheer**: Microsoft introduceert het concept van *Agent-First* platforms in [*Designing agent-first platforms*](https://azure.microsoft.com/en-us/blog/designing-agent-first-platforms-what-changes-when-agents-do-the-work/), gebaseerd op Entra Agent ID om agenten een eigen, verifieerbare en auditeerbare identiteit te geven in bedrijfslogs.
* **AI koppelen aan determinisme en context**: Neo4j demonstreert in [*What is contextual retrieval?*](https://neo4j.com/blog/agentic-ai/contextual-retrieval/) de meerwaarde van kennisgraphen (GraphRAG) voor het voeden van het langetermijngeheugen en de beslissings traceerbaarheid van agenten.
* **Industrialisatie van evaluatie (LLM-as-a-Judge)**: Netflix beschrijft zijn complete framework voor continue evaluatie in [*The Lifecycle of LLM-as-a-Judge*](https://netflixtechblog.medium.com/the-lifecycle-of-llm-as-a-judge-building-aligning-and-monitoring-at-scale-c95bd8283508?source=rss-c3aeaf49d8a4------2), met nadruk op de menselijke feedbacklus (*Human-in-the-Loop*) om stille afdrijving van de beoordelingsmodellen te voorkomen.

## 4. 💻 Agent Ontwikkelaar & Versterkte Ontwikkelaar

De kosten van code-review in het tijdperk van LLM’s verplaatst de waarde van engineering naar het beheersen van context en de kwaliteit van de review.

* **De kosten van code-review in het tijdperk van LLM’s**: GitHub Engineering analyseert de verschuiving van engineeringkosten in [*The cost of saying yes has changed*](https://github.blog/engineering/the-cost-of-saying-yes-has-changed/) en [*Better tools made Copilot code review worse*](https://github.blog/ai-and-ml/github-copilot/better-tools-made-copilot-code-review-worse-heres-how-we-actually-improved-it/). Nu het schrijven van een eerste versie vrijwel niets meer kost, blijft de echte menselijke afweging de langetermijnkosten van eigendom (veiligheid, compliance, onderhoud). GitHub heeft bijvoorbeeld zijn automatische reviewkosten met 20% verlaagd door onnodige contextaccumulatie te beperken, om zo de gerichte focus van een menselijke reviewer na te bootsen.

---

## 5. 🏦 AI & Bankwezen

In een sterk gereguleerde sector moet probabilistische AI strikt worden omkaderd door deterministische en auditeerbare mechanismen.

* **AI koppelen aan deterministische systemen**: Capital One benadrukt in [*Beyond the hallucination: Why AI needs deterministic math*](https://medium.com/capital-one-tech/beyond-the-hallucination-why-ai-needs-deterministic-math-aa9c448479ab?source=rss----3db3a67cb648---4) dat probabilistische AI nooit rechtstreeks financiële berekeningen mag uitvoeren. Een goede architectuur omringt de LLM met *deterministische wrappers* die voldoen aan regelgevende eisen (BCBS 239, AVG) en de traceerbaarheid van beslissingen waarborgen.

---

## 📊 De Technische Infographic van de Week

![Running Apache Spark Jobs on IBM watsonx.data](https://cdn-images-1.medium.com/max/1024/1*iEnJfBaAgT9D6-V7aF5WxQ.png)
*Bron: [IBM Data & watsonx — Running Apache Spark Jobs on IBM watsonx.data](https://medium.com/ibm-data-ai/running-apache-spark-jobs-on-ibm-watsonx-data-1467f3b7b1f0?source=rss----59d66ec33f83---4)*

### Decryptage voor Bankarchitectuur:

De hierboven getoonde architectuur illustreert de modernisering van grootschalige dataverwerking op het platform **IBM watsonx.data**, een patroon dat bijzonder geschikt is voor de eisen van de banksector.

1. **Ontkoppeling API REST & Asynchrone Ingestie**: In tegenstelling tot legacy-benaderingen gebaseerd op `spark-submit` met directe toegang tot de rekenknooppunten, verloopt de toegang hier via een **IAM-token-beveiligde REST API**. Dit maakt het mogelijk om analytische batches te orkestreren vanaf onze bedrijfsplanners (bijv. Control-M of Airflow) zonder de uitvoeringsinfrastructuur bloot te stellen.
2. **Lakehouse-Architectuur & Open Formaat (Apache Iceberg)**: PySpark-jobs voeren transformaties uit en laden gestructureerde data rechtstreeks op in **Cloud Object Storage (COS)** in het **Apache Iceberg**-formaat. Voor onze groep biedt dit patroon volledige interoperabiliteit tussen analytische engines (Presto, Spark, Db2) zonder fysieke dataduplicatie, wat direct aansluit bij onze FinOps-doelstellingen.
3. **Veiligheid, Auditeerbaarheid & Traceerbaarheid**: De native integratie van IAM-toegangcontrole op elk niveau (job-indiening, toegang tot de Python-code-bucket, schrijven naar de doeltabel) zorgt voor traceerbaarheid die voldoet aan regelgevende eisen (BCBS 239 en AVG), essentieel bij audits van onze regelgevende pipelines.

## 🗺️ De Strategische Kaart (Wardley Map) van de Week

![Wardley Map - A good enough map](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEis7Jrf_1Hy_mo_wV3aRbkan8-1IbQI1YhzuyWJt4soGNWFQvA6tL1tV5QKk_-A0iRR1HcyEzpGqZkHGU0AGpn390Y5hR2DB20-nwrbNfEqrmrK5rrjLjdeofZfCzs6CHyrXVSaH8lFMT9UdSkLM7DfCbt2zDrIXqkLFadV4Xg6H4sTn-StJzlWKQ/w400-h281/graph.png)
*Bron: [Simon Wardley (Gardeviance) — A good enough map](https://blog.gardeviance.org/2024/02/a-good-enough-map.html)*

### Strategische Architectuuranalyse:

Het toepassen van Simon Wardley’s cartografiemethode op onze Cloud- en AI-infrastructuren onthult belangrijke industriële verschuivingen:

1. **Commoditisering van infrastructuur- en rekencomponenten**: De horizontale as (van *Genesis* naar *Commodity*) bevestigt dat inferentieberekeningen, objectopslag en containeruitvoering tegenwoordig publieke nutsvoorzieningen (*Commodities*) zijn. Het proberen om maatwerk hostingplatforms te bouwen in plaats van gebruik te maken van beheerde cloudservices (op GCP, AWS of IBM Cloud) creëert een schadelijke organisatorische inertie.
2. **Verschuiving van waarde naar bedrijfsdata en context**: Terwijl basistaalmodellen (LLM) snel evolueren naar standaardproducten/commodities (gestimuleerd door de opkomst van *open-weight*-modellen), stijgt de echte differentiërende waarde voor de bank omhoog langs de verticale waardeketen. De waarde ligt nu in onze **kennisgraphen (GraphRAG)**, onze **semantische referentiekaders** en ons vermogen om de applicatiecontext veilig te stellen.
3. **Organisatorische inertie en architectuurrespons**: De kaart benadrukt de inertie die wordt veroorzaakt door traditionele goedkeuringsprocessen wanneer deze worden toegepast op componenten die richting commoditisering bewegen. Het implementeren van **agnostische gateways (AI Gateways)** en het aannemen van **stateless standaarden (zoals MCP)** vormt de strategische hefboom om onze ontwikkelteams te ontlasten, terwijl de bedrijfscontrolebarrière behouden blijft.

---

## 🏢 Echte Schaalbare Projecten

* **Netflix — Geautomatiseerde Right-Sizing van Containers**: Het [*Stratum*](https://netflixtechblog.medium.com/netflix-stratum-media-processing-automated-container-right-sizing-ddf9aa68a801?source=rss-c3aeaf49d8a4------2)-systeem past CPU en geheugen dynamisch aan, om overmatige voorzorgsmaatregelen op schaal van duizenden services tegen te gaan.
* **Cloudflare — Geheugenoptimalisatie op laag niveau**: Dankzij [*wiskundige optimalisatie en Rust*](https://blog.cloudflare.com/saving-100-tb-of-ram-with-math/) bespaart Cloudflare 100 To RAM op zijn wereldwijde DNS-infrastructuur.
* **GitHub — IA-gestuurde Code Review op Schaal**: Door contextaccumulatie te beperken, heeft GitHub de kosten van geautomatiseerde reviews met 20% verlaagd via [*Copilot*](https://github.blog/ai-and-ml/github-copilot/better-tools-made-copilot-code-review-worse-heres-how-we-actually-improved-it/), wat aantoont dat gerichte focus menselijke expertise beter nabootst.
* **Netflix — Echtetijd Service Topologie**: Via [*eBPF en Kafka*](https://netflixtechblog.com/building-service-topology-at-scale-architecture-challenges-and-lessons-learned-f4b792f3f0d8?source=rss-c3aeaf49d8a4------2) cartografeert Netflix dynamisch zijn afhankelijkheden met reactieve tegenkracht voor veerkracht.

## 🚀 Pilotprojecten om binnen 3 maanden op te starten

Om deze monitoring om te zetten in operationele waarde, volgen hier 4 voorstellen voor pilotprojecten (*PoC / MVP*) die direct aansluiten bij onze strategische prioriteiten:

### Project 1: Implementatie van een AI-Gateway & MCP Stateless
- **Doelstelling**: Valideren of een gecentraliseerde gateway in staat is semantische routingsregels, kostenbeheer en beveiligingscontroles toe te passen op stateless MCP-toolservers zonder latentieverlies (<15 ms overhead).
- **Teamomvang**: 1 Solution Architect, 2 DevOps/Cloud Engineers, 3 Backend Developers (Go/Java), 2 Security Engineers, 1 Data Engineer, 1 Tech Lead (~10 personen).
- **Duur & Mijlpalen**:
  - *M1*: Implementatie van de AI-Gateway in een sandboxomgeving en uitrol van het MCP Stateless-protocol voor 2 interne services.
  - *M2*: Integratie van dynamische routing (intern open-weight model vs. externe beheerde API) en implementatie van beveiligingsgaranties.
  - *M3*: Benchmarking onder belasting (1000 verzoeken/sec) en rapportage van FinOps-metrics.
- **Succescriteria**: 100% van de verzoeken geaudit met eigen identiteit; 25% kostenreductie voor tokens via intelligente routing; extra responstijd < 15 ms.
- **Risico’s**: Latentie bij semantische routing ➔ Gebruik ultra-lichte ambassadeursmodellen (bv. Small Language Models / MoE) op edge-proxyniveau.

### Project 2: Framework voor Gefaseerde Autonomie van IT-Support Agents
- **Doelstelling**: Testen van een dynamisch autorisatiemodel (*Graduated Autonomy*), waarbij een AI-agent remediëring uitvoert op het IT-systeem op basis van vertrouwensscore en omkeerbaarheid van acties.
- **Teamomvang**: 1 Security/IAM Architect, 2 Python/AI Developers, 2 SRE Engineers, 1 Tech Lead, 2 IT Operations Domeinexperts, 1 Product Owner, 1 UX Designer (~10 personen).
- **Duur & Mijlpalen**:
  - *M1*: Modelleren van Cedar/IAM-toegangsbeleid en definitie van de omkeerbaarheidsmatrix voor IT-acties.
  - *M2*: Ontwikkeling van de infrastructuuragent gekoppeld aan Bedrock AgentCore / Azure Foundry en integratie van menselijke goedkeuring (*HITL*).
  - *M3*: Beperkte productie-implementatie voor accountresetbeheer en diagnose van kleine incidenten.
- **Succescriteria**: Geen onbevoegde destructieve acties uitgevoerd; 40% reductie van de gemiddelde oplostijd (MTTR) binnen het pilotbereik; 100% audit-traceerbaarheid.
- **Risico’s**: Ongecontroleerde privilege-escalatie ➔ Strikte isolatie van het beleidscontroleproces buiten de uitvoeringstijd van de agent (*out-of-process Policy Engine*).

### Project 3: FinOps-Rationalisatie via Geautomatiseerd Right-Sizing van Containers
- **Doelstelling**: Implementeren van een mechanismen voor automatische aanpassing van CPU/geheugenresources (*Container Right-Sizing*), geïnspireerd op Netflix’ Stratum-model, in onze Kubernetes-clusters (AKS/EKS).
- **Teamomvang**: 1 Cloud Architect, 3 FinOps/Platform Engineers, 2 Kubernetes Developers, 1 Performance Expert, 1 Tech Lead, 1 Product Owner (~9 personen).
- **Duur & Mijlpalen**:
  - *M1*: Implementatie van observability-probes en verzameling van echte consumptiemetrics in een niet-kritische applicatienamespace.
  - *M2*: Ontwikkeling van het algoritme voor belastingsprofielanalyse en generatie van geautomatiseerde aanbevelingen voor containerindeling.
  - *M3*: Activering van automatische schaling in staging- en pre-productieomgevingen.
- **Succescriteria**: Minimaal 20% reductie van ongebruikte gereserveerde CPU/geheugenresources; geen OOM (*Out Of Memory*)-incidenten tijdens belastingstests.
- **Risico’s**: Risico op onderprovisionering bij onverwachte piekbelasting ➔ Vaststellen van minimale, onschendbare veiligheidsdrempels (*buffers*) en integratie met KEDA-metrics.

### Project 4: Continue Evaluatie van LLM-Drift via het "LLM-as-a-Judge"-patroon
- **Doelstelling**: Implementeren van een geautomatiseerde evaluatiepipeline voor de kwaliteit van generatieve antwoorden voor een banktoepassing (regelmatige conformiteitsanalyse) met menselijke afstemmingslus.
- **Teamomvang**: 1 Data/AI Architect, 3 Data Scientists / ML Engineers, 2 Backend Developers, 2 Compliance Domeinexperts, 1 Data Governance Manager, 1 PO (~10 personen).
- **Duur & Mijlpalen**:
  - *M1*: Opstellen van de referentiedataset ("Gold Dataset") met het Compliance-team en selectie van het evaluatiemodel.
  - *M2*: Implementatie van de geautomatiseerde evaluatiepipeline en instelling van metrics voor nauwkeurigheid, relevantie en veiligheid.
  - *M3*: Simulatie van gedragsdrift en validatie van het vermogen van het systeem om niet-conforme antwoorden te detecteren en te blokkeren.
- **Succescriteria**: Overeenstemmingspercentage tussen LLM-Judge en menselijke evaluatie > 90%; detectie van hallucinaties in minder dan 2 seconden.
- **Risico’s**: Bias of drift in het evaluatiemodel zelf ➔ Regelmatige blinde audit via willekeurige steekproeven voorgelegd aan domeinexperts.

---
**💬 Discussievraag:** Gezien de explosieve stijging van de kosten door overbelasting van contextvensters, moet u dan kiezen voor strikte beperking van de context die naar een hoofdmodel wordt gestuurd, of massaal investeren in gedistribueerde multi-agent architecturen ondanks de "orchestratietax" die daarmee gepaard gaat?
