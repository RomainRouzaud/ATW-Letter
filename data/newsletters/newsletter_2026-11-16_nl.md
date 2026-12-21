# 🚀 Agentische AI, Hybride Cloud & Rationalisatie: De Week die Enterprise Architectuur Herdefinieert

Deze week werd de technologische actualiteit gedomineerd door een ongeëvenaarde versnelling van agentische AI, een herwaardering van softwareontwikkelingskosten dankzij AI, en een diepgaande heroverweging van legacy-architecturen ten gunste van veerkrachtigere en beter beheerde systemen. Van de ervaringen van Netflix met soevereine hosting van LLM's, de vooruitgang van GitHub op het gebied van geautomatiseerde codebeoordeling, tot de rationalisatiestrategieën van MUFG Bank: grote ondernemingen hebben geen keus meer – AI moet geïndustrialiseerd worden, terwijl risico's beheerst blijven.

## 1. 🔄 Rationalisatie & Vereenvoudiging van het IS

### AI als hefboom voor rationalisatie: wanneer "vibe coding" governance ontmoet
Het artikel van Google Cloud over een vermindering van 90% van het flowchart-werk bij MUFG Bank dankzij AI die verankerd is in een bedrijfsontologie, is een schoolvoorbeeld. Door Amazon Neptune (graphen) en Amazon Bedrock (LLM) te combineren, heeft de bank de modellering van haar operationele processen geautomatiseerd, waardoor de ontwikkeltijd van procedures per filiaal is teruggebracht van 11 dagen naar 1 dag.

- **Operationele schuld**: Bankprocessen zijn vaak gefragmenteerd, met honderden handmatige, niet-gestandaardiseerde flowcharts.
- **Governance**: Een gedeelde bedrijfsontologie centraliseert regels en voorkomt divergenties tussen afdelingen.
- **Schaalbaarheid**: Generatieve AI kan processen in realtime genereren, vergelijken en valideren, wat de onderhoudskosten verlaagt.

🔗 [Lees het volledige artikel over AWS Neptune](https://aws.amazon.com/blogs/database/how-mufg-bank-aims-to-cut-flowchart-work-by-up-to-90-with-ontology-grounded-ai-on-amazon-neptune-and-amazon-bedrock/)

### De kosten van "ja" zeggen zijn veranderd: AI herdefinieert scope-governance
GitHub Engineering benadrukt dat AI de kosten voor het genereren van de eerste versie van code drastisch heeft verlaagd. De echte bottleneck is niet langer de ontwikkeling, maar de codebeoordeling en het onderhoud.

- **Shift left**: AI maakt het mogelijk om snel diffs te genereren om haalbaarheid te valideren, maar de echte kosten liggen in eigendom (beveiliging, compliance, onderhoud).
- **Nieuwe KPI's**: Meet de kosten per token, de tijd voor geautomatiseerde beoordeling en het regressiepercentage na implementatie.
- **Risico**: Te snelle codegeneratie kan kwetsbaarheden of technische schuld maskeren.

🔗 [Lees het artikel op GitHub Engineering](https://github.blog/engineering/the-cost-of-saying-yes-has-changed/)

### Hybride cloud en soevereiniteit: Netflix migreert zijn LLM's in-house
Netflix beschrijft zijn overstap naar soevereine hosting van LLM's met Triton Inference Server en vLLM, een architectuur die fijnmazige controle biedt over modelartefacten en front-end servers, kosten verlaagt door betere GPU-bronbeheer, en compliance versterkt voor gevoelige gegevens.

- **AVG / EU AI Act**: Datacontrole is cruciaal.
- **Latentie**: Lokale modellen verminderen afhankelijkheid van externe API's.
- **Kosten**: vLLM optimaliseert inferentie, wat de cloudkosten verlaagt.

🔗 [Lees de ervaringen van Netflix](https://netflixtechblog.com/in-house-llm-serving-at-netflix-a5a8e799ea2c)

## 2. 🏗️ Schaalbare Architectuur & Software Engineering

### De topologie van services op schaal: Netflix mappt afhankelijkheden in realtime
Netflix gebruikt **eBPF** en **Kafka** om een dynamische kaart van serviceafhankelijkheden op te bouwen, met proactief **backpressure**-beheer om verzadiging tijdens incidenten te voorkomen.

- **Observeerbaarheid**: Een geünificeerd overzicht van afhankelijkheden maakt het mogelijk knelpunten te detecteren voordat deze klanten beïnvloeden.
- **Veiligheid (Resilience)**: Reactieve backpressure voorkomt cascades van storingen.
- **Automatisering**: Integreerbaar met diagnostische agents (zoals Netflix's **Pensive AI**).

🔗 [Lees het technische artikel](https://netflixtechblog.com/building-service-topology-at-scale-architecture-challenges-and-lessons-learned-f4b792f3f0d8)

### Observeerbaarheid heruitgevonden: wanneer robots dashboards lezen
Corey Quinn (Last Week in AWS) stelt dat traditionele observeerbaarheidstools (logs, metrics, traces) verouderd zijn: hun belangrijkste consument is niet langer de mens, maar geautomatiseerde agents.

- **OpenTelemetry** moet worden herontworpen voor machines, niet voor mensen.
- **Nieuwe use cases**: Kosten per gebruiker (**FinOps**), automatische anomaliedetectie (monitoring agents), correlatie tussen metrics en AI-beslissingen.

🔗 [Lees het artikel op Last Week in AWS](https://www.lastweekinaws.com/blog/cloudwatch-omni-infinidash-review/)

### Zero Trust voor agents: hoe IA-workloads beveiligen
Microsoft Azure introduceert een **Zero Trust**-architectuur voor AI-agents, met werkbelastingsidentiteiten (**Entra Agent ID**), gedetailleerde observeerbaarheid (traceerbaarheid van beslissingen) en dynamische toegangcontrole (**graduated autonomy**).

- **Naleving DORA / EU AI Act**: Verplichte traceerbaarheid.
- **Dataveiligheid**: Agents mogen geen gevoelige gegevens benaderen zonder controle.
- **Schaalbaarheid**: Een identiteit per agent beperkt de aanvalsoppervlakte.

🔗 [Lees het artikel op Microsoft Azure](https://azure.microsoft.com/en-us/blog/designing-agent-first-platforms-what-changes-when-agents-do-the-work/)

### Nieuwe Git-opslagarchitectuur bij GitHub
GitHub Engineering beschrijft zijn nieuwe Git-opslagarchitectuur, ontworpen om de massale groei van repositories te ondersteunen, met geoptimaliseerde verzoekstromen en betere klantgroei-beheer.

🔗 [Inside GitHub's new Git storage architecture](https://github.blog/engineering/architecture-optimization/inside-githubs-new-git-storage-architecture/)

## 3. 🧠 Data & Agentic AI

### GraphRAG > Traditionele RAG: wanneer kennisgraphen AI revolutioneren
Neo4j legt uit hoe GraphRAG (Retrieval-Augmented Generation gebaseerd op graphen) de nauwkeurigheid van antwoorden verbetert door het geheugen van agenten in drie lagen te structureren: langetermijngeheugen (feiten, beleid), kortetermijngeheugen (sessiegeschiedenis) en redeneringsgeheugen (eerdere beslissingen).

- **AML / KYC**: Detectie van complexe witwasnetwerken.
- **Financieel onderzoek**: Samenvatting van rapporten met semantische context.
- **Klantenondersteuning**: Agenten die relaties tussen klanten en producten begrijpen.

🔗 [Lees het artikel op Neo4j](https://neo4j.com/blog/agentic-ai/contextual-retrieval/)

### Ontologieën en AI: de sleutel om hallucinaties te voorkomen
IBM watsonx.data Intelligence maakt het mogelijk om ruwe data om te zetten in beheerde semantische activa, met metadata-verrijking (Text-to-SQL), integratie met LLM's voor natuurlijke taalkwantums en compliance (AVG, auditbaarheid).

- **Data Mesh**: Een gedeelde ontologie standaardiseert data tussen bedrijfsonderdelen.
- **Kostenreductie**: Minder duplicatie, meer hergebruik.
- **Compliance**: Traceerbaarheid van AI-gebaseerde beslissingen.

🔗 [Lees het artikel over IBM Data & watsonx](https://medium.com/ibm-data-ai/ibm-watsonx-data-intelligence-metadata-enrichment-text-to-sql-bf03eef1451b)

### LLM-as-a-Judge: Netflix industrialiseert geautomatiseerde evaluatie
Netflix gebruikt een tweede LLM om de uitvoeren van een eerste LLM te beoordelen, met menselijke afstemming (Human-in-the-loop), continue monitoring om afwijkingen te voorkomen en schaalbaarheid via geautomatiseerde evaluatie op grote schaal.

- **Kwaliteitscontrole**: Voorkomen van non-conforme antwoorden (AVG, regelgeving).
- **Kostenreductie**: Minder handmatige reviews.
- **Uitlegbaarheid**: Traceerbaarheid van AI-beslissingen.

🔗 [Lees de ervaringsrapportage van Netflix](https://netflixtechblog.medium.com/the-lifecycle-of-llm-as-a-judge-building-aligning-and-monitoring-at-scale-c95bd8283508)

### Feitenchecken op grote schaal: het factualiteitssysteem van Netflix
Netflix presenteert zijn synopsis-factualiteitssysteem om automatisch de waarheidsgetrouwheid van gegenereerde inhoud te evalueren, waarbij meerdere modellen worden gecombineerd om hallucinaties te detecteren en de nauwkeurigheid van informatie te waarborgen.

🔗 [Fact-Checking at Scale (Netflix Tech Blog)](https://netflixtechblog.com/fact-checking-at-scale-building-a-more-accurate-and-efficient-synopsis-factuality-system-d7d85859d808?source=rss-c3aeaf49d8a4------2)

### Betrouwbare storingdiagnose met Pensive AI
Netflix beschrijft Pensive AI, een AI-systeem voor geautomatiseerde en betrouwbare storingdiagnose in productie, dat de oplostijd van kritieke incidenten verkort.

🔗 [Making Failure Diagnosis Reliable with Pensive AI (Netflix Tech Blog)](https://netflixtechblog.com/making-failure-diagnosis-reliable-with-pensive-ai-6b0811a1c015?source=rss-c3aeaf49d8a4------2)

### Patiëntenmatching met AI: Thermo Fisher Scientific op AWS
Thermo Fisher Scientific heeft een AI-gestuurd patiëntenmatchingsysteem op AWS gebouwd, dat aantoont hoe cloudarchitecturen kritische use cases in de gezondheidszorg kunnen ondersteunen.

🔗 [How Thermo Fisher Scientific built AI-powered patient matching on AWS](https://aws.amazon.com/blogs/architecture/how-thermo-fisher-scientific-built-ai-powered-patient-matching-on-aws/)

### Gemini Decisions API: stop met het gebruik van LLM's voor ja/nee-routing
Google presenteert zijn nieuwe Gemini Decisions API, gespecialiseerd in binaire beslissingen, die een efficiënter en goedkoper alternatief biedt dan het gebruik van algemene LLM's voor routing.

🔗 [Stop Using LLMs for Yes/No Routing (Google Cloud)](https://medium.com/google-cloud/stop-using-llms-for-yes-no-routing-meet-googles-new-gemini-decisions-api-8764901b9169?source=rss----e52cf94d98af---4)

### Wanneer agenten de gebruikers worden: in-database intelligentie voor multi-agentsystemen
Google Cloud legt uit waarom multi-agentsystemen intelligente functionaliteit direct in de database en borderless architecturen nodig hebben om efficiënt op grote schaal te functioneren.

🔗 [When agents become the users (Google Cloud)](https://medium.com/google-cloud/when-agents-become-the-users-why-multi-agent-systems-need-in-database-intelligence-and-borderless-aeb14a3eaa6c?source=rss----e52cf94d98af---4)

## 4. 💻 Agent Ontwikkelaar & Versterkte Ontwikkelaar

### GitHub Copilot in productie: hoe Capital One 10.000 ontwikkelaars traint in agentische AI
Capital One heeft een grootschalig AI-acculturatieprogramma gelanceerd voor zijn 60.000 medewerkers, met een dynamisch leerplatform (Tech College), echte technische uitdagingen voor 10.000 ontwikkelaars en automatisering van repetitieve taken om tijd vrij te maken voor architectuur.

- **Opleiding**: Noodzaak om vaardigheden in generatieve AI te ontwikkelen.
- **Productiviteit**: Vermindering van de tijd besteed aan handmatige taken.
- **Governance**: Kostenbeheersing (kosten per token, reviewtijd).

🔗 [Lees het artikel op Capital One Tech](https://medium.com/capital-one-tech/advancing-ai-fluency-at-capital-one-2388f75e0139)

### Geautomatiseerde code-review: GitHub Copilot vs. menselijke reviews
GitHub Engineering legt uit hoe de toevoeging van bredere verkenningstools de relevantie van hun code-review-agent heeft verminderd door context-overload. Voorgestelde oplossingen: heroriënteren van instructies om een menselijke reviewer na te bootsen, ruis verminderen (promptcompressie) en impact meten (20% kostenreductie bij verbeterde kwaliteit).

🔗 [Lees het artikel op GitHub Engineering](https://github.blog/ai-and-ml/github-copilot/better-tools-made-copilot-code-review-worse-heres-how-we-actually-improved-it/)

### Autonome agenten in productie: lessen van Anthropic (Claude Code)
Het team van Claude Code deelt zijn methoden om menselijke code-reviews te optimaliseren bij het volume gegenereerd door agenten, de cognitieve belasting te verminderen terwijl een incidentvrij percentage wordt gehandhaafd, en repetitieve taken te automatiseren.

- **Beveiliging**: Agenten mogen geen kwetsbaarheden introduceren.
- **Compliance**: Traceerbaarheid van AI-gegenereerde wijzigingen.
- **Productiviteit**: 50% vermindering van reviewtijd.

🔗 [Lees het artikel op de Claude Developer Blog](https://claude.dev/blog/solving-code-review-at-anthropic/)

### Agentische IDE's: Cursor, Windsurf, Continue… en governance
De nieuwe IDE's (Cursor, Windsurf, Continue) bieden realtime codegeneratie, integratie met autonome agenten en beheer van sessies en context.

- **Productiviteitswinst**: +400% commits (maar niet per se betere kwaliteit).
- **Technische schuld**: Againstige code, niet gedocumenteerd, niet getest.
- **Nodige governance**: Geautomatiseerde reviews (GitHub Copilot Review), systematische tests (generatieve testagenten), kostenbeheersing.

🔗 [Lees het artikel over GitHub Copilot](https://github.blog/ai-and-ml/github-copilot/how-we-make-ai-coding-more-cost-efficient-without-sacrificing-task-quality/)

### Tests as data: ervoor zorgen dat AI-gegenereerde code doet wat we willen
Martin Fowler onderzoekt hoe tests als data kunnen worden behandeld om automatisch te valideren dat AI-gegenereerde code voldoet aan de functionele specificaties.

🔗 [Tests as data (Martin Fowler)](https://martinfowler.com/articles/tests-as-data.html)

### Modulair regressietestframework op AWS voor grootschalige systemen
AWS presenteert een modulair regressietestframework ontworpen voor complexe gedistribueerde systemen, dat automatische validatie op grote schaal mogelijk maakt.

🔗 [Modular regression testing framework built on AWS](https://aws.amazon.com/blogs/architecture/modular-regression-testing-framework-built-on-aws-for-large-scale-systems/)

## 5. 🏦 AI & Bankwezen

### Retail Banking (Detailhandelbankieren)

#### Conversationele bankagents: Klarna toont de weg
Klarna gebruikt autonoom AI-agents om 24/7 klantvragen te beantwoorden, ondersteuning te automatiseren (klachten, geschillen) en aanbiedingen in realtime te personaliseren.

- **Kostenverlaging**: -30% ondersteuningstickets.
- **Verbeterde klantervaring**: Directe antwoorden.
- **Naleving**: Traceerbaarheid van interacties (AVG).

🔗 [Gebruiksgeval Klarna (bron: The Pragmatic Engineer)](https://newsletter.pragmaticengineer.com/p/how-software-engineering-is-changing)

#### Real-time transactiefraudedetectie
Cloudflare gebruikt Page Shield ML (gebaseerd op Graph Neural Networks) om kwaadaardige scripts te detecteren die traditionele scanners missen en Magecart-aanvallen te blokkeren.

- **Verhoogde beveiliging**: Bescherming van gevoelige transacties.
- **PCI DSS-naleving**: Vermindering van datalekrisico's.

🔗 [Lees het artikel over Cloudflare](https://blog.cloudflare.com/client-side-security-finds-4-malicious-campaigns/)

### Asset Management (Vermogensbeheer)

#### Portfolio-allocatiecopiloot: Morgan Stanley Wealth Management
Morgan Stanley gebruikt een AI-copiloot om investeringstheses te genereren uit ongestructureerde data, rapportensynthese te automatiseren en allocatie te optimaliseren op basis van klantdoelen.

- **Tijdsbesparing**: -50% tijd besteed aan onderzoek.
- **Nauwkeurigheid**: Vermindering van cognitieve vooroordelen.
- **Naleving**: Traceerbaarheid van beslissingen (MiFID II).

🔗 [Gebruiksgeval Morgan Stanley (bron: Capital One Tech)](https://medium.com/capital-one-tech/capital-one-at-emnlp-2026-in-budapest-4f5b6a450ebc)

### Corporate & Investment Banking (CIB)

#### JPMorgan COiN: AI voor CIB-contractanalyse
JPMorgan gebruikt COiN (Contract Intelligence) om duizenden contracten automatisch te extraheren en analyseren, risicovolle clausules te detecteren en naleving te automatiseren (Dodd-Frank, EMIR).

- **Kostenverlaging**: -90% tijd besteed aan handmatige analyse.
- **Nauwkeurigheid**: Minder invoerfouten.
- **Naleving**: Traceerbaarheid van beslissingen (DORA, EU AI Act).

🔗 [Lees het artikel over JPMorgan COiN (bron: The Morning Paper)](https://blog.acolyer.org/2020/12/14/entity-resolution/)

### Digital Assets & Crypto

#### Tokenisatie van echte activa (RWA): MUFG Bank en Hyperledger
MUFG Bank gebruikt Hyperledger Fabric om echte activa (vastgoed, kunst) te tokeniseren, smart contracts te automatiseren (betalingen, dividenden) en naleving te waarborgen (MiCA, Travel Rule).

- **Nieuwe inkomsten**: Toegang tot nieuwe markten (DeFi, tokenisatie).
- **Beveiliging**: Institutionele custody-infrastructuur.
- **Naleving**: Geautomatiseerd rapportage (MiCA, FATF Travel Rule).

🔗 [Lees het artikel over MUFG Bank (bron: AWS)](https://aws.amazon.com/blogs/database/how-mufg-bank-aims-to-cut-flowchart-work-by-up-to-90-with-ontology-grounded-ai-on-amazon-neptune-and-amazon-bedrock/)

## 📊 De Technische Infographic van de Week

![Architectuur Thermo Fisher AI Patient Matching](https://d2908q01vomqb2.cloudfront.net/fc074d501302eb2b93e2554793fcaf50b3bf7291/2026/11/10/ARCHBLOG-1669-1.png)

![AWS Modulair Regressietest Framework](https://d2908q01vomqb2.cloudfront.net/fc074d501302eb2b93e2554793fcaf50b3bf7291/2026/11/11/ARCHBLOG-1397-1.png)

![Nieuwe Git-opslagarchitectuur](https://github.blog/wp-content/uploads/2026/11/request-flow.png?resize=1024%2C584)

## 🚀 Pilotprojecten om binnen 3 maanden op te starten

### Project 1: Bedrijfsontologie & Geautomatiseerde Generatie van Flowcharts
- **Doelstelling**: De creatietijd van operationele procedures met 90% verkorten door een AI te implementeren die gebaseerd is op een gedeelde bedrijfsontologie (geïnspireerd door MUFG Bank).
- **Teamomvang**: 1 data-architect, 2 AI-ontwikkelaars, 1 business expert (Compliance of Operaties) als pilotteam.
- **Duur & Mijlpalen**: 3 maanden — M1: ontologie-mapping; M2: integratie Neptune/Bedrock; M3: pilot op 5 procedures.
- **Succescriteria**: Vermindering van de tijd van 11 dagen naar 1 dag per procedure, foutenpercentage < 5%.
- **Risico’s**: Kwaliteit van de initiële ontologie, weerstand tegen verandering bij business-teams.

### Project 2: Versterkte Code Review & AI-Governance
- **Doelstelling**: Een code-review-agent (GitHub Copilot of equivalent) implementeren met governance-metrics (kosten per token, regressiepercentage).
- **Teamomvang**: 1 lead developer, 3 vrijwillige ontwikkelaars, 1 CISO voor compliance.
- **Duur & Mijlpalen**: 3 maanden — M1: configuratie en training; M2: pilot bij 2 teams; M3: ROI- en veiligheidsevaluatie.
- **Succescriteria**: 20% vermindering van reviewtijd, 0 beveiligingsincidenten gerelateerd aan AI-code, ontwikkelaarstevredenheid > 7/10.
- **Risico’s**: Verborgen technische schuld, cognitieve overbelasting, onbeheerste cloudkosten.

### Project 3: LLM-as-a-Judge voor Kwaliteitscontrole van Business Agents
- **Doelstelling**: Geautomatiseerde evaluatie van AI-agentantwoorden (chatbots, copiloten) industrialiseren via een tweede superviserende LLM (geïnspireerd door Netflix).
- **Teamomvang**: 1 data scientist, 1 compliance-verantwoordelijke, 1 pilotteam klantensupport.
- **Duur & Mijlpalen**: 3 maanden — M1: definiëren van evaluatiecriteria; M2: opzetten van de LLM-juge-pipeline; M3: integratie in de support-workflow.
- **Succescriteria**: Detectiepercentage van hallucinaties > 95%, 30% vermindering van handmatige reviews.
- **Risico’s**: Bias in de LLM-juge, verhoogde latentie, API-kosten.

## 🏢 Geschaalde Echte Projecten

- **MUFG Bank**: 90% vermindering van flowchart-werk via ontologische AI op Amazon Neptune en Bedrock (11 dagen → 1 dag per filiaal).
- **Netflix**: Soevereine LLM-hosting met Triton/vLLM, service-mapping met eBPF/Kafka, en LLM-as-a-Judge-systeem voor schaalbare evaluatie.
- **GitHub**: Nieuwe Git-opslagarchitectuur voor massale groei, en optimalisatie van de Copilot-code-review-agent (20% kostenreductie).
- **Capital One**: AI-acculturatieprogramma voor 60.000 medewerkers, met 10.000 ontwikkelaars opgeleid in agentische AI.
- **Thermo Fisher Scientific**: AI-gestuurd patiëntenmatching-systeem op AWS voor de gezondheidszorg.
- **Cloudflare**: Fraudedetectie via Graph Neural Networks (Page Shield ML) en IA-gestuurde penetratietest-orchestrators.

---
**💬 Discussievraag:** Gezien de versnelling van agentische AI, welke governance-metric (kosten per token, regressiepercentage, reviewtijd) moeten we nu prioriteren om te voorkomen dat snelheid een onbeheersbare technische schuld maskeert?
