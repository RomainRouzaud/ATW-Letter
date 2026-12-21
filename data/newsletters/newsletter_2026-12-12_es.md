# 🚀 **Vigilancia Tecnológica S50: Agentes autónomos, cloud soberano y la deuda técnica bajo los focos**

Esta semana marca un punto de inflexión: la IA agentica ya no se limita a asistir al desarrollador, sino que transforma radicalmente nuestros pipelines CI/CD, nuestras estrategias de infraestructura (del bare-metal al cloud soberano) y nuestras obligaciones de gobernanza. Entre el anuncio de modelos capaces de razonar 24 horas seguidas, los incidentes de supply chain dirigidos a herramientas de codificación con IA, y la presión regulatoria (DORA, EU AI Act, MiCA), el CIO bancario enfrenta una aceleración sin precedentes. Aquí está nuestro análisis estratégico.

## 1. 🔄 Racionalización y Simplificación del SI

La racionalización ya no es una opción: se convierte en una condición de supervivencia económica. **Railway** demuestra que con solo 48 empleados, se pueden atender 5 millones de usuarios combinando racks bare-metal propietarios y capacidad cloud alquilada, pilotados por un orquestador inteligente que decide la ubicación de las cargas de trabajo según los costos ([leer el artículo](https://newsletter.pragmaticengineer.com/p/building-a-bare-metal-cloud-provider)). Este enfoque híbrido "FinOps native" nos interpela directamente sobre nuestras propias estrategias de alojamiento.

En cuanto a observabilidad, **Bajaj General Insurance** redujo la latencia de búsqueda de logs de 40-60 segundos a menos de un segundo sobre 15 TB de datos migrando a Amazon OpenSearch Service con tiered storage, eliminando un SPOF crítico ([AWS Architecture Blog](https://aws.amazon.com/blogs/architecture/how-bajaj-general-insurance-achieved-sub-second-log-search-with-amazon-opensearch-service/)). **Capital One** impulsa la estandarización con OpenTelemetry para desacoplar la recolección de telemetría de su visualización, evitando el vendor lock-in en todo el SI distribuido ([Capital One Tech](https://medium.com/capital-one-tech/centralized-observability-with-opentelemetry-e2ac6ad5a998)).

AWS facilita la racionalización de arquitecturas service mesh con **ELB for Envoy** en GA: patching gestionado, aislamiento Nitro en el VPC del cliente, manteniendo la configuración xDS ([InfoQ](https://www.infoq.com/news/2026/12/elb-envoy-generally-available/)). Finalmente, **GitHub** detalla su migración a Azure multi-región (46 bases MySQL primarias transferidas, clústeres Kubernetes >1000 nodos) con estrategias de load shedding por prioridad y ejercicios DR en 4 minutos 40 ([GitHub Engineering](https://blog.github.com/news-insights/company-news/github-availability-report-november-2026/)).

## 2. 🏗️ Arquitectura Evolutiva e Ingeniería de Software

**Simon Wardley** nos recuerda a través de sus Wardley Maps que la estrategia de arquitectura debe apoyarse en el mapeo de la evolución de los componentes (Génesis → Commodity) para decidir dónde invertir y dónde comoditizar ([Better for Less](https://medium.com/wardleymaps/better-for-less-58fe8c0a3aaa), [A good enough map](https://blog.gardeviance.org/2024/02/a-good-enough-map.html)). Este enfoque denuncia los antipatrones del outsourcing masivo por LOTs y del control de cambios costoso.

Para el modelado de negocio, el **Domain-Driven Design** (Bounded Contexts, Ubiquitous Language) sigue siendo esencial para alinear el código con las reglas de negocio bancarias complejas, independientemente de la arquitectura monolítica o de microservicios ([ByteByteGo](https://blog.bytebytego.com/p/domain-driven-design-ddd-demystified-182)). Sobre la coherencia de datos distribuidos, **ByteByteGo** propone un mapeo completo de los modelos (eventual, causal, linearizability) para arbitrar entre consistencia fuerte (saldos de cuentas) y relajada (analytics) ([The Full Spectrum Of Data Consistency Models](https://blog.bytebytego.com/p/the-full-spectrum-of-data-consistency)).

**Capital One** detalla su arquitectura por celdas (cell-based) para cargas de trabajo de cómputo distribuido de larga duración (Ray, Spark) con gestión de drenaje y checkpointing multi-AZ ([Capital One Tech](https://medium.com/capital-one-tech/cell-architecture-for-distributed-compute-79ef14a94a33)). **Netflix** externaliza su inferencia a través de Triton Inference Server y el protocolo Open Inference Protocol, procesando 1 millón de solicitudes/segundo en cientos de tipos de modelos (ML clásico a LLM) en una arquitectura desacoplada de la JVM ([Netflix Tech Blog](https://netflixtechblog.com/inference-in-netflixs-model-serving-from-classical-ml-to-llms-28ba6b9b08f1)). Finalmente, **Cloudflare** anticipa la migración urgente hacia la criptografía post-cuántica (PQC) para enero de 2027 en los certificados TLS, tras los fallos matemáticos descubiertos por IA en P-256 ([Cloudflare Blog](https://blog.cloudflare.com/pq-your-domain/)).

## 3. 🧠 Data & Agentic AI

La gobernanza de datos se encuentra con la IA generativa con **IBM watsonx.data Intelligence**: enriquecimiento semántico de metadatos DB2 y Text-to-SQL que permite consultar en lenguaje natural datos bancarios sensibles (exposiciones de riesgo, transacciones) de manera trazable y conforme ([IBM Data & AI](https://medium.com/ibm-data-ai/ibm-watsonx-data-intelligence-metadata-enrichment-text-to-sql-bf03eef1451b)).

Para la detección de fraude y AML, **Neo4j GraphAware Hume 3.3** introduce el Agentic GraphRAG con respuestas trazables hasta la fuente (Maestro Deep Read) y "Bring Your Own Data" para integrar CSV en el grafo de investigación sin codificar ([Neo4j Blog](https://neo4j.com/blog/news/graphaware-hume-3-3/)). **AWS Neptune** asegura grafos multi-equipo mediante Tag-Based Access Control (TBAC) para la segregación AML vs KYC ([AWS Neptune Blog](https://aws.amazon.com/blogs/database/securing-multi-team-amazon-neptune-with-tag-based-access-control/)).

En materia de soberanía, **Microsoft Ignite 2026** anuncia Azure Foundry Local sobre Azure Local con confidential computing (AMD SEV-SNP, Intel TDX, GPUs confidenciales próximas) para ejecutar agentes de IA (fraude, KYC, scoring) localmente, garantizando residencia de datos y cumplimiento DORA ([Azure Blog](https://azure.microsoft.com/en-us/blog/from-sovereign-datacenters-to-the-factory-floor-azure-on-your-terms-at-microsoft-ignite-2026/)). **Meltwater** ilustra la arquitectura multi-nivel Elasticsearch (hot/warm/cold/vector) sobre Graviton4 para miles de millones de documentos con latencia sub-segundo ([AWS Architecture Blog](https://aws.amazon.com/blogs/architecture/how-meltwater-boosted-elasticsearch-performance-with-aws-graviton4/)). **IBM Instana** ofrece observabilidad de agentes de IA a través de Task Hierarchy y Trajectory (ReAct: Thought/Action/Observation) para rastrear el razonamiento y detectar anomalías ([IBM Cloud](https://medium.com/ibm-cloud/a-walkthrough-of-task-hierarchy-and-trajectory-in-instana-6d5ef8f92dd6)). Finalmente, **AWS AgentCore Memory** añade filtrado por atributos para agentes a gran escala (200 interacciones, 5000 sesiones concurrentes) ([Off-by-none](https://offbynone.io/issues/371/)).

## 4. 💻 Agente Desarrollador y Desarrollador Aumentado

Esta semana confirma el paso a escala de los agentes de software autónomos (SWE agents). **OpenAI GPT-6.3 Astra** destaca en Terminal-Bench 4.1 con un costo por tarea dividido por 10 y un modo "persistent reasoning" que permite 24h de trabajo autónomo en refactorizaciones complejas ([Simon Willison](https://simonwillison.net/2026/Dec/11/gpt-63-astra/)). **JetBrains** detalla la integración de un RAG pipeline para la búsqueda semántica de código en Claude Code/Codex, con archivos de instrucciones (CLAUDE.md), hooks de prefetch y benchmarks offline para medir las ganancias reales ([JetBrains AI](https://blog.jetbrains.com/ai/2026/12/building-a-rag-pipeline-for-semantic-code-search-a-developer-diary-and-field-notes-2/)). Su modelo **Mellum2.1 Instruct** (MoE 12B/2.5B) ofrece respuestas 1,8x más rápidas para tareas de agente simples, ideal para la inferencia local ([JetBrains AI](https://blog.jetbrains.com/ai/2026/11/mellum2-1-instruct-is-out-bringing-faster-answers-for-coding-agents/)).

Los pipelines CI/CD deben adaptarse: **Stripe** produce más de 1000 PR fusionadas por sus agentes "Minions" con 50 000 builds/semana, requiriendo bucles de feedback cortos, caching content-based y DAG para pipelines ([Refactoring.fm](https://refactoring.fm/p/how-ai-is-changing-cicd)). **Anthropic** explica cómo mantener la calidad de revisión mientras el volumen de PR se duplicaba cada 45 días: clasificación automatizada de los cambios que requieren revisión humana, reducción de los reverts en dos tercios, multiplicación por 7 de los cambios entregados ([Claude Blog](https://claude.dev/blog/our-prs-doubled-every-45-days/)). También advierten contra los anti-patrones de los "agent harnesses" para asegurar el despliegue de Claude Code en empresa ([Claude Blog](https://claude.dev/blog/unhobbling-agent-harnesses/)).

**Mozilla** utilizó GPT-6 Cyber para encontrar 146 bugs en Firefox en 3 semanas, con validación humana de los parches (human-in-the-loop) ([OpenAI](https://openai.com/business/customer-stories/mozilla-firefox-security)). **Addy Osmani** alerta sobre el "agentic skill decay": sin aprendizaje deliberado, los desarrolladores pierden su experiencia al delegar demasiado en la IA, debilitando la mantenibilidad del SI ([Addy Osmani](https://addyosmani.com/blog/agentic-skill-decay/)). En brownfield, detalla las estrategias para desplegar agentes en codebases legacy bancarias sin agravar la deuda técnica ([Addy Osmani](https://addyosmani.com/blog/brownfield-agentic-engineering/)).

La seguridad de la cadena de suministro es crítica: el incidente de **GitHub** de mayo de 2026 (extensión VS Code maliciosa Nx Console robando un token OAuth y copiando 4300 repositorios) subraya la importancia de la rotación de credentials y la gobernanza de accesos en los entornos DevSecOps ([GitHub Blog](https://blog.github.com/security/update-on-the-may-2026-github-security-incident/)). **Sourcegraph** propone consultas IA para detectar rápidamente las aplicaciones vulnerables a la CVE-2026-142748 (NemesIIS) dirigidas a ASP.NET ([Sourcegraph](https://sourcegraph.com/blog/dotnet-framework-aspnet-cve-2026-142748-find-affected-apps)).

En cuanto a la evaluación, **Qodo** cuestiona la medición de los falsos negativos en las revisiones de código IA y el equilibrio señal/ruido a través de GitHub ReviewBench ([Qodo](https://www.qodo.ai/blog/how-much-should-a-code-reviewer-say-qodo-on-githubs-reviewbench/)). **Martin Fowler** informa que una deuda técnica elevada (CodeScene score 2.8 vs 9.7) aumenta el costo de revisión por agentes IA del 22 al 35%, siendo "Complex Method" y "Complex Conditional" los más costosos ([Martin Fowler](https://martinfowler.com/fragments/2026-11-20.html)). **Cursor** (recaudación de 60M$, integración de Supermaven) consolida el mercado de los IDEs agentic, cuestionando la gobernanza del código generado y el vendor risk ([Cursor](https://cursor.com/blog/supermaven), [Cursor](https://cursor.com/blog/series-a)). Finalmente, **Cloudflare** libera como open-source Infire, su motor de inferencia en Rust optimizado para el throughput GPU y la seguridad de memoria, soportando Kimi K2.5 y los "Agent Swarm" ([Cloudflare](https://blog.cloudflare.com/open-sourcing-infire/)).

## 5. 🏦 IA & Negocios Bancarios: Retail, Asset Management, CIB & Digital Assets

### Banca Minorista (Retail Banking)
La **entity resolution** a gran escala (blocking, matching, clustering) permite construir repositorios de clientes fiables (Customer 360) y garantizar el cumplimiento KYC/AML identificando las entidades reales detrás de descripciones múltiples ([The Morning Paper](https://blog.acolyer.org/2020/12/14/entity-resolution/)). La detección de fraude transaccional en tiempo real se apoya en arquitecturas graph (Neptune/Neo4j) y modelos de inferencia a 1M RPS como en Netflix ([Netflix Tech Blog](https://netflixtechblog.com/inference-in-netflixs-model-serving-from-classical-ml-to-llms-28ba6b9b08f1)). El scoring crediticio en tiempo real se beneficia de infraestructuras soberanas (Azure Foundry Local) para tratar datos sensibles on-premise con confidential computing ([Azure Blog](https://azure.microsoft.com/en-us/blog/from-sovereign-datacenters-to-the-factory-floor-azure-on-your-terms-at-microsoft-ignite-2026/)).

### Gestión de Activos (Asset Management)
El Agentic GraphRAG (Neo4j Hume 3.3) permite consultar documentos no estructurados (informes financieros, earnings calls) con respuestas trazables, esencial para la síntesis automática y el análisis de sentimiento de mercado ([Neo4j Blog](https://neo4j.com/blog/news/graphaware-hume-3-3/)). El Text-to-SQL gobernado (IBM watsonx) democratiza el acceso a datos estructurados (carteras, exposiciones) mediante lenguaje natural, con auditabilidad completa para el cumplimiento ESG y el reporting regulatorio ([IBM Data & AI](https://medium.com/ibm-data-ai/ibm-watsonx-data-intelligence-metadata-enrichment-text-to-sql-bf03eef1451b)).

### Banca Corporativa e de Inversión (CIB / Corporate & Investment Banking)
La extracción y auditoría automatizadas de contratos complejos (term sheets, prospectos, términos y condiciones de 100 páginas) mediante IA, como menciona Martin Fowler, reducen drásticamente los plazos de due diligence ([Martin Fowler](https://martinfowler.com/fragments/2026-11-20.html)). La modelización de riesgos y el pricing de derivados en tiempo real se apoyan en arquitecturas de inferencia desacopladas (Triton) y pipelines de datos en tiempo real ([Netflix Tech Blog](https://netflixtechblog.com/inference-in-netflixs-model-serving-from-classical-ml-to-llms-28ba6b9b08f1)). La vigilancia de mercados y la detección de abuso de mercado utilizan grafos de datos (Neptune TBAC) para trazar las relaciones entre entidades ([AWS Neptune Blog](https://aws.amazon.com/blogs/database/securing-multi-team-amazon-neptune-with-tag-based-access-control/)).

### Activos Digitales & Cripto
**Bruce Schneier** describe el fraude mediante "address poisoning" (direcciones look-alike) que ha desviado 89M$ de USDT en 3 años, subrayando la importancia de la vigilancia on-chain proactiva y la verificación rigurosa de direcciones para la custody institucional ([Bruce Schneier](https://www.schneier.com/blog/archives/2026/12/stealing-cryptocurrency-using-look-alike-addresses.html)). El cumplimiento de MiCA y la Travel Rule requieren infraestructuras de reporting automatizado y detección de anomalías on-chain, con salvaguardas deterministas para la gestión de riesgos de liquidez DeFi.

## 📊 La Infografía Técnica de la Semana

![IBM watsonx.data Intelligence: Arquitectura Text-to-SQL con enriquecimiento semántico de metadatos](https://cdn-images-1.medium.com/max/1024/1*oLp0hUImLEn__rp5nDmLmA.png)

**Análisis para un gran grupo bancario:**
Esta arquitectura ilustra el patrón **Semantic Layer + Text-to-SQL gobernado**, crítico para nuestros desafíos de cumplimiento normativo. Se distinguen:
- **La capa de ingestión**: conexión a fuentes DB2 (core banking, riesgo, transacciones) mediante conectores seguros.
- **El enriquecimiento semántico**: aplicación de términos de negocio, descripciones y puntuaciones de calidad sobre los metadatos (Metadata Enrichment), creando un "diccionario" de negocio compartido entre TI y negocios.
- **El motor Text-to-SQL**: traducción de lenguaje natural a consultas SQL optimizadas, con capa de gobernanza (audit logs, enmascaramiento de datos sensibles según autorizaciones).
- **La API FastAPI**: exposición segura del servicio a agentes de IA o interfaces de negocio (chatbot KYC, copiloto de riesgo).

**Desafíos operativos:** Esta arquitectura permite desplegar agentes de IA confiables sobre nuestros datos bancarios sensibles sin exponer directamente los esquemas técnicos complejos. La gobernanza está integrada desde el diseño (GDPR, auditabilidad de las consultas). Para el escalado en IBM Cloud, habrá que velar por la latencia del enriquecimiento de metadatos en grandes volúmenes y por el almacenamiento en caché de los embeddings semánticos.

*Fuente: [IBM Data & AI - watsonx.data Intelligence](https://medium.com/ibm-data-ai/ibm-watsonx-data-intelligence-metadata-enrichment-text-to-sql-bf03eef1451b)*

## 🗺️ El Mapa Estratégico (Wardley Map) de la Semana

![Wardley Map - Ejemplo pedagógico del salón de té de Simon Wardley](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgdDK7_kvC0fkbYJNouIDIUHo0yfvBugq5bKMmUxavEs3YKYzMNHZok1ibhTtU4jGlaRGeElExA0dVfmajAKTQHNdZJFaQbzx3RgYnMX3z2I0q9KX5ITL5ViB6f6LoXYv2aCslodOxxKJXmZdq0EeL6TBFMWUO-frYqS-M3UDfMe5JgLiodljA1Rg/w400-h145/map04.png)

**Análisis estratégico según la metodología Wardley:**
Este mapa ilustra la cadena de valor vertical (desde la necesidad del usuario "beber té" arriba, hasta los componentes de infraestructura abajo) y el eje horizontal de evolución (Génesis a la izquierda → Commodity a la derecha).

- **Cadena de valor**: Se ve cómo la necesidad de negocio se descompone en componentes (agua, hervidor, taza, té) hasta las utilidades básicas (electricidad, agua corriente).
- **Evolución**: Los componentes a la izquierda (Génesis/Custom) son aquellos donde se puede diferenciar (ej: un hervidor custom para un té específico), mientras que los de la derecha (Commodity) deben estandarizarse (ej: la electricidad, el agua).
- **Aplicación bancaria**: En nuestro SI, la inferencia LLM evoluciona rápidamente hacia la commodity (modelos open-source, API estandarizadas), mientras que la capa semántica de negocio (ontologías bancarias, reglas de cumplimiento) permanece en "Custom" y constituye nuestra diferenciación. Los Wardley Maps nos ayudan a decidir dónde invertir (componentes génesis/custom) y dónde comprar (commodity cloud, servicios gestionados como ELB Envoy u OpenSearch).

*Fuente: [Simon Wardley - A good enough map](https://blog.gardeviance.org/2024/02/a-good-enough-map.html)*

## 🚀 Proyectos Piloto a Lanzar en 3 Meses

### Proyecto 1: Agente Desarrollador Seguro sobre Codebase Legacy (Brownfield)
- **Objetivo**: Validar que un agente SWE (Claude Code/Codex) puede refactorizar un módulo legacy crítico (ej: cálculo de riesgo crediticio) sin degradar la calidad ni la seguridad, con gobernanza humana reforzada.
- **Alcance del equipo**: 10 personas — 3 devs backend senior, 2 devs front, 1 arquitecto SI, 1 RSSI, 1 PO de negocio de riesgo, 1 data engineer, 1 DevOps.
- **Duración y Hitos**:
  - **M1**: Implementación del harness del agente seguro (anti-patrones Anthropic), integración de RAG semantic code search en el repo, definición de guardarraíles (tests de no regresión, revisión IA + humana).
  - **M2**: Primer sprint de refactoring en un módulo aislado, medición del "code health" (CodeScene) antes/después, ajuste de los prompts (CLAUDE.md).
  - **M3**: Extensión a un segundo módulo, evaluación de la deuda técnica generada, informe de cumplimiento (auditabilidad del código IA).
- **Criterios de éxito**: Reducción del 30% del tiempo de desarrollo en el módulo objetivo; tasa de reverts < 2%; puntuación CodeScene mantenida o mejorada; 100% de las PR revisadas por humano + IA.
- **Riesgos**: Agentic skill decay (pérdida de competencias de los devs) → mitigación mediante revisiones sistemáticas y retrospectivas semanales; Fuga de código sensible hacia el modelo → mitigación mediante inferencia local (Mellum2.1) o entorno soberano (Azure Foundry Local).

### Proyecto 2: Semantic Code Search RAG sobre Patrimonio Aplicativo
- **Objetivo**: Desplegar un motor de búsqueda semántica (tipo JetBrains Air Context) sobre nuestro monolito aplicativo para acelerar la comprensión del código legacy por los nuevos desarrolladores y los agentes.
- **Alcance del equipo**: 8 personas — 2 devs backend, 1 data engineer (vector DB), 1 arqui, 1 PO, 2 desarrolladores "embajadores" de negocio, 1 experto en seguridad.
- **Duración y Hitos**:
  - **M1**: Indexación vectorial (Merkle-tree Git-aware) de un dominio de negocio (ej: pagos), implementación de hooks de prefetch.
  - **M2**: Integración en el IDE (VS Code/Cursor) con instrucciones de agente (AGENTS.md), benchmarks offline (número de turnos, latencia, costo).
  - **M3**: Extensión a 3 dominios adicionales, medición de la ganancia de productividad (tiempo de búsqueda de una función).
- **Criterios de éxito**: Reducción del 40% del tiempo de búsqueda de información en el código; tasa de adopción > 70% de los devs del alcance; 0 incidentes de fuga de datos.
- **Riesgos**: Alucinaciones del agente sobre el código → mitigación mediante verificación sistemática de las fuentes (citas de archivos/líneas); Costo de la indexación → mitigación mediante indexación incremental.

### Proyecto 3: GraphRAG para Investigación de Cumplimiento AML
- **Objetivo**: Validar el Agentic GraphRAG (Neo4j Hume o Neptune) para acelerar las investigaciones de fraude/AML con respuestas trazables y defendibles desde el punto de vista regulatorio.
- **Alcance del equipo**: 10 personas — 2 data engineers (graph DB), 2 analistas de cumplimiento AML, 1 arqui de datos, 1 RSSI de cumplimiento, 1 PO jurídico, 2 desarrolladores, 1 experto en fraude.
- **Duración y Hitos**:
  - **M1**: Modelado del grafo (entidades, transacciones, relaciones) sobre una muestra de datos anonimizados, implementación del TBAC (tag-based access control).
  - **M2**: Despliegue del agente GraphRAG con "Bring Your Own Data" (integración rápida de CSV), pruebas de trazabilidad de las respuestas (hasta la fuente).
  - **M3**: Caso real de investigación (datos sintéticos), medición del tiempo de investigación vs proceso manual, validación jurídica de la explicabilidad.
- **Criterios de éxito**: Reducción del 50% del tiempo de investigación AML; 100% de las respuestas trazables hasta los datos fuente; cumplimiento validado por el área de cumplimiento interno (DORA, auditabilidad).
- **Riesgos**: Sesgos en los datos del grafo → mitigación mediante auditoría regular de los algoritmos; Exposición de datos sensibles → mitigación mediante cifrado en reposo y TBAC estricto.

### Proyecto 4: FinOps Híbrido Bare-Metal/Cloud para Workloads de IA
- **Objetivo**: Evaluar el modelo Railway (racks propietarios + cloud alquilado) para nuestros workloads de inferencia de IA con el fin de optimizar el costo por token generado.
- **Alcance del equipo**: 8 personas — 2 arquitectos de infraestructura, 1 FinOps, 1 data scientist (ML), 1 RSSI, 1 responsable de compras IT, 2 DevOps, 1 PO de plataforma.
- **Duración y Hitos**:
  - **M1**: Auditoría de los costos actuales de inferencia (cloud público), cálculo del TCO bare-metal vs cloud para nuestros modelos (GPU).
  - **M2**: Implementación de un orquestador de placement de workloads (reglas de decisión costo/latencia), prueba en un modelo no crítico.
  - **M3**: Extensión a un modelo crítico (asistente de desarrollador), medición de los ahorros logrados y de la latencia.
- **Criterios de éxito**: Reducción del 30-40% del costo de inferencia en el alcance probado; latencia mantenida < 200ms; disponibilidad > 99.9%.
- **Riesgos**: Complejidad operativa del híbrido → mitigación mediante automatización de la orquestación; Riesgo de subutilización del bare-metal → mitigación mediante workloads predecibles (batch) en bare-metal, burst en cloud.

## 🏢 Proyectos Reales Escalados

### Railway: Cloud Bare-Metal a escala con 48 personas
- **Categoría**: Racionalización y Simplificación del SI
- **Contexto y Bloqueo Inicial**: Proporcionar un PaaS de alto rendimiento y económico a 5 millones de usuarios sin los costos exponenciales de la nube pública pura.
- **Arquitectura y Despliegue**: Infraestructura híbrida (racks bare-metal propietarios complementados con capacidad cloud alquilada), orquestador custom que decide la ubicación de las workloads según costos y latencia. Equipo lean de 48 empleados.
- **Impacto Cuantificado y Resultados**: Costo de infraestructura dividido por varios factores vs nube pura; capacidad para atender a 5M de usuarios con un equipo reducido; demostración de que el bare-metal sigue siendo relevante para cargas de trabajo predecibles.
- **Referencia Pública**: [The Pragmatic Engineer - Building a bare-metal cloud provider with 48 people](https://newsletter.pragmaticengineer.com/p/building-a-bare-metal-cloud-provider)

### Netflix: Plataforma de inferencia unificada a 1M RPS
- **Categoría**: Arquitectura Escalable e Ingeniería de Software
- **Contexto y Bloqueo Inicial**: Pasar de una ejecución integrada en la JVM a un servicio de inferencia externalizado que soporte ML clásico, deep learning y LLM a muy gran escala.
- **Arquitectura y Despliegue**: Triton Inference Server + Open Inference Protocol, arquitectura out-of-process desacoplada, flujo de trabajo completo (recolección de contexto, codificación de features, inferencia, post-procesamiento). ~1 millón de solicitudes/segundo, cientos de tipos de modelos.
- **Impacto Cuantificado y Resultados**: Latencia optimizada para tiempo real (clasificación de contenidos, detección de fraude); escalabilidad lineal; gobernanza de modelos versionados (artefacto único).
- **Referencia Pública**: [Netflix Tech Blog - Inference in Netflix's Model Serving](https://netflixtechblog.com/inference-in-netflixs-model-serving-from-classical-ml-to-llms-28ba6b9b08f1)

### Neo4j GraphAware Hume 3.3: Agentic GraphRAG para el cumplimiento financiero
- **Categoría**: Data & Agentic AI
- **Contexto y Bloqueo Inicial**: Permitir a los analistas AML/fraude consultar datos no estructurados y grafos complejos con respuestas trazables y defendibles ante los reguladores.
- **Arquitectura y Despliegue**: Maestro Deep Read (Agentic GraphRAG), funcionalidad "Bring Your Own Data" (integración CSV visual sin código), 13 esquemas de arquitectura para flujos de trabajo de investigación. Solución GraphAware Financial Crime Intelligence desplegada en producción.
- **Impacto Cuantificado y Resultados**: Aceleración de las investigaciones financieras; respuestas 100% trazables hasta la fuente (explicabilidad exigida por los reguladores); democratización del análisis de datos (analistas autónomos sin esperar a los ingenieros de datos).
- **Referencia Pública**: [Neo4j Developer Blog - GraphAware Hume 3.3](https://neo4j.com/blog/news/graphaware-hume-3-3/)

### Anthropic: Revisión de código con IA a escala (PRs duplicándose cada 45 días)
- **Categoría**: Agente Desarrollador y Desarrollador Aumentado
- **Contexto y Bloqueo Inicial**: Mantener la calidad y seguridad del código mientras el volumen de Pull Requests se duplicaba cada 45 días gracias a Claude Code, con requisitos de cumplimiento estrictos.
- **Arquitectura y Despliegue**: Automatización inteligente del triage de cambios que requieren revisión humana, agentes SWE para la generación de código, human-in-the-loop sistemático. Despliegue a escala empresarial (miles de desarrolladores).
- **Impacto Cuantificado y Resultados**: Reducción de los reverts en dos tercios (-66%); multiplicación por 7 del número de cambios entregados; mantenimiento de la calidad a pesar de la explosión del volumen de código generado por IA.
- **Referencia Pública**: [Claude Developer Blog - Our PRs doubled every 45 days](https://claude.dev/blog/our-prs-doubled-every-45-days/)

### Bajaj General Insurance: Observabilidad sub-segundo en 15 TB de logs
- **Categoría**: IA y Negocios Bancarios (seguros/finanzas) - Observabilidad
- **Contexto y Bloqueo Inicial**: Latencia de 40-60 segundos para la búsqueda de logs en PostgreSQL/Redis auto-gestionado, SPOF en la API de correlación custom, MTTR elevado durante los incidentes.
- **Arquitectura y Despliegue**: Migración a Amazon OpenSearch Service con arquitectura multi-tier (hot/warm/cold), tiered storage automático, ECS para los microservicios. 15 TB de datos, latencia < 1 segundo.
- **Impacto Cuantificado y Resultados**: Reducción drástica del MTTR; optimización de costos vía tiering; eliminación del SPOF; mejora en la detección de anomalías en tiempo real (fraude, incidentes).
- **Referencia Pública**: [AWS Architecture Blog - Bajaj General Insurance OpenSearch](https://aws.amazon.com/blogs/architecture/how-bajaj-general-insurance-achieved-sub-second-log-search-with-amazon-opensearch-service/)

---

**💬 Pregunta para iniciar la discusión:** Mientras que los agentes autónomos (SWE agents) comienzan a producir más código que los humanos en ciertos equipos, ¿cómo estructurar en BNP Paribas la gobernanza para garantizar que la velocidad no se logre a costa de la deuda técnica y la seguridad — y qué papel desempeña el arquitecto empresarial en esta nueva ecuación "hombre-máquina"?
