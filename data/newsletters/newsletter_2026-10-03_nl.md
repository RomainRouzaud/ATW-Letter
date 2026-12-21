# 🚀 De Architect SI #42: Van Mythisch naar Pragmatisch — Kosten, Orchestratie en Veerkracht Herdenken in het Tijdperk van AI

Beste collega's en vakgenoten, deze week markeert een duidelijke breuk met de naïeve enthousiasme van de eerste generatieve AI-pilots. De industrie betredt een kritieke volwassenheidsfase waarin **rentabiliteit (FinOps AI)**, contextuele soevereiniteit en actieve veerkracht centraal staan. Duidelijke signalen komen van fijnmazige netwerkgeheugenbeheer bij Cloudflare tot multi-agent architecturen, wat aangeeft dat efficiëntiewinst voortaan voortkomt uit de strenge enterprise engineering rondom LLM's.

## 1. 🔄 Rationalisatie & Vereenvoudiging van het SI

De echte budgettaire beperking van de toekomstige cloud zal niet langer alleen in VM-rekentijd worden gemeten, maar in **kosten per token** en de geheugenvoetafdruk van de infrastructuur.

- **De illusie van "gratis code" en de FinOps-valkuil**: AI heeft de kosten van de eerste codeversie drastisch verlaagd, maar zoals [GitHub Engineering](https://github.blog/engineering/the-cost-of-saying-yes-has-changed/) benadrukt, ligt de echte governance nu in de **Total Cost of Ownership (TCO: beveiliging, compliance, onderhoud)**. Tegelijkertijd stellen [Schneider Electric](https://blog.se.com/datacenter/2026/09/08/cost-per-token-ai-data-centers/) en [Microsoft Azure](https://azure.microsoft.com/en-us/blog/the-economics-of-agent-optimization-from-pilots-to-measurable-returns/) **Cost Per Token** voor als de sleutelmetriek voor moderne architecturen. GitHub toont zelfs een FinOps-paradox: te strikt beperken van tokens naar een agent kan duurder uitvallen als deze meerdere verzoeken moet doen om context te herstellen.
- **De kracht van algoritmische efficiëntie**: Om onze cloudinfrastructuur te rationaliseren en de totale kosten te verlagen, blijft low-level optimalisatie uiterst effectief. [Cloudflare](https://blog.cloudflare.com/saving-100-tb-of-ram-with-math/) legt uit hoe een herschrijving in Rust en een herziening van consistente hashalgoritmen hen **100 TB RAM** wereldwijd hebben bespaard. [Netflix](https://netflixtechblog.medium.com/netflix-stratum-media-processing-automated-container-right-sizing-ddf9aa68a801) beschrijft hun *Stratum Resource Tuner*-tool voor het automatisch aanpassen van containerformaten in productie om preventief overdimensioneren door dev-teams tegen te gaan.
- **Paradigmaverschuiving in management**: [Gregor Hohpe (Architect Elevator)](https://architectelevator.com/transformation/digital-grass-greener/) herinnert ons eraan dat het toepassen van traditionele controles en governance op cloud- en digitale omgevingen een fundamentele fout is: de digitale wereld heeft noch dezelfde fysieke beperkingen noch dezelfde koststructuren. Om deze transformatie te sturen, moet de architect technische feiten combineren met strategische verhalen ([Logos × Pathos](https://architectelevator.com/architecture/left-right-brain/)). Tot slot bepleit [Martin Fowler](https://martinfowler.com/bliki/SensibleDefault.html) om af te stappen van starre "best practices" ten gunste van **Sensible Defaults** (verstandige standaardkeuzes), waardoor productteams meer verantwoordelijkheid krijgen.

## 2. 🏗️ Schaalbare Architectuur & Software Engineering

Naarmate codegeneratoren onze repositories overspoelen, is de bottleneck in software engineering verschoven van het schrijven van code naar het **reviewen en beveiligen** ervan.

- **Actieve veerkracht en stoppen met "Slide Architecture"**: In een onverbiddelijk artikel benadrukt [Microsoft Azure](https://azure.microsoft.com/en-us/blog/your-architecture-diagram-is-not-your-resilience/) dat een theoretisch architectuurschema op geen enkele wijze de veerkracht van het informatiesysteem garandeert bij echte storingen of afwijkingen in AI-afhankelijkheden. Op het gebied van hoge beschikbaarheid stelt [AWS Architecture Blog](https://aws.amazon.com/blogs/architecture/building-multi-Region-resiliency-for-AWS-CloudFormation-custom-resource-deployment/) multi-regio isolatiepatronen voor met gedistribueerde vergrendelingen, terwijl [Cloudflare](https://blog.cloudflare.com/post-quantum-dnssec-1111/) al cryptografische risico's voorziet door grootschalige tests uit te voeren met post-kwantum DNSSEC-validatie (ML-DSA-44).
- **Standaardisatie van integratieprotocollen**: De opkomst van AI-gateways ([AI Gateway bij InfoQ](https://www.infoq.com/articles/evolutionary-architecture-pattern/)) blijkt de ideale architectuurnaad te zijn om beveiligingsmaatregelen, semantische routing en compliance toe te passen zonder impact op de applicaties. Tegelijkertijd vereenvoudigt de evolutie van het [Model Context Protocol (MCP) naar een 100% Stateless-modus](https://aws.amazon.com/blogs/architecture/mcp-went-stateless-is-your-aws-mcp-server-deployment-well-architected/) de horizontale routing van agenten op cloudinfrastructuren aanzienlijk.

## 3. 🧠 Data & Agentic AI

Het succes van autonome agentarchitecturen hangt nu af van een strikte beheersing van de aandacht van modellen en de structurering van de onderliggende data.

- **De orchestratiebelasting (The Orchestrator's Tax)**: [Martin Fowler](https://martinfowler.com/articles/orchestrator-tax.html) analyseert de orchestratiekosten in AI-agentensystemen. De echte waarde van subagenten ligt niet alleen in parallelle uitvoering, maar in de **bescherming van het contextvenster (context window)** van het hoofdmodel. Ruisonderdrukking behoudt de aandacht en voorkomt achteruitgang in redenering. [Gergely Orosz (Pragmatic Engineer)](https://newsletter.pragmaticengineer.com/p/openai-software-factory) illustreert dit concept bij OpenAI met autonome agentfabrieken die zelfstandig prestatiedalingen kunnen corrigeren (*Perf Factory*).
- **Data-infrastructuren voor agenten: Verder dan Vector RAG**: Gesiloede data is de voornaamste oorzaak van falen bij autonome agenten ([Martin Fowler](https://martinfowler.com/articles/making-data-ready-for-agentic-ai.html)). Om complexe problemen op te lossen, schakelt de industrie over op **GraphRAG** ([Neo4j](https://neo4j.com/blog/agentic-ai/contextual-retrieval/)) en grafiekvisualisatie ([AWS Neptune & Linkurious](https://aws.amazon.com/blogs/architecture/intuitive-risk-investigation-with-amazon-neptune-and-linkurious-enterprise/)).
- **Vertrouwen en afstemming op schaal**: Om uitvoeringen op schaal te valideren, beschrijft [Netflix Tech Blog](https://netflixtechblog.medium.com/the-lifecycle-of-llm-as-a-judge-building-aligning-and-monitoring-at-scale-c95bd8283508) hun evaluatiepipeline *LLM-as-a-Judge*, waarbij systematisch menselijk toezicht (Human-in-the-Loop) wordt geïntegreerd om afwijkingen in beoordelingsmodellen te voorkomen.

## 4. 💻 Agent Ontwikkelaar & Versterkte Ontwikkelaar

De massale adoptie van AI-assistenten zorgt voor een ongeëvenaarde cognitieve overbelasting bij code-reviews.

- **De bottleneck van Code Reviews**: De massale adoptie van AI-assistenten zorgt voor een ongeëvenaarde cognitieve overbelasting bij code-reviews ([Pragmatic Engineer](https://blog.pragmaticengineer.com/the-pulse-new-trend-concern-about-massive-increase-in-code-review-load/)). [GitHub Engineering](https://github.blog/ai-and-ml/github-copilot/better-tools-made-copilot-code-review-worse-heres-how-we-actually-improved-it/) illustreert een schoolvoorbeeld: als een code-reviewagent te brede toegang tot het IS heeft, daalt de relevantie van de opmerkingen door ophoping van ruis. Door de agent te richten op de strikte *diff* daalden de kosten met 20%, terwijl de kwaliteit van de feedback verbeterde.

## 5. 🏦 AI & Bankwezen

In een sterk gereguleerde sector vereist de implementatie van autonome agenten deterministische garanties en strikte governance.

- **Deterministische financiële berekeningen**: [Capital One Tech](https://medium.com/capital-one-tech/beyond-the-hallucination-why-ai-needs-deterministic-math-aa9c448479ab) toont aan dat LLM’s **deterministische wrappers** moeten integreren om exacte financiële berekeningen (KYC, anti-witwaspraktijken) uit te voeren zonder risico op hallucinaties.
- **Gefaseerde autonomie in een gereguleerde omgeving**: Hoe implementeer je agenten in productie bij een bank? [AWS stelt het concept van *Graduated Autonomy* voor](https://aws.amazon.com/blogs/architecture/closing-the-ai-agent-trust-gap-with-graduated-autonomy/): een framework waarbij de agent dynamisch rechten verwerft of verliest op basis van gemeten betrouwbaarheid, essentieel voor regelgevingsconformiteit.

## 🏢 Echte Schaalbare Projecten

- **OpenAI — Perf Factory**: Fabrieken van autonome agenten die zelfstandig prestatiedalingen in modellen detecteren en corrigeren ([Pragmatic Engineer](https://newsletter.pragmaticengineer.com/p/openai-software-factory)).
- **Netflix — Stratum & LLM-as-a-Judge**: Automatische aanpassing van containers in productie en evaluatiepipeline op schaal met menselijke supervisie ([Stratum](https://netflixtechblog.medium.com/netflix-stratum-media-processing-automated-container-right-sizing-ddf9aa68a801), [LLM-as-a-Judge](https://netflixtechblog.medium.com/the-lifecycle-of-llm-as-a-judge-building-aligning-and-monitoring-at-scale-c95bd8283508)).
- **Cloudflare — Geheugenoptimalisatie en post-kwantumcryptografie**: Besparing van 100 TB RAM via Rust en consistent hashing ([blog](https://blog.cloudflare.com/saving-100-tb-of-ram-with-math/)), DNSSEC-tests voor post-kwantum ([blog](https://blog.cloudflare.com/post-quantum-dnssec-1111/)).
- **GitHub — Versterkte code-review**: Verbetering van Copilot Code Review door focus op strikte diff, met 20 % lagere kosten ([blog](https://github.blog/ai-and-ml/github-copilot/better-tools-made-copilot-code-review-worse-heres-how-we-actually-improved-it/)).

## 🚀 Pilotprojecten om binnen 3 maanden op te starten

### Project 1: FinOps AI Framework & Optimalisatie van Contextvensters
- **Doel** : Valideren of gerichte beheer van het contextvenster (ruisopschoning, dedicated sub-agents) de **tokenkosten met 25 % verlaagt** voor onze interne coding-assistenten zonder de kwaliteit van PRs te verslechteren.
- **Teamomvang** : 1 Enterprise Architect, 1 FinOps Specialist, 1 Lead Dev, 4 Fullstack Developers, 1 Data Analyst, 1 Product Owner, 1 DevSecOps (~10 personen).
- **Duur & Mijlpalen** :
  - **M1** : Baseline-meting van huidige tokenkosten en kwalificatie van ruis in assistent-verzoeken.
  - **M2** : Implementatie van context-splitsingsregels en inzet van gespecialiseerde sub-agents voor zware taken.
  - **M3** : A/B-test gedurende 4 weken, vergelijkende analyse van tokenverbruik en codekwaliteit.
- **Succescriteria** : Totale tokenkosten per goedgekeurde PR dalen met 25 %; Acceptatiegraad van PRs door menselijke reviewers stabiel of gestegen (+10 %).
- **Risico’s** : Te agressief filteren van context kan leiden tot herhalende query-loops. *Mitigatie* : Behoud een verplicht minimaal glijdend historisch venster en pas drempels aan via geautomatiseerde benchmarks.

---

### Project 2: Enterprise AI Gateway & Stateless MCP Protocol
- **Doel** : Aantonen dat een gecentraliseerde AI Gateway die het stateless MCP-protocol ondersteunt, 100 % van de verkeersstromen veilig, realtime audit en slim routeert (*smart routing*) naar interne of open-source modellen.
- **Teamomvang** : 1 Solution Architect, 1 Cloud Tech Lead, 3 Backend Developers (Java/Rust), 2 DevSecOps Engineers, 1 Platform Engineer, 1 Product Owner, 1 Data Security Officer (~10 personen).
- **Duur & Mijlpalen** :
  - **M1** : Inzet van AI Gateway MVP met semantische routing en logging van beveiligingsregels.
  - **M2** : Migratie van 2 interne microservices naar de stateless MCP-standaard.
  - **M3** : Load Testing en dynamische failover naar open-source modellen op AWS/Azure bij piekbelasting.
- **Succescriteria** : p95-latentietijd van de gateway < 15 ms; 100 % van de verzoeken semantisch geaudit zonder PII-lekken; Geen *sticky sessions* op de agent-infrastructuur.
- **Risico’s** : Centraal knelpunt (SPOF). *Mitigatie* : Multi-regio actief-actief deployment op beheerde EKS-clusters met *Circuit Breaker*-beleid.

---
### Project 3: GraphRAG & Deterministische Wrappers voor Compliance (KYC / AML)
- **Doel** : Valideren of een hybride architectuur met een kennisgraafdatabase (GraphRAG) en deterministische berekeningsmodules de **analysetijd van complexe bedrijfsstructuren met 40 % verkort** zonder hallucinaties in financiële ratios.
- **Teamomvang** : 1 Data Architect, 2 Data Engineers, 1 NLP/AI Expert, 2 Backend Developers, 1 KYC Compliance Expert, 1 Product Owner, 1 QA Automation, 1 DevSecOps (~10 personen).
- **Duur & Mijlpalen** :
  - **M1** : Modelleren van de kennisgraaf (Neo4j / Amazon Neptune) op een geanonimiseerd KYC/AML-dataset.
  - **M2** : Implementatie van contextuele RAG-pipeline en ontwikkeling van deterministische wiskundige wrappers voor rekeningaggregatie.
  - **M3** : Vergelijkende acceptatiefase (*Shadow Testing*) tegenover handmatige risicoanalysten.
- **Succescriteria** : Hallucinatiepercentage in wiskundige berekeningen strikt 0 %; Tijdwinst van 40 % bij detectie van *Ultimate Beneficial Owners* (UBO) in complexe structuren.
- **Risico’s** : Synchronisatiecomplexiteit tussen transactiesysteem en graaf. *Mitigatie* : Gebruik van een event-gedreven CDC-pipeline (*Change Data Capture*) via Kafka.

---
### Project 4: Framework voor Gefaseerde Autonomie voor SRE / Ops Agents
- **Doel** : Testen van een *Graduated Autonomy*-kader dat SRE-agents in staat stelt om Niveau 1-herstelacties autonoom uit te voeren op basis van hun terugkerende vertrouwensscore.
- **Teamomvang** : 1 Enterprise Security Architect, 2 IAM/Beveiligingsingenieurs, 2 SRE / Sys Admins, 2 Backend Developers, 1 Product Owner, 1 Risk Manager, 1 Compliance Officer (~10 personen).
- **Duur & Mijlpalen** :
  - **M1** : Definiëren van het vertrouwensbeoordelingsraster voor agents en implementatie van dynamische toegangregels (via AWS Cedar / OPA).
  - **M2** : Inzet van de agent in *Human-in-the-Loop*-modus (alleen aanbevelingen, menselijke validatie vereist).
  - **M3** : Activeren van gedelegeerde autonomie voor laag-critische incidenten (bv. pod-restarts, cache-purges) gebaseerd op betrouwbaarheidsgeschiedenis.
- **Succescriteria** : MTTR (*Mean Time To Remediate*) voor Niveau 1-storingen met 50 % verlaagd; 0 ongeautoriseerde privilege-escalaties.
- **Risico’s** : Risico op *Prompt Injection* om privileges af te dwingen. *Mitigatie* : Strikte scheiding tussen LLM-uitvoeringsengine en beveiligingsbeleid-engine (IAM-beleid wordt buiten het agent-proces geëvalueerd).

Tot volgende week,
**Uw Enterprise Architect**

---
**💬 Discussievraag om het gesprek te stimuleren:**
Nu de industrie verschuift van IA-ontdekking naar strikte industriële integratie, hoe balancert u de vrijheid die u aan autonome agents geeft met de controle over hun contextvenster en berekeningskosten? Heeft u de notie *Cost Per Token* al geformaliseerd in uw architectuurkeuzecriteria?
