# 🚀 Technologische Wacht #124: Het Tijdperk van Agentische Architectuur en Versterkte Engineering

Deze week bevestigt de technologische wacht een belangrijke verschuiving in onze praktijken: we gaan van experimentele "chat-based" benaderingen naar **industriële agentische engineering**. De focus ligt niet langer alleen op codegeneratie, maar op governance, eenheidskosten (FinOps) en het beheersen van afhankelijkheidsketens in complexe systemen.

## 1. 🔄 Rationalisatie & Vereenvoudiging van het IS

De belangrijkste les uit de ervaringen van Netflix en Cloudflare is duidelijk: prestaties zijn een functie van eenvoud. Cloudflare bespaarde 100 TB RAM door algoritmische optimalisaties (consistent hashing in Rust), terwijl Netflix zijn Flink-autoscaling-systemen heroverweegt om te standaardiseren op community open-source. Voor een grote bank benadrukt dit het belang van het vermijden van de proliferatie van eigen componenten ("build vs adopt") en het richten op robuuste, gestandaardiseerde fundamenten.

- [Geheugenoptimalisatie bij Cloudflare](https://blog.cloudflare.com/saving-100-tb-of-ram-with-math/)
- [Autoscaling Apache Flink bij Netflix](https://netflixtechblog.com/a-tale-of-two-flink-autoscalers-e9f6a1b1492b)

## 2. 🏗️ Schaalbare Architectuur & Software Engineering

De opkomst van **AI Gateways** en het **Model Context Protocol (MCP)** is een kernonderwerp voor onze architectuur. Deze patronen maken het mogelijk om AI-modellen los te koppelen van onze toepassingen, waardoor een enkel controlepunt ontstaat voor audit, compliance en beveiliging. De overgang naar *stateless* architecturen voor het MCP-protocol biedt een sleutelkans voor onze serverless implementaties (AWS Lambda, Bedrock), waardoor horizontale schaalbaarheid mogelijk is zonder complexe sessiebeheer.

- [AI Gateway en Evolutionaire Architectuur](https://www.infoq.com/articles/evolutionary-architecture-pattern/)
- [MCP en Stateless Architectuur](https://aws.amazon.com/blogs/architecture/mcp-went-stateless-is-your-aws-mcp-server-deployment-well-architected/)

## 3. 🧠 Data & Agentic AI

Data blijft de brandstof, maar de structuur ervan wordt nu bepaald door de behoeften van agenten. Ervaringen met **GraphRAG** (koppeling van graafgerichte databases zoals Amazon Neptune met LLM's) tonen een drastische vermindering (tot 90%) van de inspanningen voor bedrijfsmodellering. Door LLM's te verankeren in strikte ontologieën elimineren we het risico op hallucinaties en garanderen we de regelgevende compliance die nodig is in onze KYC/AML-processen.

- [MUFG Bank: 90% winst op modellering](https://aws.amazon.com/blogs/database/how-mufg-bank-aims-to-cut-flowchart-work-by-up-to-90-with-ontology-grounded-ai-on-amazon-neptune-and-amazon-bedrock/)
- [Contextuele retrieval en GraphRAG](https://neo4j.com/blog/agentic-ai/contextual-retrieval/)

## 4. 💻 Agent Ontwikkelaar & Versterkte Ontwikkelaar

We betreden het tijdperk van **versterkte software-engineering**. Agenten zijn niet langer alleen hulp bij invoer, maar orchestratoren (bijv. Claude Code, Qodo).

- **Het productiviteitsparadox**: Tools zoals GitHub Copilot (via zijn SDK voor Java) of Cursor veranderen de aard van het werk. De knelpunt is verschoven van coderen naar code-review.
- **Governance en Beveiliging**: Automatisering van reviews en tests door agenten (bijv. Google Mantis) is nu essentieel. Toch moeten we waakzaam blijven voor *Skill Decay* (afname van technische vaardigheden): de mens moet de "piloot" blijven die de architectonische structuur valideert.
- **Infrastructuur**: GitHub en Anthropic herdefiniëren versiebeheer om agenten te ondersteunen die "continu coderen" zonder repositories te vergrendelen.

- [GitHub Copilot SDK voor Java](https://github.blog/engineering/using-the-github-copilot-sdk-for-java/)
- [Governance van ontwikkelaarsagenten met JetBrains](https://blog.jetbrains.com/ai/2026/11/livestream-scaling-agentic-development-with-air-governance/)

## 5. 🏦 AI & Bankwezen

In een sterk gereguleerde sector zoals de bankwereld roept de adoptie van *agentic AI* specifieke uitdagingen op het gebied van compliance en governance op. Het voorbeeld van MUFG Bank toont aan hoe het verankeren van LLM's in strikte ontologieën de nodige regelgevende compliance in KYC/AML-processen waarborgt, terwijl de inspanningen voor businessmodellering drastisch worden verminderd. Voor een grote bankengroep benadrukt dit het belang om de proliferatie van proprietary componenten te vermijden en zich te concentreren op robuuste, gestandaardiseerde fundamenten.

## 📊 De Technische Infographic van de Week

![Analyse van de validatie van AI-modellen via deterministische tests (Google Cloud/Vertex AI)](https://cdn-images-1.medium.com/max/1024/1*L-sfIHDoKW1COd8Dyq7Pkg.png)

*Bron: [Google Cloud Community - A New Model Is Not an Upgrade Until Your Evals Say So](https://medium.com/google-cloud/a-new-model-is-not-an-upgrade-until-your-evals-say-so-3bdd72d1d97e)*

**Analyse**: Dit schema benadrukt het cruciale belang van deterministische tests (gebaseerd op Pydantic-schema’s en compliancetests) bij de integratie van nieuwe LLM’s. Voor de correctie van het schema was de match met de businessverwachtingen slecht. Na de aanpassing steeg de prestatie aanzienlijk.
**Operationele les**: Voer nooit een agent in productie in zonder een uitgebreide set structurele tests (canaries, schema-controle). In een bank is een agent die een transactiebestandformaat *hallucineert* een kritiek risico.

## 🗺️ De Strategische Kaart (Wardley Map) van de Week

![Wardley Map - De Evolutie van de Applicatiestack & Serverless](https://cdn-images-1.medium.com/max/1024/1*-oZD4wPJkqOPQbuLPSCF0Q.jpeg)

*Bron: [Simon Wardley — On playing chess (Wardley Maps Publication)](https://medium.com/wardleymaps/on-playing-chess-2634b825dbac)*

**Analyse**: Deze kaart belicht de omkering van de zwaartekracht in software-engineering: door berekening en runtime-uitvoering naar *Commodity/Utility* te verplaatsen (via Serverless en beheerde platforms), verdwijnt de infrastructuur volledig voor ontwikkelaars. De tijd die traditioneel verloren ging aan *Yak Shaving* (serverconfiguratie, OS-patches, capaciteitsplanning) maakt plaats voor directe businesslogica.
**Strategische beweging**: Met de opkomst van ontwikkelaarsagents begint de codeproductie zelf te verschuiven naar industriële commoditisering. De toegevoegde waarde van de ingenieur ligt niet langer in het schrijven van code, maar verschuift naar de top van de waardeketen: de orchestratie van agentenstromen, contextuele beveiliging en de algehele veerkracht van het IS.

## 🚀 Pilotprojecten om binnen 3 Maanden te Starten

### Project 1: Pilot Agent Ontwikkelaar (Gegoverneerd)
- **Doel**: Valideer het gebruik van een agentische IDE (bijv. Cursor/Continue) op een Legacy-repository met Air Governance voor kostmonitoring.
- **Teamomvang**: 1 team van 10 personen.
- **Duur & Mijlpalen**: M1 (Installatie/Beleid), M2 (Eenvoudige onderhoudstaken), M3 (Productiviteitsmeting).
- **Succescriteria**: 20% reductie in debugtijd, naleving tokenbudget.
- **Risico’s**: Vaardigheidsverlies (*skill decay*), onbeheerste tokenkosten.

### Project 2: Pilot GraphRAG voor Compliance
- **Doel**: Automatiseer de extractie van UBO (*Ultimate Beneficial Owner*) uit KYC-documenten via Amazon Neptune.
- **Teamomvang**: Data Engineer, Data Scientist, Compliance-expert.
- **Duur & Mijlpalen**: 3 maanden (ontwerp ontologie, Neptune-integratie, compliancetests).
- **Succescriteria**: Nauwkeurigheid > 95% ten opzichte van handmatige analyse.
- **Risico’s**: Kwaliteit van brongegevens, AVG-compliance.

### Project 3: Pilot AI Gateway
- **Doel**: Centraliseer alle LLM-aanroepen via een Gateway voor kost- en inhoudsmonitoring.
- **Teamomvang**: Architect, Ops.
- **Duur & Mijlpalen**: M1 (Keuze oplossing), M2 (Implementatie), M3 (Applicatie-integratie).
- **Succescriteria**: 100% zichtbaarheid van verzoeken, beheerste kosten per token.
- **Risico’s**: Toegevoegde latentie, afhankelijkheid van gateway-leverancier.

## 🏢 Echte Schaalbare Projecten

1. **MUFG Bank (Rationalisatie)** :
   - **Project** : Ontology-grounded AI voor standaardisatie van wereldwijde operationele stromen (Amazon Neptune/Bedrock).
   - **Resultaat** : 90% reductie in documentatietijd voor procedures (11 dagen → 1 dag). [Referentie: AWS Database Blog](https://aws.amazon.com/blogs/database/how-mufg-bank-aims-to-cut-flowchart-work-by-up-to-90-with-ontology-grounded-ai-on-amazon-neptune-and-amazon-bedrock/)

2. **Netflix (Schaalbare Architectuur)** :
   - **Project** : Stratum Resource Tuner (Geautomatiseerd Right-Sizing).
   - **Resultaat** : Geautomatiseerde optimalisatie van containerbronnen, met een drastische verlaging van de runtime-kosten. [Referentie: Netflix Tech Blog](https://netflixtechblog.medium.com/netflix-stratum-media-processing-automated-container-right-sizing-ddf9aa68a801)

3. **Capital One (Data & Agentic AI)** :
   - **Project** : Implementatie van agentsystemen voor betrouwbaar redeneren over code.
   - **Resultaat** : Industrialisatie van beveiliging in de softwarelevenscyclus via tools zoals FinRT. [Referentie: Capital One Tech](https://medium.com/capital-one-tech/advancing-safe-agentic-ai-asks-symposium-highlights-bbba40b19784)

4. **Dynata (Versterkte Ontwikkelaar)** :
   - **Project** : AI-DLC-methodologie gekoppeld aan Kiro IDE.
   - **Resultaat** : Levering van complexe functionaliteiten in 1 sprint in plaats van 4, dankzij een nauwe integratie tussen documentatie (Jira/Confluence) en code. [Referentie: AWS Architecture Blog](https://aws.amazon.com/blogs/architecture/how-dynata-scaled-ai-across-the-development-lifecycle-with-ai-dlc-and-kiro-ide/)

---

**💬 Discussievraag:** Zijn we klaar om te accepteren dat onze toegevoegde waarde van morgen niet langer in de code zelf ligt, maar in het vermogen om de agenten te orchestreren die deze schrijven en valideren?
