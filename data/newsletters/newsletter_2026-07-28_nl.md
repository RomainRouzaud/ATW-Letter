# 🚀 Industrialisatie van AI: Van gegenereerde code naar gecontroleerde architectuur

Deze week convergeren de ervaringsrapporten van grote spelers in de engineering naar een duidelijke constatering: de knelpunt in de engineering is niet langer de codegeneratie, maar de integratie, de review en de architectonische controle ervan. Voor Enterprise Architects in sterk gereguleerde sectoren verplaatst de transitie zich van geïsoleerde experimenten naar veerkrachtige orkestratieconstructies en soevereine inferentie-infrastructuren.

## 1. 🔄 Rationalisatie & Vereenvoudiging van het IS

### 🛡️ [An Evolutionary Architecture Pattern for Managing AI’s Pace of Change](https://www.infoq.com/articles/evolutionary-architecture-pattern/) — *InfoQ*
- **Constatering:** Traditionele API Gateways zijn ontworpen voor deterministische services en strikte schema’s. De opkomst van niet-deterministische AI-agenten doorbreekt dit model.
- **Architectonische les:** De opkomst van **AI Gateways** biedt een semantische naad ("architectural seam") die onmisbaar is. Ze centraliseren beveiligingsmaatregelen, dynamische modelroutering, agentidentiteit, actiebeleid en semantische audits zonder de backend-systemen aan te passen.
- **Trefwoorden:** `AI Gateway`, `Evolutionary Architecture`, `Governance`, `Semantic Audit`

## 2. 🏗️ Schaalbare Architectuur & Software Engineering

### 🦀 [What can we learn from Bun’s rapid Rust rewrite with AI?](https://blog.pragmaticengineer.com/the-pulse-what-can-we-learn-from-buns-rapid-rust-rewrite-with-ai/) — *The Pragmatic Engineer*
- **Constatering:** Volledige herschrijvingen van codebases zijn historisch gezien een valkuil. Toch heeft Bun 500.000+ regels Zig naar Rust gemigreerd in recordtijd dankzij een AI-gestuurde methodologie.
- **Architectonische les:** AI verandert de economische haalbaarheid van het moderniseren van kritieke legacy-code (met name voor migratie naar talen die geheugenveiligheid garanderen, zoals Rust).
- **Trefwoorden:** `Legacy Modernization`, `Rust`, `Memory Safety`, `AI-Assisted Migration`

## 3. 🧠 Data & Agentic AI

### 🤖 [The Orchestrator's Tax](https://martinfowler.com/articles/orchestrator-tax.html) — *Martin Fowler*
- **Constatering:** Multi-agent-systemen worden vaak gerechtvaardigd door parallelle uitvoering. De echte orkestratiebelasting ligt echter in het beheer van het werkgeheugen (contextvenster).
- **Architectonische les:** Sub-agenten moeten worden ontworpen als beveiligingsmaatregelen om de context van het hoofdmodel te beschermen. Expliciete delegatieregels zijn essentieel om degradatie van het redeneren en overmatig tokenverbruik te voorkomen.
- **Trefwoorden:** `Agentic AI`, `Context Window Management`, `Subagent Architecture`

### 🚀 [In-House LLM Serving at Netflix](https://netflixtechblog.com/in-house-llm-serving-at-netflix-a5a8e799ea2c) — *Netflix Tech Blog*
- **Constatering:** Het gebruik van LLM’s via externe gehoste API’s stuit snel op grenzen op industriële schaal wat betreft kosten, latentie en aanpassing van decoders.
- **Architectonische les:** Netflix deelt zijn ervaringen met on-premises inferentie met **NVIDIA Triton** en **vLLM**. De overstap naar vLLM maakte het mogelijk om modelartefacten los te koppelen van de evolutie van front-end servers, wat de implementatie van gespecialiseerde modellen (ranking, RAG, constrained decoding) vergemakkelijkte.
- **Trefwoorden:** `Self-Hosted LLM`, `vLLM`, `Triton Inference Server`, `GPU Serving`

## 4. 💻 Agent Ontwikkelaar & Versterkte Ontwikkelaar

### 🔍 [The Pulse: Concern about massive increase in code review load](https://blog.pragmaticengineer.com/the-pulse-new-trend-concern-about-massive-increase-in-code-review-load/) — *The Pragmatic Engineer*
- **Constatering:** Met de explosie van AI-gegenereerde PR’s is de knelpunt in de engineering verplaatst naar code reviews ("code review bottleneck"). Senior engineers raken overbelast door het volume aan gegenereerde code.
- **Architectonische les:** Bedrijven als Uber, Cloudflare en AWS ontwikkelen hun eigen AI-gestuurde review-assistenten met geautomatiseerde "risicoprofielen" om de menselijke aandacht te richten op kritieke bedrijfsimpactgebieden.
- **Trefwoorden:** `Code Review Bottleneck`, `AI Code Generation`, `Developer Governance`

## 5. 🏦 AI & Bankwezen

### ⚡ [Building a serverless AI assistant at Pelago: concept to care in 2 weeks](https://aws.amazon.com/blogs/architecture/building-a-serverless-ai-assistant-at-pelago-concept-to-care-in-two-weeks/) — *AWS Architecture Blog*
- **Vaststelling:** Hoe integreer je AI-assistenten in een gereguleerde sector (gezondheidszorg/gevoelige gegevens) zonder realtime-prestaties of dataveiligheid op te offeren?
- **Architectuur-inzicht:** Pelago implementeerde een asynchroon event-driven pattern (Amazon SNS, Bedrock, Lambda, DynamoDB) met **verplichte Human-in-the-Loop**. Asynchrone voorgeneratie maakt directe suggesties mogelijk voor business teams, zonder risico op onbeheerde AI-uitvoering.
- **Trefwoorden:** `Serverless AI`, `Amazon Bedrock`, `Human-in-the-Loop`, `Data Privacy`

## 🚀 Pilotprojecten om binnen 3 maanden te starten

### Project 1: Implementatie van een AI Governance Gateway
- **Doel:** Centraliseren van routing, semantische audit en veiligheidsmaatregelen voor alle AI-agenten via een enkele gateway, zonder wijzigingen aan bestaande backends.
- **Teamomvang:** 2 IT-architecten, 1 security-expert, 1 platformontwikkelaar.
- **Duur & mijlpalen:** 6 weken voor POC, 12 weken voor productie-implementatie op 2 pilot business domeinen.
- **Succescriteria:** 100% van LLM-aanroepen getraceerd, 30% kostenbesparing op tokens via intelligente routing, responstijd < 200ms.
- **Risico’s:** Extra latentie door tussenlaag, weerstand van business teams tegen workflowwijzigingen.

### Project 2: Soevereine Inferentie-Infrastructuur met vLLM
- **Doel:** On-premise inferentiecapaciteit implementeren voor gevoelige modellen om afhankelijkheid van externe API’s te verminderen en schaalbare kosten te beheersen.
- **Teamomvang:** 1 infrastructuurarchitect, 2 DevOps, 1 datascientist.
- **Duur & mijlpalen:** 4 weken voor GPU-installatie, 8 weken voor vLLM-integratie, 12 weken voor eerste productiemodel.
- **Succescriteria:** Latentie < 500ms voor 95% van de verzoeken, 40% lagere kosten per inferentie vs. externe API, gegarandeerde datasoevereniteit.
- **Risico’s:** Operationele complexiteit GPU, snelle veroudering van modelversies.

### Project 3: AI Code Review Assistant met Risicoprofielen
- **Doel:** Automatische analyse van AI-gegenereerde PR’s implementeren om menselijke review te prioriteren op hoogrisico businessgebieden.
- **Teamomvang:** 1 lead ontwikkelaar, 1 software-architect, 1 kwaliteitsverantwoordelijke.
- **Duur & mijlpalen:** 3 weken voor CI/CD-integratie, 6 weken voor kalibratie risicoprofielen, 10 weken voor implementatie op 3 pilotteams.
- **Succescriteria:** 50% tijdsbesparing op review van laagrisico PR’s, 90% detectie van kritieke beveiligingslekken voor merge.
- **Risico’s:** Valse positieven die wantrouwen genereren, cognitieve overbelasting bij slechte kalibratie.

## 🏢 Echte projecten op schaal

- **Netflix:** In-house LLM-inferentie met NVIDIA Triton en vLLM om modelartefacten te ontkoppelen van serverupdates.
- **Pelago:** Serverless AI-assistent in gereguleerde gezondheidszorg met verplichte Human-in-the-Loop en asynchroon event-driven pattern.
- **Bun:** Migratie van 500.000+ regels Zig naar Rust, geassisteerd door AI in recordtijd.
- **Uber, Cloudflare, AWS:** Ontwikkeling van interne code review-assistenten met geautomatiseerde risicoprofielen om de massale toename van PR-volume te beheren.

---
**💬 Discussievraag:** Wat is momenteel de échte knelpunt in uw organisatie: de generatie van code door AI, of de review en architectonische integratie ervan?
