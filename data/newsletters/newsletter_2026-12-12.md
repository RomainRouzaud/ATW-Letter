# 🚀 **Veille Tech S50 : Agents autonomes, cloud souverain et la dette technique sous le feu des projecteurs**

Cette semaine marque un tournant : l'IA agentique ne se contente plus d'assister le développeur, elle transforme radicalement nos pipelines CI/CD, nos stratégies d'infrastructure (du bare-metal au cloud souverain) et nos obligations de gouvernance. Entre l'annonce de modèles capables de raisonner 24h d'affilée, les incidents de supply chain ciblant les outils de codage IA, et la pression réglementaire (DORA, EU AI Act, MiCA), la DSI bancaire fait face à une accélération sans précédent. Voici notre décryptage stratégique.

## 1. 🔄 Rationalisation & Simplification du SI

La rationalisation n'est plus une option : elle devient une condition de survie économique. **Railway** démontre qu'avec seulement 48 employés, on peut servir 5 millions d'utilisateurs en combinant racks bare-metal propriétaires et capacité cloud louée, pilotés par un orchestrateur intelligent qui décide du placement des workloads selon les coûts ([lire l'article](https://newsletter.pragmaticengineer.com/p/building-a-bare-metal-cloud-provider)). Cette approche hybride "FinOps native" nous interpelle directement sur nos propres stratégies d'hébergement.

Côté observabilité, **Bajaj General Insurance** a réduit la latence de recherche de logs de 40-60 secondes à moins d'une seconde sur 15 To de données en migrant vers Amazon OpenSearch Service avec tiered storage, éliminant un SPOF critique ([AWS Architecture Blog](https://aws.amazon.com/blogs/architecture/how-bajaj-general-insurance-achieved-sub-second-log-search-with-amazon-opensearch-service/)). **Capital One** pousse la standardisation avec OpenTelemetry pour découpler la collecte de télémétrie de sa visualisation, évitant le vendor lock-in sur l'ensemble du SI distribué ([Capital One Tech](https://medium.com/capital-one-tech/centralized-observability-with-opentelemetry-e2ac6ad5a998)).

AWS facilite la rationalisation des architectures service mesh avec **ELB for Envoy** en GA : patching managé, isolation Nitro dans le VPC client, tout en conservant la configuration xDS ([InfoQ](https://www.infoq.com/news/2026/12/elb-envoy-generally-available/)). Enfin, **GitHub** détaille sa migration vers Azure multi-région (46 bases MySQL primaires transférées, clusters Kubernetes >1000 nœuds) avec des stratégies de load shedding par priorité et des exercices DR en 4 minutes 40 ([GitHub Engineering](https://blog.github.com/news-insights/company-news/github-availability-report-november-2026/)).

## 2. 🏗️ Architecture Évolutive & Ingénierie Logicielle

**Simon Wardley** nous rappelle via ses Wardley Maps que la stratégie d'architecture doit s'appuyer sur la cartographie de l'évolution des composants (Genèse → Commodity) pour décider où investir et où commoditiser ([Better for Less](https://medium.com/wardleymaps/better-for-less-58fe8c0a3aaa), [A good enough map](https://blog.gardeviance.org/2024/02/a-good-enough-map.html)). Cette approche dénonce les anti-patterns de l'outsourcing massif par LOTs et du change control coûteux.

Pour la modélisation métier, le **Domain-Driven Design** (Bounded Contexts, Ubiquitous Language) reste essentiel pour aligner le code sur les règles métier bancaires complexes, indépendamment de l'architecture monolithique ou microservices ([ByteByteGo](https://blog.bytebytego.com/p/domain-driven-design-ddd-demystified-182)). Sur la cohérence des données distribuées, **ByteByteGo** propose une cartographie complète des modèles (eventual, causal, linearizability) pour arbitrer entre cohérence forte (soldes de comptes) et relaxée (analytics) ([The Full Spectrum Of Data Consistency Models](https://blog.bytebytego.com/p/the-full-spectrum-of-data-consistency)).

**Capital One** détaille son architecture par cellules (cell-based) pour les workloads de calcul distribué long (Ray, Spark) avec gestion du drainage et checkpointing multi-AZ ([Capital One Tech](https://medium.com/capital-one-tech/cell-architecture-for-distributed-compute-79ef14a94a33)). **Netflix** externalise son inférence via Triton Inference Server et le protocole Open Inference Protocol, traitant 1 million de requêtes/seconde sur des centaines de types de modèles (ML classique à LLM) dans une architecture découplée de la JVM ([Netflix Tech Blog](https://netflixtechblog.com/inference-in-netflixs-model-serving-from-classical-ml-to-llms-28ba6b9b08f1)). Enfin, **Cloudflare** anticipe la migration urgente vers la cryptographie post-quantique (PQC) d'ici janvier 2027 pour les certificats TLS, suite aux failles mathématiques découvertes par IA dans P-256 ([Cloudflare Blog](https://blog.cloudflare.com/pq-your-domain/)).

## 3. 🧠 Data & Agentic AI

La gouvernance des données rencontre l'IA générative avec **IBM watsonx.data Intelligence** : enrichissement sémantique des métadonnées DB2 et Text-to-SQL permettant d'interroger en langage naturel des données bancaires sensibles (expositions de risque, transactions) de manière traçable et conforme ([IBM Data & AI](https://medium.com/ibm-data-ai/ibm-watsonx-data-intelligence-metadata-enrichment-text-to-sql-bf03eef1451b)).

Pour la détection de fraude et AML, **Neo4j GraphAware Hume 3.3** introduit l'Agentic GraphRAG avec réponses traçables jusqu'à la source (Maestro Deep Read) et "Bring Your Own Data" pour intégrer des CSV dans le graphe d'investigation sans coder ([Neo4j Blog](https://neo4j.com/blog/news/graphaware-hume-3-3/)). **AWS Neptune** sécurise les graphes multi-équipes via Tag-Based Access Control (TBAC) pour la ségrégation AML vs KYC ([AWS Neptune Blog](https://aws.amazon.com/blogs/database/securing-multi-team-amazon-neptune-with-tag-based-access-control/)).

Côté souveraineté, **Microsoft Ignite 2026** annonce Azure Foundry Local sur Azure Local avec confidential computing (AMD SEV-SNP, Intel TDX, GPUs confidentiels à venir) pour exécuter des agents IA (fraude, KYC, scoring) en local, garantissant résidence des données et conformité DORA ([Azure Blog](https://azure.microsoft.com/en-us/blog/from-sovereign-datacenters-to-the-factory-floor-azure-on-your-terms-at-microsoft-ignite-2026/)). **Meltwater** illustre l'architecture multi-tiers Elasticsearch (hot/warm/cold/vector) sur Graviton4 pour des milliards de documents avec latence sub-seconde ([AWS Architecture Blog](https://aws.amazon.com/blogs/architecture/how-meltwater-boosted-elasticsearch-performance-with-aws-graviton4/)). **IBM Instana** offre l'observabilité des agents IA via Task Hierarchy et Trajectory (ReAct : Thought/Action/Observation) pour tracer le raisonnement et détecter les anomalies ([IBM Cloud](https://medium.com/ibm-cloud/a-walkthrough-of-task-hierarchy-and-trajectory-in-instana-6d5ef8f92dd6)). Enfin, **AWS AgentCore Memory** ajoute le filtrage par attributs pour les agents à grande échelle (200 interactions, 5000 sessions concurrentes) ([Off-by-none](https://offbynone.io/issues/371/)).

## 4. 💻 Agent Développeur & Développeur Augmenté

Cette semaine confirme le passage à l'échelle des agents logiciels autonomes (SWE agents). **OpenAI GPT-6.3 Astra** excelle sur Terminal-Bench 4.1 avec un coût par tâche divisé par 10 et un mode "persistent reasoning" permettant 24h de travail autonome sur des refactorisations complexes ([Simon Willison](https://simonwillison.net/2026/Dec/11/gpt-63-astra/)). **JetBrains** détaille l'intégration d'un RAG pipeline pour la recherche sémantique de code dans Claude Code/Codex, avec fichiers d'instructions (CLAUDE.md), hooks de prefetch et benchmarks offline pour mesurer les gains réels ([JetBrains AI](https://blog.jetbrains.com/ai/2026/12/building-a-rag-pipeline-for-semantic-code-search-a-developer-diary-and-field-notes-2/)). Leur modèle **Mellum2.1 Instruct** (MoE 12B/2.5B) offre des réponses 1,8x plus rapides pour les tâches d'agent simples, idéal pour l'inférence locale ([JetBrains AI](https://blog.jetbrains.com/ai/2026/11/mellum2-1-instruct-is-out-bringing-faster-answers-for-coding-agents/)).

Les pipelines CI/CD doivent s'adapter : **Stripe** produit plus de 1000 PR fusionnées par ses agents "Minions" avec 50 000 builds/semaine, nécessitant des boucles de feedback courtes, du caching content-based et des DAG pour pipelines ([Refactoring.fm](https://refactoring.fm/p/how-ai-is-changing-cicd)). **Anthropic** explique comment maintenir la qualité de revue alors que le volume de PR doublait tous les 45 jours : tri automatisé des modifications nécessitant une revue humaine, réduction des reverts des deux tiers, multiplication par 7 des changements livrés ([Claude Blog](https://claude.dev/blog/our-prs-doubled-every-45-days/)). Ils mettent aussi en garde contre les anti-patterns des "agent harnesses" pour sécuriser le déploiement de Claude Code en entreprise ([Claude Blog](https://claude.dev/blog/unhobbling-agent-harnesses/)).

**Mozilla** a utilisé GPT-6 Cyber pour trouver 146 bugs dans Firefox en 3 semaines, avec validation humaine des correctifs (human-in-the-loop) ([OpenAI](https://openai.com/business/customer-stories/mozilla-firefox-security)). **Addy Osmani** alerte sur l'"agentic skill decay" : sans apprentissage délibéré, les développeurs perdent leur expertise en déléguant trop à l'IA, fragilisant la maintenabilité du SI ([Addy Osmani](https://addyosmani.com/blog/agentic-skill-decay/)). Sur le brownfield, il détaille les stratégies pour déployer des agents sur des codebases legacy bancaires sans aggraver la dette technique ([Addy Osmani](https://addyosmani.com/blog/brownfield-agentic-engineering/)).

La sécurité de la chaîne d'approvisionnement est critique : l'incident **GitHub** de mai 2026 (extension VS Code malveillante Nx Console volant un token OAuth et copiant 4300 dépôts) souligne l'importance de la rotation des credentials et de la gouvernance des accès dans les environnements DevSecOps ([GitHub Blog](https://blog.github.com/security/update-on-the-may-2026-github-security-incident/)). **Sourcegraph** propose des requêtes IA pour détecter rapidement les applications vulnérables à la CVE-2026-142748 (NemesIIS) ciblant ASP.NET ([Sourcegraph](https://sourcegraph.com/blog/dotnet-framework-aspnet-cve-2026-142748-find-affected-apps)).

Sur l'évaluation, **Qodo** interroge la mesure des faux négatifs dans les revues de code IA et l'équilibre signal/bruit via GitHub ReviewBench ([Qodo](https://www.qodo.ai/blog/how-much-should-a-code-reviewer-say-qodo-on-githubs-reviewbench/)). **Martin Fowler** rapporte qu'une dette technique élevée (CodeScene score 2.8 vs 9.7) augmente le coût de revue par agents IA de 22 à 35%, les "Complex Method" et "Complex Conditional" étant les plus coûteux ([Martin Fowler](https://martinfowler.com/fragments/2026-11-20.html)). **Cursor** (levée de 60M$, intégration de Supermaven) consolide le marché des IDEs agentiques, interrogeant la gouvernance du code généré et le vendor risk ([Cursor](https://cursor.com/blog/supermaven), [Cursor](https://cursor.com/blog/series-a)). Enfin, **Cloudflare** open-source Infire, son moteur d'inférence en Rust optimisé pour le débit GPU et la sécurité mémoire, supportant Kimi K2.5 et les "Agent Swarm" ([Cloudflare](https://blog.cloudflare.com/open-sourcing-infire/)).

## 5. 🏦 IA & Métiers Bancaires : Retail, Asset Management, CIB & Digital Assets

### Retail Banking (Banque de détail)
L'**entity resolution** à grande échelle (blocking, matching, clustering) permet de construire des référentiels clients fiables (Customer 360) et d'assurer la conformité KYC/AML en identifiant les entités réelles derrière des descriptions multiples ([The Morning Paper](https://blog.acolyer.org/2020/12/14/entity-resolution/)). La détection de fraude transactionnelle temps réel s'appuie sur des architectures graph (Neptune/Neo4j) et des modèles d'inférence à 1M RPS comme chez Netflix ([Netflix Tech Blog](https://netflixtechblog.com/inference-in-netflixs-model-serving-from-classical-ml-to-llms-28ba6b9b08f1)). Le scoring crédit temps réel bénéficie des infrastructures souveraines (Azure Foundry Local) pour traiter des données sensibles on-premise avec confidential computing ([Azure Blog](https://azure.microsoft.com/en-us/blog/from-sovereign-datacenters-to-the-factory-floor-azure-on-your-terms-at-microsoft-ignite-2026/)).

### Asset Management (Gestion d'actifs)
L'Agentic GraphRAG (Neo4j Hume 3.3) permet d'interroger des documents non structurés (rapports financiers, earnings calls) avec des réponses traçables, essentiel pour la synthèse automatique et l'analyse de sentiment de marché ([Neo4j Blog](https://neo4j.com/blog/news/graphaware-hume-3-3/)). Le Text-to-SQL gouverné (IBM watsonx) démocratise l'accès aux données structurées (portefeuilles, expositions) via langage naturel, avec auditabilité complète pour la conformité ESG et le reporting réglementaire ([IBM Data & AI](https://medium.com/ibm-data-ai/ibm-watsonx-data-intelligence-metadata-enrichment-text-to-sql-bf03eef1451b)).

### Corporate & Investment Banking (CIB / Banque de Financement et d'Investissement)
L'extraction et l'audit automatisés de contrats complexes (term sheets, prospectus, CGU de 100 pages) par IA, comme évoqué par Martin Fowler, réduisent drastiquement les délais de due diligence ([Martin Fowler](https://martinfowler.com/fragments/2026-11-20.html)). La modélisation des risques et le pricing de dérivés en temps réel s'appuient sur des architectures d'inférence découplées (Triton) et des pipelines de données temps réel ([Netflix Tech Blog](https://netflixtechblog.com/inference-in-netflixs-model-serving-from-classical-ml-to-llms-28ba6b9b08f1)). La surveillance des marchés et la détection d'abus de marché utilisent des graphes de données (Neptune TBAC) pour tracer les relations entre entités ([AWS Neptune Blog](https://aws.amazon.com/blogs/database/securing-multi-team-amazon-neptune-with-tag-based-access-control/)).

### Digital Assets & Crypto
**Bruce Schneier** décrit l'arnaque par "address poisoning" (adresses look-alike) ayant détourné 89M$ d'USDT sur 3 ans, soulignant l'importance de la surveillance on-chain proactive et de la vérification rigoureuse des adresses pour la custody institutionnelle ([Bruce Schneier](https://www.schneier.com/blog/archives/2026/12/stealing-cryptocurrency-using-look-alike-addresses.html)). La conformité MiCA et le Travel Rule nécessitent des infrastructures de reporting automatisé et de détection d'anomalies on-chain, avec des garde-fous déterministes pour la gestion des risques de liquidité DeFi.

## 📊 L'Infographie Technique de la Semaine

![IBM watsonx.data Intelligence : Architecture Text-to-SQL avec enrichissement sémantique des métadonnées](https://cdn-images-1.medium.com/max/1024/1*oLp0hUImLEn__rp5nDmLmA.png)

**Analyse pour un grand groupe bancaire :**
Cette architecture illustre le pattern **Semantic Layer + Text-to-SQL gouverné**, critique pour nos enjeux de conformité. On y distingue :
- **La couche d'ingestion** : connexion aux sources DB2 (core banking, risque, transactions) via des connecteurs sécurisés.
- **L'enrichissement sémantique** : application de termes métier, descriptions et scores de qualité sur les métadonnées (Metadata Enrichment), créant un "dictionnaire" métier partagé entre IT et métiers.
- **Le moteur Text-to-SQL** : traduction du langage naturel en requêtes SQL optimisées, avec couche de gouvernance (audit logs, masquage des données sensibles selon les habilitations).
- **L'API FastAPI** : exposition sécurisée du service aux agents IA ou aux interfaces métier (chatbot KYC, copilote risque).

**Enjeux opérationnels :** Cette architecture permet de déployer des agents IA fiables sur nos données bancaires sensibles sans exposer directement les schémas techniques complexes. La gouvernance est intégrée dès la conception (RGPD, auditabilité des requêtes). Pour le passage à l'échelle sur IBM Cloud, il faudra veiller à la latence de l'enrichissement des métadonnées sur de gros volumes et à la mise en cache des embeddings sémantiques.

*Source : [IBM Data & AI - watsonx.data Intelligence](https://medium.com/ibm-data-ai/ibm-watsonx-data-intelligence-metadata-enrichment-text-to-sql-bf03eef1451b)*

## 🗺️ La Carte Stratégique (Wardley Map) de la Semaine

![Wardley Map - Exemple pédagogique du salon de thé par Simon Wardley](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgdDK7_kvC0fkbYJNouIDIUHo0yfvBugq5bKMmUxavEs3YKYzMNHZok1ibhTtU4jGlaRGeElExA0dVfmajAKTQHNdZJFaQbzx3RgYnMX3z2I0q9KX5ITL5ViB6f6LoXYv2aCslodOxxKJXmZdq0EeL6TBFMWUO-frYqS-M3UDfMe5JgLiodljA1Rg/w400-h145/map04.png)

**Analyse stratégique selon la méthodologie Wardley :**
Cette carte illustre la chaîne de valeur verticale (du besoin utilisateur "boire du thé" en haut, aux composants d'infrastructure en bas) et l'axe horizontal d'évolution (Genèse à gauche → Commodité à droite).

- **Chaîne de valeur** : On voit comment le besoin métier se décompose en composants (eau, bouilloire, tasse, thé) jusqu'aux utilités de base (électricité, eau courante).
- **Évolution** : Les composants à gauche (Genèse/Sur mesure) sont ceux où on peut différencier (ex: une bouilloire custom pour un thé spécifique), tandis que ceux à droite (Commodity) doivent être standardisés (ex: l'électricité, l'eau).
- **Application bancaire** : Dans notre SI, l'inférence LLM évolue rapidement vers la commodité (modèles open-source, API standardisées), tandis que la couche sémantique métier (ontologies bancaires, règles de conformité) reste en "Sur mesure" et constitue notre différenciation. Les Wardley Maps nous aident à décider où investir (composants genèse/custom) et où acheter (commodity cloud, services managés comme ELB Envoy ou OpenSearch).

*Source : [Simon Wardley - A good enough map](https://blog.gardeviance.org/2024/02/a-good-enough-map.html)*

## 🚀 Projets Pilotes à Lancer sous 3 Mois

### Projet 1 : Agent Développeur Sécurisé sur Codebase Legacy (Brownfield)
- **Objectif** : Valider qu'un agent SWE (Claude Code/Codex) peut refactorer un module legacy critique (ex: calcul de risque crédit) sans dégrader la qualité ni la sécurité, avec gouvernance humaine renforcée.
- **Périmètre équipe** : 10 personnes — 3 devs backend seniors, 2 devs front, 1 architecte SI, 1 RSSI, 1 PO métier risque, 1 data engineer, 1 DevOps.
- **Durée & Jalons** :
  - **M1** : Mise en place de l'agent harness sécurisé (anti-patterns Anthropic), intégration RAG semantic code search sur le repo, définition des garde-fous (tests de non-régression, revue IA + humaine).
  - **M2** : Premier sprint de refactoring sur un module isolé, mesure du "code health" (CodeScene) avant/après, ajustement des prompts (CLAUDE.md).
  - **M3** : Extension à un deuxième module, évaluation de la dette technique générée, rapport de conformité (auditabilité du code IA).
- **Critères de succès** : Réduction de 30% du temps de développement sur le module cible ; taux de reverts < 2% ; score CodeScene maintenu ou amélioré ; 100% des PR revues par humain + IA.
- **Risques** : Agentic skill decay (perte de compétences des devs) → mitigation par revues systématiques et rétrospectives hebdomadaires ; Fuite de code sensible vers le modèle → mitigation par inférence locale (Mellum2.1) ou environnement souverain (Azure Foundry Local).

### Projet 2 : Semantic Code Search RAG sur Patrimoine Applicatif
- **Objectif** : Déployer un moteur de recherche sémantique (type JetBrains Air Context) sur notre monolithe applicatif pour accélérer la compréhension du code legacy par les nouveaux développeurs et les agents.
- **Périmètre équipe** : 8 personnes — 2 devs backend, 1 data engineer (vector DB), 1 archi, 1 PO, 2 développeurs "ambassadeurs" métier, 1 expert sécurité.
- **Durée & Jalons** :
  - **M1** : Indexation vectorielle (Merkle-tree Git-aware) d'un domaine métier (ex: paiements), mise en place des hooks de prefetch.
  - **M2** : Intégration dans l'IDE (VS Code/Cursor) avec instructions agent (AGENTS.md), benchmarks offline (nombre de tours, latence, coût).
  - **M3** : Extension à 3 domaines supplémentaires, mesure du gain de productivité (temps de recherche d'une fonction).
- **Critères de succès** : Réduction de 40% du temps de recherche d'information dans le code ; taux d'adoption > 70% des devs du périmètre ; 0 incident de fuite de données.
- **Risques** : Hallucinations de l'agent sur le code → mitigation par vérification systématique des sources (citations de fichiers/lignes) ; Coût de l'indexation → mitigation par indexation incrémentale.

### Projet 3 : GraphRAG pour Investigation Conformité AML
- **Objectif** : Valider l'Agentic GraphRAG (Neo4j Hume ou Neptune) pour accélérer les enquêtes de fraude/AML avec réponses traçables et défendables réglementairement.
- **Périmètre équipe** : 10 personnes — 2 data engineers (graph DB), 2 analystes conformité AML, 1 archi data, 1 RSSI conformité, 1 PO juridique, 2 développeurs, 1 expert fraude.
- **Durée & Jalons** :
  - **M1** : Modélisation du graphe (entités, transactions, relations) sur un échantillon de données anonymisées, mise en place du TBAC (tag-based access control).
  - **M2** : Déploiement de l'agent GraphRAG avec "Bring Your Own Data" (intégration CSV rapide), tests de traçabilité des réponses (jusqu'à la source).
  - **M3** : Cas réel d'investigation (données synthétiques), mesure du temps d'enquête vs processus manuel, validation juridique de l'explicabilité.
- **Critères de succès** : Réduction de 50% du temps d'investigation AML ; 100% des réponses traçables jusqu'aux données sources ; conformité validée par la conformité interne (DORA, auditabilité).
- **Risques** : Biais dans les données du graphe → mitigation par audit régulier des algorithmes ; Exposition de données sensibles → mitigation par chiffrement au repos et TBAC strict.

### Projet 4 : FinOps Hybride Bare-Metal/Cloud pour Workloads IA
- **Objectif** : Évaluer le modèle Railway (racks propriétaires + cloud loué) pour nos workloads d'inférence IA afin d'optimiser le coût par token généré.
- **Périmètre équipe** : 8 personnes — 2 architectes infra, 1 FinOps, 1 data scientist (ML), 1 RSSI, 1 responsable achats IT, 2 DevOps, 1 PO plateforme.
- **Durée & Jalons** :
  - **M1** : Audit des coûts actuels d'inférence (cloud public), calcul du TCO bare-metal vs cloud pour nos modèles (GPU).
  - **M2** : Mise en place d'un orchestrateur de placement des workloads (règles de décision coût/latence), test sur un modèle non critique.
  - **M3** : Extension à un modèle critique (assistant développeur), mesure des économies réalisées et de la latence.
- **Critères de succès** : Réduction de 30-40% du coût d'inférence sur le périmètre testé ; latence maintenue < 200ms ; disponibilité > 99.9%.
- **Risques** : Complexité opérationnelle du hybride → mitigation par automatisation de l'orchestration ; Risque de sous-utilisation du bare-metal → mitigation par workloads prévisibles (batch) sur bare-metal, burst sur cloud.

## 🏢 Projets Réels Passés à l'Échelle

### Railway : Cloud Bare-Metal à l'échelle avec 48 personnes
- **Catégorie** : Rationalisation & Simplification du SI
- **Contexte & Verrou Initial** : Fournir un PaaS performant et économique à 5 millions d'utilisateurs sans les coûts exponentiels du cloud public pur.
- **Architecture & Déploiement** : Infrastructure hybride (racks bare-metal propriétaires complétés par capacité cloud louée), orchestrateur custom décidant du placement des workloads selon les coûts et la latence. Équipe lean de 48 employés.
- **Impact Chiffré & Résultats** : Coût d'infrastructure divisé par plusieurs facteurs vs cloud pur ; capacité à servir 5M d'utilisateurs avec une équipe réduite ; démonstration que le bare-metal reste pertinent pour les workloads prévisibles.
- **Référence Publique** : [The Pragmatic Engineer - Building a bare-metal cloud provider with 48 people](https://newsletter.pragmaticengineer.com/p/building-a-bare-metal-cloud-provider)

### Netflix : Plateforme d'inférence unifiée à 1M RPS
- **Catégorie** : Architecture Évolutive & Ingénierie Logicielle
- **Contexte & Verrou Initial** : Passer d'une exécution intégrée à la JVM à un service d'inférence externalisé supportant ML classique, deep learning et LLM à très grande échelle.
- **Architecture & Déploiement** : Triton Inference Server + Open Inference Protocol, architecture out-of-process découplée, workflow complet (collecte contexte, encodage features, inférence, post-traitement). ~1 million de requêtes/seconde, centaines de types de modèles.
- **Impact Chiffré & Résultats** : Latence optimisée pour le temps réel (classement contenus, détection fraude) ; scalabilité linéaire ; gouvernance des modèles versionnés (artifact unique).
- **Référence Publique** : [Netflix Tech Blog - Inference in Netflix's Model Serving](https://netflixtechblog.com/inference-in-netflixs-model-serving-from-classical-ml-to-llms-28ba6b9b08f1)

### Neo4j GraphAware Hume 3.3 : Agentic GraphRAG pour la conformité financière
- **Catégorie** : Data & Agentic AI
- **Contexte & Verrou Initial** : Permettre aux analystes AML/fraude d'interroger des données non structurées et des graphes complexes avec des réponses traçables et défendables réglementairement.
- **Architecture & Déploiement** : Maestro Deep Read (Agentic GraphRAG), fonctionnalité "Bring Your Own Data" (intégration CSV visuelle sans code), 13 schémas d'architecture pour workflows d'investigation. Solution GraphAware Financial Crime Intelligence déployée en production.
- **Impact Chiffré & Résultats** : Accélération des enquêtes financières ; réponses 100% traçables jusqu'à la source (explicabilité exigée par les régulateurs) ; démocratisation de l'analyse de données (analystes autonomes sans attendre les data engineers).
- **Référence Publique** : [Neo4j Developer Blog - GraphAware Hume 3.3](https://neo4j.com/blog/news/graphaware-hume-3-3/)

### Anthropic : Revue de code IA à l'échelle (PRs doublant tous les 45 jours)
- **Catégorie** : Agent Développeur & Développeur Augmenté
- **Contexte & Verrou Initial** : Maintenir la qualité et la sécurité du code alors que le volume de Pull Requests doublait tous les 45 jours grâce à Claude Code, avec des exigences de conformité strictes.
- **Architecture & Déploiement** : Automatisation intelligente du tri des modifications nécessitant une revue humaine, agents SWE pour la génération de code, human-in-the-loop systématique. Déploiement à l'échelle de l'entreprise (des milliers de développeurs).
- **Impact Chiffré & Résultats** : Réduction des reverts des deux tiers (-66%) ; multiplication par 7 du nombre de changements livrés ; maintien de la qualité malgré l'explosion du volume de code généré par IA.
- **Référence Publique** : [Claude Developer Blog - Our PRs doubled every 45 days](https://claude.dev/blog/our-prs-doubled-every-45-days/)

### Bajaj General Insurance : Observabilité sub-seconde sur 15 To de logs
- **Catégorie** : IA & Métiers Bancaires (assurance/finance) - Observabilité
- **Contexte & Verrou Initial** : Latence de 40-60 secondes pour la recherche de logs sur PostgreSQL/Redis auto-géré, SPOF sur l'API de corrélation custom, MTTR élevé lors des incidents.
- **Architecture & Déploiement** : Migration vers Amazon OpenSearch Service avec architecture multi-tiers (hot/warm/cold), tiered storage automatique, ECS pour les microservices. 15 To de données, latence < 1 seconde.
- **Impact Chiffré & Résultats** : Réduction drastique du MTTR ; optimisation des coûts via tiering ; élimination du SPOF ; amélioration de la détection d'anomalies en temps réel (fraude, incidents).
- **Référence Publique** : [AWS Architecture Blog - Bajaj General Insurance OpenSearch](https://aws.amazon.com/blogs/architecture/how-bajaj-general-insurance-achieved-sub-second-log-search-with-amazon-opensearch-service/)

---

**💬 Question pour engager la discussion :** Alors que les agents autonomes (SWE agents) commencent à produire plus de code que les humains dans certaines équipes, comment structurer chez BNP Paribas la gouvernance pour garantir que la vélocité ne se fasse pas au détriment de la dette technique et de la sécurité — et quel rôle joue l'architecte d'entreprise dans cette nouvelle équation "homme-machine" ?
