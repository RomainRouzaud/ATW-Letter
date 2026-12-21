# 🚀 Omgaan met de explosie van AI-code, soevereiniteit van LLM's en operationele veerkracht

Als architecten binnen een grote Europese bankengroep staan we deze week voor een dubbele uitdaging. Aan de ene kant dwingt de naderende inwerkingtreding van de **DORA**-regelgeving ons tot absolute operationele veerkracht en perfecte beheersing van onze datastromen. Aan de andere kant schudt de opkomst van generatieve AI ons engineering- en governance-model op zijn grondvesten. Deze week richt mijn waakzaamheid zich op de dynamiek van AI in productie, de groeicrisis in onze code-leveringscycli en nieuwe infrastructuuraanpakken om onze soevereiniteit en veerkracht te waarborgen.

## 1. 🔄 Rationalisatie & Vereenvoudiging van het IS

Als financiële instelling blijft de robuustheid van onze fundamenten onze ononderhandelbare prioriteit.

*   **Observeerbaarheid en dynamische topologieën:** Netflix legde uit hoe zij hun serviceafhankelijkheden op grote schaal in realtime in kaart brengen door **eBPF**- en Kafka-stromen te combineren ([Building Service Topology at Scale](https://netflixtechblog.com/building-service-topology-at-scale-architecture-challenges-and-lessons-learned-f4b792f3f0d8?source=rss----2615bd06b42e---4)). Hun belangrijkste les is het beheersen van *reactive backpressure* om te voorkomen dat observeerbaarheidssystemen instorten tijdens grote incidenten.
*   **Privacy by Design (Zero Trust):** Cloudflare heeft `pvcli` open-source gemaakt ([We’re open-sourcing our privacy proxy CLI](https://blog.cloudflare.com/open-sourcing-our-privacy-proxy-cli/)), een tool die de adoptie van **Oblivious HTTP (OHTTP)** vergemakkelijkt. Dit protocol ontkoppelt de gebruikersidentiteit (IP) van de applicatieverzoeken via een vertrouwde derde partij. Een toekomstgerichte technologie voor onze architecturen voor geanonimiseerde transacties of hoogst vertrouwelijke telemetrie.
*   **Multi-Region Veerkracht:** AWS biedt een streng handleiding voor actieve-actieve hoge beschikbaarheid van onze infrastructuurimplementaties ([Building multi-Region resiliency for AWS CloudFormation custom resource deployment](https://aws.amazon.com/blogs/architecture/building-multi-Region-resiliency-for-AWS-CloudFormation-custom-resource-deployment/)). Door gebruik te maken van gedistribueerde vergrendelingen via DynamoDB Global Tables, beveiligen zij multi-region infrastructuurimplementaties tegen destructieve gelijktijdige uitvoeringen.

## 2. 🏗️ Schaalbare Architectuur & Software Engineering

Geconfronteerd met de volatiliteit van AI-modellen en -API's stelt InfoQ een onmisbaar evolutionair architectuurpatroon voor: de **AI Gateway** ([An Evolutionary Architecture Pattern for Managing AI’s Pace of Change](https://www.infoq.com/articles/evolutionary-architecture-pattern/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=Architecture)). Deze component fungeert als een abstractie- en ontkoppelingslaag. Het centraliseert beveiligingsmaatregelen (*guardrails*), semantische routing, auditabiliteit van verzoeken en identiteitsbeheer van agents zonder de bedrijfsapplicaties te beïnvloeden.

## 3. 🧠 Data & Agentic AI

Het tijdperk van POC's (Proof of Concepts) met externe API's is voorbij. Voor een grote financiële groep vereisen kwesties als datasoevereniteit, regelgevingsconformiteit en kostenbeheersing een overgang naar end-to-end beheerste architecturen.

*   **Souveraine hosting op schaal:** De ervaringen van Netflix met het interne hosten van hun LLM's ([In-House LLM Serving at Netflix](https://netflixtechblog.com/in-house-llm-serving-at-netflix-a5a8e799ea2c?source=rss----2615bd06b42e---4)) zijn goud waard. Door gebruik te maken van de vLLM-architectuur en Triton Inference Server tonen zij aan dat het mogelijk is om modelartefacten fijnmazig te ontkoppelen van de service-infrastructuur. Voor onze banken bewijst dit dat het hosten van onze eigen modellen (open of gespecialiseerd) op onze private clouds of hybride omgevingen niet alleen een veiligheidseis is, maar ook technisch en economisch haalbaar.

*   **De orchestratiebelasting en "Human-in-the-Loop":** Bij het ontwerpen van complexe agentsystemen introduceert Martin Fowler een sleutelconcept: *"The Orchestrator's Tax"* ([The Orchestrator's Tax](https://martinfowler.com/articles/orchestrator-tax.html)). Het gebruik van subagenten dient niet alleen om taken parallel uit te voeren, maar vooral om de contextvenster (*context window*) van de hoofd-orchestrator te beschermen. Een slechte delegatie belast het centrale model, vermindert de relevantie en doet de transactiekosten (tokens) exploderen. Om deze agenten in onze gereguleerde processen te integreren, toont de event-driven en serverless architectuur van AWS ([Building a serverless AI assistant at Pelago](https://aws.amazon.com/blogs/architecture/building-a-serverless-ai-assistant-at-pelago-concept-to-care-in-two-weeks/)) hoe een verplichte menselijke controle (*Human-in-the-Loop*) asynchroon kan worden ingebouwd, waardoor conformiteit wordt gegarandeerd zonder de gebruikerservaring te blokkeren.

## 4. 💻 Agent Ontwikkelaar & Versterkte Ontwikkelaar

Als generatieve AI belooft de productiviteit van onze ontwikkelaars exponentieel te vergroten, verplaatst het de knelpunten op kritieke wijze binnen onze **Software Development Life Cycle (SDLC)**.

```
[Voor AI]  Ontwikkeling (Langzaam) ──> Code Review (Snel) ──> Implementatie
[Met AI]   Ontwikkeling (Ultra-Snel) ──> CODE REVIEW (KNELPUNT) ──> Implementatie
```

*   **De echte kosten van "Ja" zijn veranderd:** Zoals GitHub Engineering treffend uitlegt ([The cost of saying yes has changed](https://github.blog/engineering/the-cost-of-saying-yes-has-changed/)), kost het genereren van de eerste versie van code niets meer. De werkelijke kosten liggen nu in langetermijnonderhoud, compliance, beveiliging en technische schuld (*Total Cost of Ownership*). De governance van projectscope moet evolueren: in plaats van te debatteren over technische haalbaarheid, moeten we oordelen over de verantwoordelijkheid en het vermogen van de mens om gegenereerde code te onderhouden.
*   **Het knelpunt van Pull Requests:** Gergely Orosz slaat alarm ([The Pulse: concern about massive increase in code review load](https://blog.pragmaticengineer.com/the-pulse-new-trend-concern-about-massive-increase-in-code-review-load/)): de massale adoptie van code-assistenten leidt tot een explosie van te beoordelen code. Senior ontwikkelaars brengen hun dagen door met het reviewen van enorme PR’s, met risico op cognitieve vermoeidheid en blind goedkeuren (*rubber-stamping*). Bedrijven als Uber en Cloudflare zetten actief AI-tools in om de risico’s van PR’s vooraf te analyseren. Let echter op de perverse effecten van slechte AI-tools. GitHub deelt zijn lessen over het verbeteren van zijn eigen code-review-agent ([Better tools made Copilot code review worse](https://github.blog/ai-and-ml/github-copilot/better-tools-made-copilot-code-review-worse-heres-how-we-actually-improved-it/)). Door te veel context aan de agent te geven (brede zoekopdracht in de hele repo), degradeerde het gereedschap door eindeloze analyselussen (*browsing loops*). Door de AI te focussen op het gerichte gedrag van een menselijke reviewer (strikte analyse van de *diff*) reduceerden ze de kosten met 20% terwijl de relevantie van opmerkingen aanzienlijk verbeterde.
*   **Modernisering van legacy-architecturen:** AI is niet alleen een fabriek voor nieuwe functionaliteiten, maar ook een hefboom voor modernisering. De casestudy over de herschrijving van de Bun-runtime van Zig naar Rust ([The Pulse: What can we learn from Bun’s rapid Rust rewrite with AI?](https://blog.pragmaticengineer.com/the-pulse-what-can-we-learn-from-buns-rapid-rust-rewrite-with-ai/)) toont aan dat AI de economische vergelijking voor volledige herschrijvingen van complexe systemen radicaal verandert, waardoor het mogelijk wordt om talen met *memory safety* te adopteren tegen kosten die voorheen verboden waren.

## 5. 🏦 AI & Bankwezen

De aanstaande inwerkingtreding van de **DORA**-regelgeving dwingt ons tot operationele veerkracht en absolute beheersing van onze processen. In deze gereguleerde context worden de soevereiniteit van LLM’s en de compliance van agentsystemen strategische topprioriteiten, die om end-to-end beheerste architecturen en ingebouwde menselijke controles vragen vanaf het ontwerp.

## 🏢 Echte Projecten op Schaal

*   **Netflix**: Interne hosting van LLM’s op grote schaal via vLLM en Triton Inference Server, en dynamische mapping van servicetopologieën met eBPF en Kafka.
*   **GitHub**: Optimalisatie van zijn Copilot code-review-agent door de aan de AI verstrekte context te beperken, wat de kosten met 20% verlaagde terwijl de relevantie verbeterde.
*   **Cloudflare**: Inzet van AI-tools voor voorafgaande risicoanalyse van Pull Requests en open-sourcing van `pvcli` voor privacybeschermingstechnologieën (OHTTP).
*   **AWS**: Serverless-architectuur voor AI-assistent met asynchrone *Human-in-the-Loop* bij Pelago, en multi-regio-resilientie voor CloudFormation-implementaties.
*   **Uber**: Gebruik van AI-tools voor voorafgaande risicoanalyse van PR’s in reactie op de explosieve groei van gegenereerde code.

## 🚀 Pilotprojecten om binnen 3 maanden te starten

Om deze inzichten om te zetten in concrete waarde voor onze bankengroep, presenteren we hier 4 voorstellen voor snel uitvoerbare pilotprojecten:

### Project 1: De Soevereine Enterprise AI Gateway
- **Doelstelling**: Valideren of het mogelijk is om het gebruik van LLM's (extern en intern) te centraliseren, te auditeren en te beveiligen via een enkele gateway **zonder kritieke latentie toe te voegen (> 50ms)**.
- **Teamomvang**: ~10 personen (1 Enterprise Architect, 1 SecOps-expert, 2 DevOps-engineers, 3 Backend-ontwikkelaars, 1 Data Engineer, 1 Product Owner, 1 QA).
- **Duur & mijlpalen**: Maand 1: Technische keuze en basis semantische routing; Maand 2: Maskeren van gevoelige gegevens en audit trail; Maand 3: Integratie met 2 pilotapplicaties en belastingstests.
- **Succescriteria**: 100 % van de PII-datalekken (Persoonlijk Identificeerbare Informatie) vooraf geblokkeerd; Extra latentie < 40ms.
- **Risico’s**: Latentie-overbelasting door semantische verwerking. *Mitigatie:* Ultra-lichte lokale filtermodellen op de gateway.

### Project 2: AI-Assisted Code Guard – Automatisering van Code Reviews
- **Doelstelling**: De werkdruk van code reviews verminderen door een AI-agent te integreren die zich richt op compliance met bankveiligheidsnormen en Clean Code op de *diff*.
- **Teamomvang**: ~10 personen (1 Lead Developer, 1 Software Architect, 4 Senior Ontwikkelaars, 1 AppSec-engineer, 1 DevOps-engineer, 1 PO, 1 QA).
- **Duur & mijlpalen**: Maand 1: Definiëren van kritische coderingsregels en configuratie van de agent; Maand 2: Integratie in Git-platform voor automatische opmerkingen; Maand 3: Uitrol bij 3 pilotteams en afstemming van prompts.
- **Succescriteria**: Gemiddelde validatietijd van PR’s met 30 % verkort; Relevantiepercentage van AI-opmerkingen > 80 %.
- **Risico’s**: Afwijzing door ontwikkelaars bij vals-positieven. *Mitigatie:* Strikte scope van feitengebaseerde regels bij de start.

### Project 3: Dynamische Zero-Trust Cartografie via eBPF
- **Doelstelling**: Real-time inzicht verkrijgen in microservice-topologieën en niet-geautoriseerde datastromen identificeren **zonder applicatiecode aan te passen**.
- **Teamomvang**: ~10 personen (1 Infrastructuur-/Netwerkarchitect, 3 Platform-/Kubernetes-engineers, 2 SecOps-specialisten, 2 SRE’s, 1 Backend-ontwikkelaar, 1 PO).
- **Duur & mijlpalen**: Maand 1: Implementatie van eBPF-agenten op non-productiecluster; Maand 2: Verzamelen van datastromen en creëren van dynamische topologie; Maand 3: Simulatie van incidenten en validatie van automatische tegenmaatregelen.
- **Succescriteria**: Automatische detectie van 100 % van de inter-servicecommunicatie; CPU-overhead < 1,5 %.
- **Risico’s**: Weerstand van beveiligingsteams tegen kernel-tools. *Mitigatie:* eBPF-garanties in read-only modus en vroege betrokkenheid van beveiligingsteams.

### Project 4: Modernisering van een Legacy Microservice naar een Veilige Versie
- **Doelstelling**: Evalueren in hoeverre AI de migratie van een kritische legacy-component naar een moderne taal (Rust/Java 21) met verbeterde geheugenbeveiliging kan versnellen.
- **Teamomvang**: ~10 personen (1 Applicatiearchitect, 4 Ontwikkelaars, 2 QA-engineers, 1 DevOps, 1 Beveiligingsexpert, 1 PO).
- **Duur & mijlpalen**: Maand 1: Isolatie van de component en opzet van geautomatiseerde testharness; Maand 2: AI-ondersteunde herschrijving; Maand 3: Differentiële tests en deployen in "Shadow"-modus.
- **Succescriteria**: 100 % dekking van non-regressietests; Minimaal 40 % reductie in CPU/geheugengebruik; Migratietijd gehalveerd.
- **Risico’s**: Subtiele logische bugs geïntroduceerd door AI. *Mitigatie:* End-to-end tests parallel uitvoeren op oud en nieuw systeem.

---
**💬 Discussievraag:** Hoe gaat uw organisatie om met de toename van door AI gegenereerde Pull Requests? Heeft u al stappen gezet richting AI-ondersteunde code reviews of de implementatie van AI Gateways?
