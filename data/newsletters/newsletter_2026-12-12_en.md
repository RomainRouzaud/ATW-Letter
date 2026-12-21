# 🚀 **Tech Watch W50: Autonomous agents, sovereign cloud and technical debt in the spotlight**

This week marks a turning point: agentic AI no longer merely assists developers—it is radically transforming our CI/CD pipelines, our infrastructure strategies (from bare-metal to sovereign cloud), and our governance obligations. Between the announcement of models capable of reasoning for 24 hours straight, supply chain incidents targeting AI coding tools, and regulatory pressure (DORA, EU AI Act, MiCA), the banking CIO faces unprecedented acceleration. Here is our strategic analysis.

## 1. 🔄 IS Rationalization & Simplification

Rationalization is no longer an option: it is becoming an economic survival condition. **Railway** demonstrates that with only 48 employees, one can serve 5 million users by combining proprietary bare-metal racks and leased cloud capacity, orchestrated by an intelligent controller that decides workload placement based on costs ([read the article](https://newsletter.pragmaticengineer.com/p/building-a-bare-metal-cloud-provider)). This "FinOps native" hybrid approach directly challenges our own hosting strategies.

On the observability front, **Bajaj General Insurance** reduced log search latency from 40–60 seconds to under one second across 15 TB of data by migrating to Amazon OpenSearch Service with tiered storage, eliminating a critical SPOF ([AWS Architecture Blog](https://aws.amazon.com/blogs/architecture/how-bajaj-general-insurance-achieved-sub-second-log-search-with-amazon-opensearch-service/)). **Capital One** is pushing standardization with OpenTelemetry to decouple telemetry collection from visualization, avoiding vendor lock-in across the entire distributed IS ([Capital One Tech](https://medium.com/capital-one-tech/centralized-observability-with-opentelemetry-e2ac6ad5a998)).

AWS facilitates service mesh architecture rationalization with **ELB for Envoy** now GA: managed patching, Nitro isolation within the customer VPC, while retaining xDS configuration ([InfoQ](https://www.infoq.com/news/2026/12/elb-envoy-generally-available/)). Finally, **GitHub** details its migration to multi-region Azure (46 primary MySQL databases transferred, Kubernetes clusters >1000 nodes) with priority-based load shedding strategies and DR drills completed in 4 minutes 40 seconds ([GitHub Engineering](https://blog.github.com/news-insights/company-news/github-availability-report-november-2026/)).

## 2. 🏗️ Evolutionary Architecture & Software Engineering

**Simon Wardley** reminds us through his Wardley Maps that architecture strategy must be grounded in mapping component evolution (Genesis → Commodity) to decide where to invest and where to commoditize ([Better for Less](https://medium.com/wardleymaps/better-for-less-58fe8c0a3aaa), [A good enough map](https://blog.gardeviance.org/2024/02/a-good-enough-map.html)). This approach calls out the anti-patterns of massive LOT-based outsourcing and costly change control.

For business modeling, **Domain-Driven Design** (Bounded Contexts, Ubiquitous Language) remains essential to align code with complex banking business rules, regardless of monolithic or microservices architecture ([ByteByteGo](https://blog.bytebytego.com/p/domain-driven-design-ddd-demystified-182)). On distributed data consistency, **ByteByteGo** offers a comprehensive mapping of models (eventual, causal, linearizability) to arbitrate between strong consistency (account balances) and relaxed consistency (analytics) ([The Full Spectrum Of Data Consistency Models](https://blog.bytebytego.com/p/the-full-spectrum-of-data-consistency)).

**Capital One** details its cell-based architecture for long-running distributed compute workloads (Ray, Spark) with drain management and multi-AZ checkpointing ([Capital One Tech](https://medium.com/capital-one-tech/cell-architecture-for-distributed-compute-79ef14a94a33)). **Netflix** externalizes its inference via Triton Inference Server and the Open Inference Protocol, handling 1 million requests/second across hundreds of model types (classic ML to LLMs) in a JVM-decoupled architecture ([Netflix Tech Blog](https://netflixtechblog.com/inference-in-netflixs-model-serving-from-classical-ml-to-llms-28ba6b9b08f1)). Finally, **Cloudflare** flags the urgent migration to post-quantum cryptography (PQC) by January 2027 for TLS certificates, following mathematical vulnerabilities discovered by AI in P-256 ([Cloudflare Blog](https://blog.cloudflare.com/pq-your-domain/)).

## 3. 🧠 Data & Agentic AI

Data governance meets generative AI with **IBM watsonx.data Intelligence**: semantic enrichment of DB2 metadata and Text-to-SQL enabling natural language queries against sensitive banking data (risk exposures, transactions) in a traceable and compliant manner ([IBM Data & AI](https://medium.com/ibm-data-ai/ibm-watsonx-data-intelligence-metadata-enrichment-text-to-sql-bf03eef1451b)).

For fraud detection and AML, **Neo4j GraphAware Hume 3.3** introduces Agentic GraphRAG with source-traceable answers (Maestro Deep Read) and "Bring Your Own Data" to integrate CSVs into the investigation graph without coding ([Neo4j Blog](https://neo4j.com/blog/news/graphaware-hume-3-3/)). **AWS Neptune** secures multi-team graphs via Tag-Based Access Control (TBAC) for AML vs KYC segregation ([AWS Neptune Blog](https://aws.amazon.com/blogs/database/securing-multi-team-amazon-neptune-with-tag-based-access-control/)).

On the sovereignty front, **Microsoft Ignite 2026** announces Azure Foundry Local on Azure Local with confidential computing (AMD SEV-SNP, Intel TDX, confidential GPUs coming soon) to run AI agents (fraud, KYC, scoring) locally, ensuring data residency and DORA compliance ([Azure Blog](https://azure.microsoft.com/en-us/blog/from-sovereign-datacenters-to-the-factory-floor-azure-on-your-terms-at-microsoft-ignite-2026/)). **Meltwater** exemplifies the multi-tier Elasticsearch architecture (hot/warm/cold/vector) on Graviton4 for billions of documents with sub-second latency ([AWS Architecture Blog](https://aws.amazon.com/blogs/architecture/how-meltwater-boosted-elasticsearch-performance-with-aws-graviton4/)). **IBM Instana** provides AI agent observability via Task Hierarchy and Trajectory (ReAct: Thought/Action/Observation) to trace reasoning and detect anomalies ([IBM Cloud](https://medium.com/ibm-cloud/a-walkthrough-of-task-hierarchy-and-trajectory-in-instana-6d5ef8f92dd6)). Finally, **AWS AgentCore Memory** adds attribute-based filtering for large-scale agents (200 interactions, 5000 concurrent sessions) ([Off-by-none](https://offbynone.io/issues/371/)).

## 4. 💻 Developer Agent & Augmented Developer

This week confirms the scaling of autonomous software agents (SWE agents). **OpenAI GPT-6.3 Astra** excels on Terminal-Bench 4.1 with a cost per task divided by 10 and a "persistent reasoning" mode enabling 24h of autonomous work on complex refactorings ([Simon Willison](https://simonwillison.net/2026/Dec/11/gpt-63-astra/)). **JetBrains** details the integration of a RAG pipeline for semantic code search in Claude Code/Codex, with instruction files (CLAUDE.md), prefetch hooks and offline benchmarks to measure real gains ([JetBrains AI](https://blog.jetbrains.com/ai/2026/12/building-a-rag-pipeline-for-semantic-code-search-a-developer-diary-and-field-notes-2/)). Their **Mellum2.1 Instruct** model (MoE 12B/2.5B) offers 1.8x faster responses for simple agent tasks, ideal for local inference ([JetBrains AI](https://blog.jetbrains.com/ai/2026/11/mellum2-1-instruct-is-out-bringing-faster-answers-for-coding-agents/)).

CI/CD pipelines must adapt: **Stripe** produces over 1000 PRs merged by its "Minions" agents with 50,000 builds/week, requiring short feedback loops, content-based caching and DAGs for pipelines ([Refactoring.fm](https://refactoring.fm/p/how-ai-is-changing-cicd)). **Anthropic** explains how to maintain review quality while PR volume doubled every 45 days: automated triage of changes requiring human review, two-thirds reduction in reverts, 7x multiplication of delivered changes ([Claude Blog](https://claude.dev/blog/our-prs-doubled-every-45-days/)). They also warn against "agent harnesses" anti-patterns to secure Claude Code deployment in the enterprise ([Claude Blog](https://claude.dev/blog/unhobbling-agent-harnesses/)).

**Mozilla** used GPT-6 Cyber to find 146 bugs in Firefox in 3 weeks, with human validation of fixes (human-in-the-loop) ([OpenAI](https://openai.com/business/customer-stories/mozilla-firefox-security)). **Addy Osmani** warns about "agentic skill decay": without deliberate learning, developers lose their expertise by delegating too much to AI, weakening IS maintainability ([Addy Osmani](https://addyosmani.com/blog/agentic-skill-decay/)). On brownfield, he details strategies to deploy agents on legacy banking codebases without worsening technical debt ([Addy Osmani](https://addyosmani.com/blog/brownfield-agentic-engineering/)).

Supply chain security is critical: the **GitHub** incident of May 2026 (malicious Nx Console VS Code extension stealing an OAuth token and copying 4300 repositories) highlights the importance of credential rotation and access governance in DevSecOps environments ([GitHub Blog](https://blog.github.com/security/update-on-the-may-2026-github-security-incident/)). **Sourcegraph** offers AI queries to quickly detect applications vulnerable to CVE-2026-142748 (NemesIIS) targeting ASP.NET ([Sourcegraph](https://sourcegraph.com/blog/dotnet-framework-aspnet-cve-2026-142748-find-affected-apps)).

On evaluation, **Qodo** questions the measurement of false negatives in AI code reviews and the signal-to-noise ratio via GitHub ReviewBench ([Qodo](https://www.qodo.ai/blog/how-much-should-a-code-reviewer-say-qodo-on-githubs-reviewbench/)). **Martin Fowler** reports that high technical debt (CodeScene score 2.8 vs 9.7) increases the review cost by AI agents from 22 to 35%, with "Complex Method" and "Complex Conditional" being the most costly ([Martin Fowler](https://martinfowler.com/fragments/2026-11-20.html)). **Cursor** ($60M raise, Supermaven integration) consolidates the agentic IDE market, questioning the governance of generated code and vendor risk ([Cursor](https://cursor.com/blog/supermaven), [Cursor](https://cursor.com/blog/series-a)). Finally, **Cloudflare** open-sources Infire, its Rust inference engine optimized for GPU throughput and memory safety, supporting Kimi K2.5 and "Agent Swarm" ([Cloudflare](https://blog.cloudflare.com/open-sourcing-infire/)).

## 5. 🏦 AI & Banking Business Lines: Retail, Asset Management, CIB & Digital Assets

### Retail Banking
Large-scale **entity resolution** (blocking, matching, clustering) enables building reliable customer master data (Customer 360) and ensuring KYC/AML compliance by identifying the real entities behind multiple descriptions ([The Morning Paper](https://blog.acolyer.org/2020/12/14/entity-resolution/)). Real-time transactional fraud detection relies on graph architectures (Neptune/Neo4j) and inference models at 1M RPS as at Netflix ([Netflix Tech Blog](https://netflixtechblog.com/inference-in-netflixs-model-serving-from-classical-ml-to-llms-28ba6b9b08f1)). Real-time credit scoring leverages sovereign infrastructures (Azure Foundry Local) to process sensitive data on-premise with confidential computing ([Azure Blog](https://azure.microsoft.com/en-us/blog/from-sovereign-datacenters-to-the-factory-floor-azure-on-your-terms-at-microsoft-ignite-2026/)).

### Asset Management
Agentic GraphRAG (Neo4j Hume 3.3) enables querying unstructured documents (financial reports, earnings calls) with traceable answers, essential for automated synthesis and market sentiment analysis ([Neo4j Blog](https://neo4j.com/blog/news/graphaware-hume-3-3/)). Governed Text-to-SQL (IBM watsonx) democratizes access to structured data (portfolios, exposures) via natural language, with full auditability for ESG compliance and regulatory reporting ([IBM Data & AI](https://medium.com/ibm-data-ai/ibm-watsonx-data-intelligence-metadata-enrichment-text-to-sql-bf03eef1451b)).

### Corporate & Investment Banking (CIB)
Automated extraction and auditing of complex contracts (term sheets, prospectuses, 100-page T&Cs) by AI, as discussed by Martin Fowler, drastically reduce due diligence timelines ([Martin Fowler](https://martinfowler.com/fragments/2026-11-20.html)). Risk modeling and real-time derivatives pricing rely on decoupled inference architectures (Triton) and real-time data pipelines ([Netflix Tech Blog](https://netflixtechblog.com/inference-in-netflixs-model-serving-from-classical-ml-to-llms-28ba6b9b08f1)). Market surveillance and market abuse detection use data graphs (Neptune TBAC) to trace relationships between entities ([AWS Neptune Blog](https://aws.amazon.com/blogs/database/securing-multi-team-amazon-neptune-with-tag-based-access-control/)).

### Digital Assets & Crypto
**Bruce Schneier** describes "address poisoning" scams (look-alike addresses) that diverted $89M in USDT over 3 years, highlighting the importance of proactive on-chain monitoring and rigorous address verification for institutional custody ([Bruce Schneier](https://www.schneier.com/blog/archives/2026/12/stealing-cryptocurrency-using-look-alike-addresses.html)). MiCA compliance and the Travel Rule require automated reporting infrastructures and on-chain anomaly detection, with deterministic guardrails for DeFi liquidity risk management.

## 📊 Technical Infographic of the Week

![IBM watsonx.data Intelligence: Text-to-SQL Architecture with Semantic Metadata Enrichment](https://cdn-images-1.medium.com/max/1024/1*oLp0hUImLEn__rp5nDmLmA.png)

**Analysis for a major banking group:**
This architecture illustrates the **Semantic Layer + Governed Text-to-SQL** pattern, critical for our compliance challenges. Key components include:
- **The ingestion layer**: connection to DB2 sources (core banking, risk, transactions) via secure connectors.
- **Semantic enrichment**: application of business terms, descriptions, and quality scores to metadata (Metadata Enrichment), creating a shared business "dictionary" between IT and business teams.
- **The Text-to-SQL engine**: natural language translation into optimized SQL queries, with a governance layer (audit logs, masking of sensitive data based on entitlements).
- **The FastAPI layer**: secure exposure of the service to AI agents or business interfaces (KYC chatbot, risk copilot).

**Operational stakes:** This architecture enables the deployment of reliable AI agents on our sensitive banking data without directly exposing complex technical schemas. Governance is built in from the design phase (GDPR, query auditability). For scaling on IBM Cloud, attention must be paid to metadata enrichment latency on large volumes and to caching semantic embeddings.

*Source: [IBM Data & AI - watsonx.data Intelligence](https://medium.com/ibm-data-ai/ibm-watsonx-data-intelligence-metadata-enrichment-text-to-sql-bf03eef1451b)*

## 🗺️ Strategic Map (Wardley Map) of the Week

![Wardley Map - Pedagogical example of the tea shop by Simon Wardley](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgdDK7_kvC0fkbYJNouIDIUHo0yfvBugq5bKMmUxavEs3YKYzMNHZok1ibhTtU4jGlaRGeElExA0dVfmajAKTQHNdZJFaQbzx3RgYnMX3z2I0q9KX5ITL5ViB6f6LoXYv2aCslodOxxKJXmZdq0EeL6TBFMWUO-frYqS-M3UDfMe5JgLiodljA1Rg/w400-h145/map04.png)

**Strategic analysis using the Wardley methodology:**
This map illustrates the vertical value chain (from the user need "drink tea" at the top, down to infrastructure components at the bottom) and the horizontal evolution axis (Genesis on the left → Commodity on the right).

- **Value chain**: We see how the business need decomposes into components (water, kettle, cup, tea) down to basic utilities (electricity, running water).
- **Evolution**: Components on the left (Genesis/Custom) are where differentiation is possible (e.g., a custom kettle for a specific tea), while those on the right (Commodity) must be standardized (e.g., electricity, water).
- **Banking application**: In our IS, LLM inference is rapidly moving toward commodity (open-source models, standardized APIs), while the business semantic layer (banking ontologies, compliance rules) remains "Custom" and constitutes our differentiation. Wardley Maps help us decide where to invest (genesis/custom components) and where to buy (commodity cloud, managed services such as ELB Envoy or OpenSearch).

*Source: [Simon Wardley - A good enough map](https://blog.gardeviance.org/2024/02/a-good-enough-map.html)*

## 🚀 Pilot Projects to Launch Within 3 Months

### Project 1: Secure Developer Agent on Legacy Codebase (Brownfield)
- **Objective**: Validate that an SWE agent (Claude Code/Codex) can refactor a critical legacy module (e.g., credit risk calculation) without degrading quality or security, with enhanced human governance.
- **Team scope**: 10 people — 3 senior backend devs, 2 frontend devs, 1 IS architect, 1 CISO, 1 risk business PO, 1 data engineer, 1 DevOps.
- **Duration & Milestones**:
  - **M1**: Deployment of secure agent harness (Anthropic anti-patterns), integration of semantic code search RAG on the repo, definition of guardrails (non-regression tests, AI + human review).
  - **M2**: First refactoring sprint on an isolated module, measurement of "code health" (CodeScene) before/after, prompt tuning (CLAUDE.md).
  - **M3**: Extension to a second module, assessment of generated technical debt, compliance report (auditability of AI-generated code).
- **Success criteria**: 30% reduction in development time on the target module; revert rate < 2%; CodeScene score maintained or improved; 100% of PRs reviewed by both human + AI.
- **Risks**: Agentic skill decay (loss of developer skills) → mitigation through systematic reviews and weekly retrospectives; Sensitive code leakage to the model → mitigation through local inference (Mellum2.1) or sovereign environment (Azure Foundry Local).

### Project 2: Semantic Code Search RAG on Application Portfolio
- **Objective**: Deploy a semantic search engine (JetBrains Air Context type) on our application monolith to accelerate legacy code understanding by new developers and agents.
- **Team scope**: 8 people — 2 backend devs, 1 data engineer (vector DB), 1 architect, 1 PO, 2 business "ambassador" developers, 1 security expert.
- **Duration & Milestones**:
  - **M1**: Vector indexing (Git-aware Merkle-tree) of a business domain (e.g., payments), setup of prefetch hooks.
  - **M2**: Integration into the IDE (VS Code/Cursor) with agent instructions (AGENTS.md), offline benchmarks (number of turns, latency, cost).
  - **M3**: Extension to 3 additional domains, measurement of productivity gain (function lookup time).
- **Success criteria**: 40% reduction in code information search time; adoption rate > 70% of devs in scope; 0 data leakage incidents.
- **Risks**: Agent hallucinations on code → mitigation through systematic source verification (file/line citations); Indexing cost → mitigation through incremental indexing.

### Project 3: GraphRAG for AML Compliance Investigation
- **Objective**: Validate Agentic GraphRAG (Neo4j Hume or Neptune) to accelerate fraud/AML investigations with traceable and regulatorily defensible answers.
- **Team scope**: 10 people — 2 data engineers (graph DB), 2 AML compliance analysts, 1 data architect, 1 compliance CISO, 1 legal PO, 2 developers, 1 fraud expert.
- **Duration & Milestones**:
  - **M1**: Graph modeling (entities, transactions, relationships) on a sample of anonymized data, setup of TBAC (tag-based access control).
  - **M2**: Deployment of GraphRAG agent with "Bring Your Own Data" (fast CSV integration), answer traceability tests (down to the source).
  - **M3**: Real investigation case (synthetic data), investigation time measurement vs manual process, legal validation of explainability.
- **Success criteria**: 50% reduction in AML investigation time; 100% of answers traceable to source data; compliance validated by internal compliance (DORA, auditability).
- **Risks**: Bias in graph data → mitigation through regular algorithm audits; Sensitive data exposure → mitigation through encryption at rest and strict TBAC.

### Project 4: Hybrid Bare-Metal/Cloud FinOps for AI Workloads
- **Objective**: Evaluate the Railway model (owned racks + rented cloud) for our AI inference workloads to optimize cost per generated token.
- **Team scope**: 8 people — 2 infra architects, 1 FinOps, 1 data scientist (ML), 1 CISO, 1 IT procurement manager, 2 DevOps, 1 platform PO.
- **Duration & Milestones**:
  - **M1**: Audit of current inference costs (public cloud), TCO calculation bare-metal vs cloud for our models (GPU).
  - **M2**: Setup of a workload placement orchestrator (cost/latency decision rules), test on a non-critical model.
  - **M3**: Extension to a critical model (developer assistant), measurement of realized savings and latency.
- **Success criteria**: 30-40% reduction in inference cost on the tested scope; latency maintained < 200ms; availability > 99.9%.
- **Risks**: Operational complexity of hybrid → mitigation through orchestration automation; Risk of bare-metal underutilization → mitigation through predictable workloads (batch) on bare-metal, burst on cloud.

## 🏢 Real-World Projects at Scale

### Railway: Bare-Metal Cloud at Scale with 48 People
- **Category**: IS Rationalization & Simplification
- **Context & Initial Bottleneck**: Delivering a high-performance, cost-effective PaaS to 5 million users without the exponential costs of pure public cloud.
- **Architecture & Deployment**: Hybrid infrastructure (owned bare-metal racks supplemented by leased cloud capacity), custom orchestrator deciding workload placement based on cost and latency. Lean team of 48 employees.
- **Quantified Impact & Results**: Infrastructure cost reduced by several multiples vs. pure cloud; ability to serve 5M users with a lean team; proof that bare-metal remains relevant for predictable workloads.
- **Public Reference**: [The Pragmatic Engineer - Building a bare-metal cloud provider with 48 people](https://newsletter.pragmaticengineer.com/p/building-a-bare-metal-cloud-provider)

### Netflix: Unified Inference Platform at 1M RPS
- **Category**: Scalable Architecture & Software Engineering
- **Context & Initial Bottleneck**: Moving from in-JVM execution to an externalized inference service supporting classical ML, deep learning, and LLMs at very large scale.
- **Architecture & Deployment**: Triton Inference Server + Open Inference Protocol, decoupled out-of-process architecture, end-to-end workflow (context collection, feature encoding, inference, post-processing). ~1 million requests/second, hundreds of model types.
- **Quantified Impact & Results**: Latency optimized for real-time use cases (content ranking, fraud detection); linear scalability; governance of versioned models (single artifact).
- **Public Reference**: [Netflix Tech Blog - Inference in Netflix's Model Serving](https://netflixtechblog.com/inference-in-netflixs-model-serving-from-classical-ml-to-llms-28ba6b9b08f1)

### Neo4j GraphAware Hume 3.3: Agentic GraphRAG for Financial Compliance
- **Category**: Data & Agentic AI
- **Context & Initial Bottleneck**: Enabling AML/fraud analysts to query unstructured data and complex graphs with traceable, regulatorily defensible answers.
- **Architecture & Deployment**: Maestro Deep Read (Agentic GraphRAG), "Bring Your Own Data" feature (visual no-code CSV integration), 13 architecture patterns for investigation workflows. GraphAware Financial Crime Intelligence solution deployed in production.
- **Quantified Impact & Results**: Accelerated financial investigations; 100% traceable answers back to the source (explainability required by regulators); democratization of data analysis (autonomous analysts without waiting on data engineers).
- **Public Reference**: [Neo4j Developer Blog - GraphAware Hume 3.3](https://neo4j.com/blog/news/graphaware-hume-3-3/)

### Anthropic: AI Code Review at Scale (PRs Doubling Every 45 Days)
- **Category**: Developer Agent & Augmented Developer
- **Context & Initial Bottleneck**: Maintaining code quality and security while Pull Request volume doubled every 45 days thanks to Claude Code, under strict compliance requirements.
- **Architecture & Deployment**: Intelligent automation of triaging changes requiring human review, SWE agents for code generation, systematic human-in-the-loop. Enterprise-wide deployment (thousands of developers).
- **Quantified Impact & Results**: Reverts reduced by two-thirds (-66%); 7x increase in the number of changes shipped; quality maintained despite the explosion in AI-generated code volume.
- **Public Reference**: [Claude Developer Blog - Our PRs doubled every 45 days](https://claude.dev/blog/our-prs-doubled-every-45-days/)

### Bajaj General Insurance: Sub-Second Observability on 15 TB of Logs
- **Category**: AI & Banking/Insurance Business - Observability
- **Context & Initial Bottleneck**: 40-60 second latency for log search on self-managed PostgreSQL/Redis, SPOF on the custom correlation API, high MTTR during incidents.
- **Architecture & Deployment**: Migration to Amazon OpenSearch Service with multi-tier architecture (hot/warm/cold), automatic tiered storage, ECS for microservices. 15 TB of data, latency < 1 second.
- **Quantified Impact & Results**: Drastic MTTR reduction; cost optimization via tiering; SPOF elimination; improved real-time anomaly detection (fraud, incidents).
- **Public Reference**: [AWS Architecture Blog - Bajaj General Insurance OpenSearch](https://aws.amazon.com/blogs/architecture/how-bajaj-general-insurance-achieved-sub-second-log-search-with-amazon-opensearch-service/)

---

**💬 Discussion Starter:** As autonomous agents (SWE agents) begin producing more code than humans in some teams, how should BNP Paribas structure governance to ensure velocity does not come at the expense of technical debt and security — and what role does the enterprise architect play in this new "human-machine" equation?
