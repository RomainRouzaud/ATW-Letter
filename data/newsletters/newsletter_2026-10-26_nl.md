# 🚀 Industrialisatie van Agentic AI en Stroomlijning van de Bank-IT

Deze week bevestigt de technologische horizonverkenning een belangrijke verschuiving: we gaan van experimentele "chat"-toepassingen naar "agentische" engineering. Voor een grote bankgroep betekent dit dat onze prioriteit niet langer alleen ligt in het genereren van code of content, maar in het veilig uitvoeren, het beheersen van tokenverbruik (IA-FinOps) en het integreren van deze agenten in een robuuste data-architectuur. Hier zijn de essentiële inzichten om onze strategie te sturen.

## 1. 🔄 Rationalisatie & Vereenvoudiging van het IT-Landschap

De les van Netflix en Cloudflare is duidelijk: technische schuld is geen optie meer. Het artikel *[The Orchestrator's Tax](https://martinfowler.com/articles/orchestrator-tax.html)* van Martin Fowler herinnert ons eraan dat de waarde ligt in het delegeren aan sub-agenten om de contextvenster te beschermen. Tegelijkertijd toont Netflix via zijn [geheugenoptimalisaties (100 TB bespaard)](https://blog.cloudflare.com/cache-transcoding/) aan dat algoritmische efficiëntie en de overstap naar Rust directe FinOps-hefbomen zijn.

- **Onze uitdaging**: We moeten niet alles willen doen met monolithische LLM's. Pas het principe van Paracelsus toe ("de dosis maakt het gif"): elke taak moet het meest zuinige en deterministische component gebruiken (zie *[Sensible Default](https://martinfowler.com/bliki/SensibleDefault.html)*).

## 2. 🏗️ Schaalbare Architectuur & Software Engineering

De integratie van AI in de Software Development Life Cycle (SDLC) transformeert onze methoden. De "AI Gateway"-architectuur wordt het draaipunt van onze governance. Deze centraliseert de beveiligingsmaatregelen (Guardrails), de identiteit van agenten en semantische auditeerbaarheid, zoals gedetailleerd in dit artikel over [Evolutionary Architecture](https://www.infoq.com/articles/evolutionary-architecture-pattern/).

## 3. 🧠 Data & Agentic AI

De overstap naar multi-agent systemen (A2A) vereist beheersing van "LLM-as-a-Judge". Netflix geeft met zijn levenscyclus voor [IA-evaluatoren](https://netflixtechblog.medium.com/the-lifecycle-of-llm-as-a-judge-building-aligning-and-monitoring-at-scale-c95bd8283508) de weg voor: nooit AI in productie zonder menselijke validatie (HITL) die verankerd is in een continue monitoringpipeline.

## 4. 💻 Agent Ontwikkelaar & Versterkte Ontwikkelaar

Tools voor versterkte software-engineering worden standaard. De [GitHub Copilot SDK voor Java](https://github.blog/engineering/using-the-github-copilot-sdk-for-java/) en het gebruik van MCP-servers ([Model Context Protocol](https://refactoring.fm/p/how-to-design-a-good-mcp-server)) stellen ons in staat om onze interne capaciteiten op een veilige en gestandaardiseerde manier bloot te stellen aan agenten.

## 5. 🏦 AI & Bankbedrijfsprocessen

In een gereguleerde omgeving vereist de automatisering van kritieke bedrijfsprocessen (KYC, detectie van UBO's, kredietanalyse) een strenge governance. Het gebruik van kennisgraphen voor UBO-detectie en de implementatie van rigoureuze evaluatiepipelines zijn voorwaarden voordat iets in productie mag.

## 📊 Technische Infographic van de Week

![Analyse van de geldigheid van modellen via deterministische tests op Google Cloud Platform](https://cdn-images-1.medium.com/max/1024/1*IdnKHO6yHV-y0VRXNn88YQ.png)
*(Bron: [Google Cloud Community & Architecture](https://medium.com/google-cloud/a-new-model-is-not-an-upgrade-until-your-evals-say-so-3bdd72d1d97e?source=rss----e52cf94d98af---4))*

**Analyse:** Deze tabel toont aan waarom, in een bankomgeving, blind vertrouwen in een nieuw model gevaarlijk is. Voor de structurele "fix" (validatie van Pydantic-schema's) faalden modellen in 100% van de gevallen bij complexe taken.
**Les:** Voor onze AI-projecten op GCP/Vertex AI komt succes niet door de grootte van het model, maar door de **strikte evaluatiekaders**. Observeerbaarheid mag niet beperkt blijven tot netwerkmonitoring, maar moet ook semantische tests omvatten. Als de uitvoerschema's niet gegarandeerd zijn, is het systeem niet productieklaar.

## 🗺️ De Strategische Kaart (Wardley Map) van de Week

![Wardley Map - Visualisatie van de waardeketen en de evolutie van componenten](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgdDK7_kvC0fkbYJNouIDIUHo0yfvBugq5bKMmUxavEs3YKYzMNHZok1ibhTtU4jGlaRGeElExA0dVfmajAKTQHNdZJFaQbzx3RgYnMX3z2I0q9KX5ITL5ViB6f6LoXYv2aCslodOxxKJXmZdq0EeL6TBFMWUO-frYqS-M3UDfMe5JgLiodljA1Rg/w400-h145/map04.png)
*(Bron: [Simon Wardley - Gardeviance](https://blog.gardeviance.org/2024/02/a-good-enough-map.html))*

**Strategische analyse:** Deze kaart illustreert de noodzakelijke evolutie van componenten.
- **Beweging:** AI-redeneringscapaciteiten verschuiven snel van "Genesis" (eigen) naar "Product" (beheerde AWS/GCP-API's).
- **Kans:** Door inferentie te automatiseren via gateways, commoditiseren we deze laag om ons te concentreren op de "Gebruikerswaarde" (bovenaan de keten). De organisatorische inertie ligt in het handhaven van monolithische systemen, terwijl de waarde verschuift naar agilere autonome agenten.

## 🏢 Echte Projecten op Schaal

- **Netflix:** Implementatie van een volledige levenscyclus voor "LLM-as-a-Judge"-evaluatoren met alignment en monitoring op grote schaal, wat het belang van HITL in productie aantoont.
- **Cloudflare:** Massale geheugenoptimalisatie (100 TB bespaard) door overstap naar Rust en algoritmische efficiëntie, wat de directe FinOps-voordelen van technische rationalisatie illustreert.

## 🚀 Pilotprojecten om Binnen 3 Maanden te Lanceren

### Project 1: "GenAI-first" Observabiliteit
- **Doel:** Een token- en kosten-trackingtool (zoals IBM Instana of OpenTelemetry-wrapper) implementeren op een bestaande LLM-applicatie.
- **Teamomvang:** FinOps-team + DevOps-team + 1 pilot-applicatieteam.
- **Duur & Mijlpalen:** M1 (Instrumentatie) / M2 (Kostenbenchmarking) / M3 (Optimalisatie).
- **Succescriteria:** 100% zichtbaarheid op tokenverbruik en identificatie van 20% potentiële besparingen.
- **Risico's:** Weerstand tegen verandering bij teams, integratiecomplexiteit met bestaande tools.

### Project 2: Groepsbrede AI Gateway
- **Doel:** LLM-toegang centraliseren via een platform zoals GCP Vertex AI met geïntegreerde Guardrails.
- **Teamomvang:** Enterprise Architecture + Security + AI-projectteams.
- **Duur & Mijlpalen:** M1 (Audit van huidige toegang) / M2 (Migratie van endpoints) / M3 (Financiële rapportage).
- **Succescriteria:** 100% van de LLM-calls via de gateway met volledige auditbaarheid.
- **Risico's:** Extra latentie, afhankelijkheid van één cloudprovider.

### Project 3: Human-in-the-Loop voor Code
- **Doel:** Code-review automatiseren via AI-agenten, met een strikt menselijk validatie-workflow voor kritieke branches.
- **Teamomvang:** Ontwikkelteams (3 pilotteams) + CISO.
- **Duur & Mijlpalen:** M1 (Modelkeuze) / M2 (Regelconfiguratie) / M3 (Test op 3 teams).
- **Succescriteria:** 30% reductie in codereviewtijd bij behoud van gelijkblijvend detectieniveau van kwetsbaarheden.
- **Risico's:** Valse vertrouwen in AI-suggesties, omzeilen van HITL-proces.

### Project 4: Kennisgraaf voor KYC
- **Doel:** Een kennisgraaf (Amazon Neptune/Neo4j) gebruiken om UBO's (Ultimate Beneficial Owners) in KYC-documenten te detecteren.
- **Teamomvang:** Compliance-team + Data Engineers + LLM-team.
- **Duur & Mijlpalen:** M1 (Ontologiemodellering) / M2 (POC LLM-extractie) / M3 (Compliancevalidatie).
- **Succescriteria:** 95% detectie van UBO's met <5% vals-positieven.
- **Risico's:** Kwaliteit van brondata, regelgevingscomplexiteit bij validatie.

---
**💬 Discussievraag:** Als uw AI-agenten morgen autonoom kredietlijnen gaan valideren, welk *enige* niet-onderhandelbare criterium zou u dan in uw evaluatiepipeline opnemen?
