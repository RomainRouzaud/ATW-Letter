# 🚀 **Tech Watch S50: Agenti autonomi, cloud sovrano e debito tecnico sotto i riflettori**

Questa settimana segna una svolta: l'IA agentica non si limita più ad assistere lo sviluppatore, ma trasforma radicalmente le nostre pipeline CI/CD, le nostre strategie di infrastruttura (dal bare-metal al cloud sovrano) e i nostri obblighi di governance. Tra l'annuncio di modelli in grado di ragionare 24 ore di fila, gli incidenti di supply chain che prendono di mira gli strumenti di coding IA e la pressione normativa (DORA, EU AI Act, MiCA), la DSI bancaria si trova ad affrontare un'accelerazione senza precedenti. Ecco la nostra analisi strategica.

## 1. 🔄 Razionalizzazione e Semplificazione del SI

La razionalizzazione non è più un'opzione: diventa una condizione di sopravvivenza economica. **Railway** dimostra che con soli 48 dipendenti si possono servire 5 milioni di utenti combinando rack bare-metal proprietari e capacità cloud noleggiata, pilotati da un orchestratore intelligente che decide il posizionamento dei workload in base ai costi ([leggi l'articolo](https://newsletter.pragmaticengineer.com/p/building-a-bare-metal-cloud-provider)). Questo approccio ibrido "FinOps native" ci interpella direttamente sulle nostre strategie di hosting.

Sul fronte dell'osservabilità, **Bajaj General Insurance** ha ridotto la latenza di ricerca dei log da 40-60 secondi a meno di un secondo su 15 TB di dati migrando verso Amazon OpenSearch Service con tiered storage, eliminando un SPOF critico ([AWS Architecture Blog](https://aws.amazon.com/blogs/architecture/how-bajaj-general-insurance-achieved-sub-second-log-search-with-amazon-opensearch-service/)). **Capital One** spinge la standardizzazione con OpenTelemetry per disaccoppiare la raccolta di telemetria dalla sua visualizzazione, evitando il vendor lock-in sull'intero SI distribuito ([Capital One Tech](https://medium.com/capital-one-tech/centralized-observability-with-opentelemetry-e2ac6ad5a998)).

AWS facilita la razionalizzazione delle architetture service mesh con **ELB for Envoy** in GA: patching gestito, isolamento Nitro nel VPC del cliente, mantenendo la configurazione xDS ([InfoQ](https://www.infoq.com/news/2026/12/elb-envoy-generally-available/)). Infine, **GitHub** illustra la sua migrazione verso Azure multi-regione (46 database MySQL primari trasferiti, cluster Kubernetes >1000 nodi) con strategie di load shedding per priorità ed esercizi DR in 4 minuti e 40 ([GitHub Engineering](https://blog.github.com/news-insights/company-news/github-availability-report-november-2026/)).

## 2. 🏗️ Architettura Evolutiva & Ingegneria del Software

**Simon Wardley** ci ricorda tramite le sue Wardley Maps che la strategia di architettura deve basarsi sulla mappatura dell'evoluzione dei componenti (Genesi → Commodity) per decidere dove investire e dove commoditizzare ([Better for Less](https://medium.com/wardleymaps/better-for-less-58fe8c0a3aaa), [A good enough map](https://blog.gardeviance.org/2024/02/a-good-enough-map.html)). Questo approccio denuncia gli anti-pattern dell'outsourcing massivo per LOT e del change control costoso.

Per la modellazione del business, il **Domain-Driven Design** (Bounded Contexts, Ubiquitous Language) resta essenziale per allineare il codice alle regole di business bancarie complesse, indipendentemente dall'architettura monolitica o a microservizi ([ByteByteGo](https://blog.bytebytego.com/p/domain-driven-design-ddd-demystified-182)). Sulla coerenza dei dati distribuiti, **ByteByteGo** propone una mappatura completa dei modelli (eventual, causal, linearizability) per arbitrare tra coerenza forte (saldi dei conti) e rilassata (analytics) ([The Full Spectrum Of Data Consistency Models](https://blog.bytebytego.com/p/the-full-spectrum-of-data-consistency)).

**Capital One** dettaglia la sua architettura per celle (cell-based) per i carichi di calcolo distribuito a lunga durata (Ray, Spark) con gestione del drenaggio e checkpointing multi-AZ ([Capital One Tech](https://medium.com/capital-one-tech/cell-architecture-for-distributed-compute-79ef14a94a33)). **Netflix** esternalizza la sua inferenza tramite Triton Inference Server e il protocollo Open Inference Protocol, gestendo 1 milione di richieste/secondo su centinaia di tipi di modelli (ML classico a LLM) in un'architettura disaccoppiata dalla JVM ([Netflix Tech Blog](https://netflixtechblog.com/inference-in-netflixs-model-serving-from-classical-ml-to-llms-28ba6b9b08f1)). Infine, **Cloudflare** anticipa la migrazione urgente verso la crittografia post-quantistica (PQC) entro gennaio 2027 per i certificati TLS, a seguito delle vulnerabilità matematiche scoperte dall'IA in P-256 ([Cloudflare Blog](https://blog.cloudflare.com/pq-your-domain/)).

## 3. 🧠 Data & Agentic AI

La governance dei dati incontra l'IA generativa con **IBM watsonx.data Intelligence**: arricchimento semantico dei metadati DB2 e Text-to-SQL che permette di interrogare in linguaggio naturale dati bancari sensibili (esposizioni al rischio, transazioni) in modo tracciabile e conforme ([IBM Data & AI](https://medium.com/ibm-data-ai/ibm-watsonx-data-intelligence-metadata-enrichment-text-to-sql-bf03eef1451b)).

Per il rilevamento delle frodi e AML, **Neo4j GraphAware Hume 3.3** introduce l'Agentic GraphRAG con risposte tracciabili fino alla fonte (Maestro Deep Read) e "Bring Your Own Data" per integrare CSV nel grafo di investigazione senza codifica ([Neo4j Blog](https://neo4j.com/blog/news/graphaware-hume-3-3/)). **AWS Neptune** protegge i grafi multi-team tramite Tag-Based Access Control (TBAC) per la segregazione AML vs KYC ([AWS Neptune Blog](https://aws.amazon.com/blogs/database/securing-multi-team-amazon-neptune-with-tag-based-access-control/)).

Sul fronte della sovranità, **Microsoft Ignite 2026** annuncia Azure Foundry Local su Azure Local con confidential computing (AMD SEV-SNP, Intel TDX, GPU confidenziali in arrivo) per eseguire agenti IA (frode, KYC, scoring) in locale, garantendo la residenza dei dati e la conformità DORA ([Azure Blog](https://azure.microsoft.com/en-us/blog/from-sovereign-datacenters-to-the-factory-floor-azure-on-your-terms-at-microsoft-ignite-2026/)). **Meltwater** illustra l'architettura multi-tier Elasticsearch (hot/warm/cold/vector) su Graviton4 per miliardi di documenti con latenza sub-secondo ([AWS Architecture Blog](https://aws.amazon.com/blogs/architecture/how-meltwater-boosted-elasticsearch-performance-with-aws-graviton4/)). **IBM Instana** offre l'osservabilità degli agenti IA tramite Task Hierarchy e Trajectory (ReAct: Thought/Action/Observation) per tracciare il ragionamento e rilevare le anomalie ([IBM Cloud](https://medium.com/ibm-cloud/a-walkthrough-of-task-hierarchy-and-trajectory-in-instana-6d5ef8f92dd6)). Infine, **AWS AgentCore Memory** aggiunge il filtraggio per attributi per gli agenti su larga scala (200 interazioni, 5000 sessioni simultanee) ([Off-by-none](https://offbynone.io/issues/371/)).

## 4. 💻 Agent Sviluppatore & Sviluppatore Aumentato

Questa settimana conferma il passaggio di scala degli agenti software autonomi (SWE agents). **OpenAI GPT-6.3 Astra** eccelle su Terminal-Bench 4.1 con un costo per task diviso per 10 e una modalità "persistent reasoning" che consente 24h di lavoro autonomo su refactoring complessi ([Simon Willison](https://simonwillison.net/2026/Dec/11/gpt-63-astra/)). **JetBrains** descrive l'integrazione di una RAG pipeline per la ricerca semantica del codice in Claude Code/Codex, con file di istruzioni (CLAUDE.md), hooks di prefetch e benchmark offline per misurare i guadagni reali ([JetBrains AI](https://blog.jetbrains.com/ai/2026/12/building-a-rag-pipeline-for-semantic-code-search-a-developer-diary-and-field-notes-2/)). Il loro modello **Mellum2.1 Instruct** (MoE 12B/2.5B) offre risposte 1,8x più veloci per le task di agent semplici, ideale per l'inferenza locale ([JetBrains AI](https://blog.jetbrains.com/ai/2026/11/mellum2-1-instruct-is-out-bringing-faster-answers-for-coding-agents/)).

Le pipeline CI/CD devono adattarsi: **Stripe** produce più di 1000 PR fuse dai suoi agent "Minions" con 50 000 build/settimana, richiedendo cicli di feedback brevi, caching content-based e DAG per le pipeline ([Refactoring.fm](https://refactoring.fm/p/how-ai-is-changing-cicd)). **Anthropic** spiega come mantenere la qualità della review mentre il volume di PR raddoppiava ogni 45 giorni: smistamento automatizzato delle modifiche che richiedono una review umana, riduzione dei revert di due terzi, moltiplicazione per 7 delle modifiche consegnate ([Claude Blog](https://claude.dev/blog/our-prs-doubled-every-45-days/)). Mettono inoltre in guardia contro gli anti-pattern degli "agent harnesses" per rendere sicuro il deployment di Claude Code in azienda ([Claude Blog](https://claude.dev/blog/unhobbling-agent-harnesses/)).

**Mozilla** ha utilizzato GPT-6 Cyber per trovare 146 bug in Firefox in 3 settimane, con validazione umana dei fix (human-in-the-loop) ([OpenAI](https://openai.com/business/customer-stories/mozilla-firefox-security)). **Addy Osmani** avverte sull'"agentic skill decay": senza apprendimento deliberato, gli sviluppatori perdono la propria expertise delegando troppo all'IA, indebolendo la manutenibilità del SI ([Addy Osmani](https://addyosmani.com/blog/agentic-skill-decay/)). Sul brownfield, descrive le strategie per distribuire agent su codebase legacy bancarie senza aggravare il debito tecnico ([Addy Osmani](https://addyosmani.com/blog/brownfield-agentic-engineering/)).

La sicurezza della supply chain è critica: l'incidente **GitHub** di maggio 2026 (estensione VS Code malevola Nx Console che ha rubato un token OAuth e copiato 4300 repository) sottolinea l'importanza della rotazione delle credenziali e della governance degli accessi negli ambienti DevSecOps ([GitHub Blog](https://blog.github.com/security/update-on-the-may-2026-github-security-incident/)). **Sourcegraph** propone query IA per rilevare rapidamente le applicazioni vulnerabili alla CVE-2026-142748 (NemesIIS) che prende di mira ASP.NET ([Sourcegraph](https://sourcegraph.com/blog/dotnet-framework-aspnet-cve-2026-142748-find-affected-apps)).

Sulla valutazione, **Qodo** mette in discussione la misurazione dei falsi negativi nelle review del codice IA e l'equilibrio segnale/rumore tramite GitHub ReviewBench ([Qodo](https://www.qodo.ai/blog/how-much-should-a-code-reviewer-say-qodo-on-githubs-reviewbench/)). **Martin Fowler** riporta che un debito tecnico elevato (CodeScene score 2.8 vs 9.7) aumenta il costo di review tramite agent IA dal 22 al 35%, con "Complex Method" e "Complex Conditional" come i più costosi ([Martin Fowler](https://martinfowler.com/fragments/2026-11-20.html)). **Cursor** (raccolta di 60M$, integrazione di Supermaven) consolida il mercato degli IDE agentici, interrogandosi sulla governance del codice generato e sul vendor risk ([Cursor](https://cursor.com/blog/supermaven), [Cursor](https://cursor.com/blog/series-a)). Infine, **Cloudflare** rende open source Infire, il suo motore di inferenza in Rust ottimizzato per throughput GPU e sicurezza della memoria, con supporto a Kimi K2.5 e agli "Agent Swarm" ([Cloudflare](https://blog.cloudflare.com/open-sourcing-infire/)).

## 5. 🏦 IA & Business Bancari: Retail, Asset Management, CIB & Digital Assets

### Retail Banking (Banca al dettaglio)
L'**entity resolution** su larga scala (blocking, matching, clustering) consente di costruire repository clienti affidabili (Customer 360) e garantire la conformità KYC/AML identificando le entità reali dietro descrizioni multiple ([The Morning Paper](https://blog.acolyer.org/2020/12/14/entity-resolution/)). Il rilevamento delle frodi transazionali in tempo reale si basa su architetture graph (Neptune/Neo4j) e modelli di inferenza a 1M RPS come in Netflix ([Netflix Tech Blog](https://netflixtechblog.com/inference-in-netflixs-model-serving-from-classical-ml-to-llms-28ba6b9b08f1)). Lo scoring del credito in tempo reale beneficia di infrastrutture sovrane (Azure Foundry Local) per elaborare dati sensibili on-premise con confidential computing ([Azure Blog](https://azure.microsoft.com/en-us/blog/from-sovereign-datacenters-to-the-factory-floor-azure-on-your-terms-at-microsoft-ignite-2026/)).

### Asset Management (Gestione degli asset)
L'Agentic GraphRAG (Neo4j Hume 3.3) consente di interrogare documenti non strutturati (report finanziari, earnings calls) con risposte tracciabili, essenziale per la sintesi automatica e l'analisi del sentiment di mercato ([Neo4j Blog](https://neo4j.com/blog/news/graphaware-hume-3-3/)). Il Text-to-SQL governato (IBM watsonx) democratizza l'accesso ai dati strutturati (portafogli, esposizioni) tramite linguaggio naturale, con piena auditabilità per la conformità ESG e il reporting regolamentare ([IBM Data & AI](https://medium.com/ibm-data-ai/ibm-watsonx-data-intelligence-metadata-enrichment-text-to-sql-bf03eef1451b)).

### Corporate & Investment Banking (CIB / Banca di Finanziamento e di Investimento)
L'estrazione e l'audit automatizzati di contratti complessi (term sheets, prospetti, CGU di 100 pagine) tramite IA, come evidenziato da Martin Fowler, riducono drasticamente i tempi di due diligence ([Martin Fowler](https://martinfowler.com/fragments/2026-11-20.html)). La modellizzazione dei rischi e il pricing dei derivati in tempo reale si basano su architetture di inferenza disaccoppiate (Triton) e pipeline di dati in tempo reale ([Netflix Tech Blog](https://netflixtechblog.com/inference-in-netflixs-model-serving-from-classical-ml-to-llms-28ba6b9b08f1)). La sorveglianza dei mercati e il rilevamento di abusi di mercato utilizzano grafi di dati (Neptune TBAC) per tracciare le relazioni tra entità ([AWS Neptune Blog](https://aws.amazon.com/blogs/database/securing-multi-team-amazon-neptune-with-tag-based-access-control/)).

### Digital Assets & Crypto
**Bruce Schneier** descrive la truffa tramite "address poisoning" (indirizzi look-alike) che ha dirottato 89M$ di USDT in 3 anni, sottolineando l'importanza della sorveglianza on-chain proattiva e della verifica rigorosa degli indirizzi per la custody istituzionale ([Bruce Schneier](https://www.schneier.com/blog/archives/2026/12/stealing-cryptocurrency-using-look-alike-addresses.html)). La conformità MiCA e la Travel Rule richiedono infrastrutture di reporting automatizzato e rilevamento di anomalie on-chain, con guardrail deterministici per la gestione dei rischi di liquidità DeFi.

## 📊 L'Infografica Tecnica della Settimana

![IBM watsonx.data Intelligence: Architettura Text-to-SQL con arricchimento semantico dei metadati](https://cdn-images-1.medium.com/max/1024/1*oLp0hUImLEn__rp5nDmLmA.png)

**Analisi per un grande gruppo bancario:**
Questa architettura illustra il pattern **Semantic Layer + Text-to-SQL governato**, critico per le nostre sfide di conformità. Si distinguono:
- **Il layer di ingestione**: connessione alle fonti DB2 (core banking, rischio, transazioni) tramite connettori sicuri.
- **L'arricchimento semantico**: applicazione di termini business, descrizioni e punteggi di qualità sui metadati (Metadata Enrichment), creando un "dizionario" business condiviso tra IT e business.
- **Il motore Text-to-SQL**: traduzione del linguaggio naturale in query SQL ottimizzate, con layer di governance (audit logs, mascheramento dei dati sensibili secondo le abilitazioni).
- **L'API FastAPI**: esposizione sicura del servizio agli agenti IA o alle interfacce business (chatbot KYC, copilota rischio).

**Sfide operative:** Questa architettura consente di distribuire agenti IA affidabili sui nostri dati bancari sensibili senza esporre direttamente gli schemi tecnici complessi. La governance è integrata fin dalla progettazione (GDPR, auditabilità delle query). Per il passaggio in scala su IBM Cloud, habrá bisogno di prestare attenzione alla latenza dell'arricchimento dei metadati su grandi volumi e alla messa in cache degli embedding semantici.

*Fonte: [IBM Data & AI - watsonx.data Intelligence](https://medium.com/ibm-data-ai/ibm-watsonx-data-intelligence-metadata-enrichment-text-to-sql-bf03eef1451b)*

## 🗺️ La Mappa Strategica (Wardley Map) della Settimana

![Wardley Map - Esempio didattico del salotto da tè di Simon Wardley](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgdDK7_kvC0fkbYJNouIDIUHo0yfvBugq5bKMmUxavEs3YKYzMNHZok1ibhTtU4jGlaRGeElExA0dVfmajAKTQHNdZJFaQbzx3RgYnMX3z2I0q9KX5ITL5ViB6f6LoXYv2aCslodOxxKJXmZdq0EeL6TBFMWUO-frYqS-M3UDfMe5JgLiodljA1Rg/w400-h145/map04.png)

**Analisi strategica secondo la metodologia Wardley:**
Questa mappa illustra la catena del valore verticale (dal bisogno utente "bere il tè" in alto, ai componenti infrastrutturali in basso) e l'asse orizzontale di evoluzione (Genesi a sinistra → Commodity a destra).

- **Catena del valore**: Si vede come il bisogno business si decompone in componenti (acqua, bollitore, tazza, tè) fino ai servizi di base (elettricità, acqua corrente).
- **Evoluzione**: I componenti a sinistra (Genesi/Su misura) sono quelli dove ci si può differenziare (es: un bollitore custom per un tè specifico), mentre quelli a destra (Commodity) devono essere standardizzati (es: l'elettricità, l'acqua).
- **Applicazione bancaria**: Nel nostro SI, l'inferenza LLM evolve rapidamente verso la commodity (modelli open-source, API standardizzate), mentre il layer semantico business (ontologie bancarie, regole di conformità) rimane "Su misura" e costituisce la nostra differenziazione. Le Wardley Maps ci aiutano a decidere dove investire (componenti genesi/custom) e dove acquistare (commodity cloud, servizi gestiti come ELB Envoy o OpenSearch).

*Fonte: [Simon Wardley - A good enough map](https://blog.gardeviance.org/2024/02/a-good-enough-map.html)*

## 🚀 Progetti Pilota da Avviare entro 3 Mesi

### Progetto 1: Agente Sviluppatore Sicuro su Codebase Legacy (Brownfield)
- **Obiettivo**: Validare che un agente SWE (Claude Code/Codex) possa rifattorizzare un modulo legacy critico (es: calcolo del rischio di credito) senza degradare qualità e sicurezza, con governance umana rinforzata.
- **Perimetro team**: 10 persone — 3 dev backend senior, 2 dev front, 1 architetto SI, 1 RSSI, 1 PO business rischio, 1 data engineer, 1 DevOps.
- **Durata e Milestone**:
  - **M1**: Implementazione dell'agent harness sicuro (anti-pattern Anthropic), integrazione RAG semantic code search sul repository, definizione dei guardrail (test di non regressione, review IA + umana).
  - **M2**: Primo sprint di refactoring su un modulo isolato, misurazione del "code health" (CodeScene) prima/dopo, tuning dei prompt (CLAUDE.md).
  - **M3**: Estensione a un secondo modulo, valutazione del debito tecnico generato, report di conformità (auditabilità del codice IA).
- **Criteri di successo**: Riduzione del 30% del tempo di sviluppo sul modulo target; tasso di revert < 2%; score CodeScene mantenuto o migliorato; 100% delle PR riviste da umano + IA.
- **Rischi**: Agentic skill decay (perdita di competenze dei dev) → mitigazione tramite review sistematiche e retrospettive settimanali; Data leak di codice sensibile verso il modello → mitigazione tramite inferenza locale (Mellum2.1) o ambiente sovrano (Azure Foundry Local).

### Progetto 2: Semantic Code Search RAG su Patrimonio Applicativo
- **Obiettivo**: Distribuire un motore di ricerca semantica (tipo JetBrains Air Context) sul nostro monolite applicativo per accelerare la comprensione del codice legacy da parte dei nuovi dev e degli agenti.
- **Perimetro team**: 8 persone — 2 dev backend, 1 data engineer (vector DB), 1 archi, 1 PO, 2 dev "ambasciatori" business, 1 esperto sicurezza.
- **Durata e Milestone**:
  - **M1**: Indicizzazione vettoriale (Merkle-tree Git-aware) di un dominio business (es: pagamenti), implementazione degli hook di prefetch.
  - **M2**: Integrazione nell'IDE (VS Code/Cursor) con istruzioni agente (AGENTS.md), benchmark offline (numero di turni, latenza, costo).
  - **M3**: Estensione a 3 domini aggiuntivi, misurazione del guadagno di produttività (tempo di ricerca di una funzione).
- **Criteri di successo**: Riduzione del 40% del tempo di ricerca delle informazioni nel codice; tasso di adozione > 70% dei dev del perimetro; 0 incidenti di data leak.
- **Rischi**: Allucinazioni dell'agente sul codice → mitigazione tramite verifica sistematica delle fonti (citazioni di file/righe); Costo dell'indicizzazione → mitigazione tramite indicizzazione incrementale.

### Progetto 3: GraphRAG per Indagine Conformità AML
- **Obiettivo**: Validare l'Agentic GraphRAG (Neo4j Hume o Neptune) per accelerare le indagini di frode/AML con risposte tracciabili e difendibili dal punto di vista normativo.
- **Perimetro team**: 10 persone — 2 data engineer (graph DB), 2 analisti conformità AML, 1 archi data, 1 RSSI conformità, 1 PO giuridico, 2 dev, 1 esperto frode.
- **Durata e Milestone**:
  - **M1**: Modellizzazione del grafo (entità, transazioni, relazioni) su un campione di dati anonimizzati, implementazione del TBAC (tag-based access control).
  - **M2**: Distribuzione dell'agente GraphRAG con "Bring Your Own Data" (integrazione CSV rapida), test di tracciabilità delle risposte (fino alla fonte).
  - **M3**: Caso reale di investigazione (dati sintetici), misurazione del tempo di indagine vs processo manuale, validazione giuridica dell'esplicabilità.
- **Criteri di successo**: Riduzione del 50% del tempo di investigazione AML; 100% delle risposte tracciabili fino ai dati sorgente; conformità validata dalla funzione conformità interna (DORA, auditabilità).
- **Rischi**: Bias nei dati del grafo → mitigazione tramite audit regolare degli algoritmi; Esposizione di dati sensibili → mitigazione tramite crittografia at rest e TBAC rigoroso.

### Progetto 4: FinOps Ibrido Bare-Metal/Cloud per Workload IA
- **Obiettivo**: Valutare il modello Railway (rack proprietari + cloud noleggiato) per i nostri workload di inferenza IA al fine di ottimizzare il costo per token generato.
- **Perimetro team**: 8 persone — 2 architetti infra, 1 FinOps, 1 data scientist (ML), 1 RSSI, 1 responsabile acquisti IT, 2 DevOps, 1 PO piattaforma.
- **Durata e Milestone**:
  - **M1**: Audit dei costi attuali di inferenza (cloud pubblico), calcolo del TCO bare-metal vs cloud per i nostri modelli (GPU).
  - **M2**: Implementazione di un orchestratore di posizionamento dei workload (regole decisionali costo/latenza), test su un modello non critico.
  - **M3**: Estensione a un modello critico (assistente sviluppatore), misurazione dei risparmi realizzati e della latenza.
- **Criteri di successo**: Riduzione del 30-40% del costo di inferenza sul perimetro testato; latenza mantenuta < 200ms; disponibilità > 99,9%.
- **Rischi**: Complessità operativa dell'ibrido → mitigazione tramite automazione dell'orchestrazione; Rischio di sottoutilizzo del bare-metal → mitigazione tramite workload prevedibili (batch) su bare-metal, burst su cloud.

## 🏢 Progetti Reali in Scala

### Railway: Cloud Bare-Metal in scala con 48 persone
- **Categoria**: Razionalizzazione e Semplificazione del SI
- **Contesto e Vincolo Iniziale**: Fornire un PaaS performante ed economico a 5 milioni di utenti senza i costi esponenziali del cloud pubblico puro.
- **Architettura e Deployment**: Infrastruttura ibrida (rack bare-metal proprietari completati da capacità cloud in noleggio), orchestratore custom che decide il posizionamento dei workload in base ai costi e alla latenza. Team snello di 48 dipendenti.
- **Impatto Quantificato e Risultati**: Costo dell'infrastruttura diviso per diversi fattori rispetto al cloud puro; capacità di servire 5M di utenti con un team ridotto; dimostrazione che il bare-metal rimane rilevante per i workload prevedibili.
- **Riferimento Pubblico**: [The Pragmatic Engineer - Building a bare-metal cloud provider with 48 people](https://newsletter.pragmaticengineer.com/p/building-a-bare-metal-cloud-provider)

### Netflix: Piattaforma di inferenza unificata a 1M RPS
- **Categoria**: Architettura Scalabile e Ingegneria del Software
- **Contesto e Vincolo Iniziale**: Passare da un'esecuzione integrata nella JVM a un servizio di inferenza esternalizzato che supporta ML classico, deep learning e LLM su scala molto ampia.
- **Architettura e Deployment**: Triton Inference Server + Open Inference Protocol, architettura out-of-process disaccoppiata, workflow completo (raccolta contesto, encoding delle feature, inferenza, post-elaborazione). ~1 milione di richieste/secondo, centinaia di tipi di modelli.
- **Impatto Quantificato e Risultati**: Latenza ottimizzata per il tempo reale (classificazione contenuti, rilevamento frodi); scalabilità lineare; governance dei modelli versionati (artifact unico).
- **Riferimento Pubblico**: [Netflix Tech Blog - Inference in Netflix's Model Serving](https://netflixtechblog.com/inference-in-netflixs-model-serving-from-classical-ml-to-llms-28ba6b9b08f1)

### Neo4j GraphAware Hume 3.3: Agentic GraphRAG per la conformità finanziaria
- **Categoria**: Data e Agentic AI
- **Contesto e Vincolo Iniziale**: Permettere agli analisti AML/antifrode di interrogare dati non strutturati e grafi complessi con risposte tracciabili e difendibili dal punto di vista normativo.
- **Architettura e Deployment**: Maestro Deep Read (Agentic GraphRAG), funzionalità "Bring Your Own Data" (integrazione CSV visuale senza codice), 13 schemi di architettura per workflow investigativi. Soluzione GraphAware Financial Crime Intelligence distribuita in produzione.
- **Impatto Quantificato e Risultati**: Accelerazione delle enquêtes finanziarie; risposte 100% tracciabili fino alla fonte (spiegabilità richiesta dai regolatori); democratizzazione dell'analisi dei dati (analisti autonomi senza attendere i data engineer).
- **Riferimento Pubblico**: [Neo4j Developer Blog - GraphAware Hume 3.3](https://neo4j.com/blog/news/graphaware-hume-3-3/)

### Anthropic: Code review con IA su larga scala (PR che raddoppiano ogni 45 giorni)
- **Categoria**: Agent Sviluppatore e Sviluppatore Aumentato
- **Contesto e Vincolo Iniziale**: Mantenere la qualità e la sicurezza del codice mentre il volume di Pull Request raddoppiava ogni 45 giorni grazie a Claude Code, con requisiti di conformità rigorosi.
- **Architettura e Deployment**: Automazione intelligente del triage delle modifiche che richiedono una revisione umana, agent SWE per la generazione del codice, human-in-the-loop sistematico. Distribuzione su scala aziendale (migliaia di sviluppatori).
- **Impatto Quantificato e Risultati**: Riduzione dei revert di due terzi (-66%); moltiplicazione per 7 del numero di modifiche consegnate; mantenimento della qualità nonostante l'esplosione del volume di codice generato dall'IA.
- **Riferimento Pubblico**: [Claude Developer Blog - Our PRs doubled every 45 days](https://claude.dev/blog/our-prs-doubled-every-45-days/)

### Bajaj General Insurance: Osservabilità sub-secondo su 15 TB di log
- **Categoria**: IA e Business Bancari (assicurazioni/finanza) - Osservabilità
- **Contesto e Vincolo Iniziale**: Latenza di 40-60 secondi per la ricerca nei log su PostgreSQL/Redis autogestiti, SPOF sull'API di correlazione custom, MTTR elevato durante gli incidenti.
- **Architettura e Deployment**: Migrazione verso Amazon OpenSearch Service con architettura multi-tier (hot/warm/cold), tiered storage automatico, ECS per i microservizi. 15 TB di dati, latenza < 1 secondo.
- **Impatto Quantificato e Risultati**: Riduzione drastica del MTTR; ottimizzazione dei costi tramite tiering; eliminazione dello SPOF; miglioramento del rilevamento delle anomalie in tempo reale (frodi, incidenti).
- **Riferimento Pubblico**: [AWS Architecture Blog - Bajaj General Insurance OpenSearch](https://aws.amazon.com/blogs/architecture/how-bajaj-general-insurance-achieved-sub-second-log-search-with-amazon-opensearch-service/)

---

**💬 Domanda per avviare la discussione:** Ora che gli agent autonomi (SWE agents) iniziano a produrre più codice degli esseri umani in alcuni team, come strutturare la governance in BNP Paribas per garantire che la velocità non vada a scapito del debito tecnico e della sicurezza — e quale ruolo svolge l'architetto aziendale in questa nuova equazione "uomo-macchina"?
