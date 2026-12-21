# 🚀 Governance von Agentic AI, Cloud FinOps & Aktiver SI-Resilienz

Diese Woche zeigen die Erfahrungen aus der Tech-Branche und von großen Banken eine unverzichtbare industrielle Reife: Es geht nicht mehr um isolierte Experimente, sondern um die Kontrolle von Komplexität und Kosten. Während Agentic AI die Softwareentwicklung neu definiert, führt sie eine "Orchestrierungssteuer" und das Risiko einer kognitiven Überlastung der Modelle ein – beides muss durch strenge Architekturpatterns eingegrenzt werden. Gleichzeitig setzen sich Materialeffizienz und aktive Cloud-Governance durch, um die Souveränität und finanzielle Nachhaltigkeit unserer IT-Systeme zu gewährleisten.

## 1. 🔄 Rationalisierung & Vereinfachung des IT-Systems

Die klassische Falle großer Transformationen besteht darin, die Praktiken der "Digital Natives" nachahmen zu wollen, ohne die Governance an regulatorische Vorgaben und das technologische Erbe des Unternehmens anzupassen.

*   **Das Ende der "Cloud Native Cargo Cult"-Illusion:** In seinem Beitrag [*The digital grass isn’t greener. It isn’t grass.*](https://architectelevator.com/transformation/digital-grass-greener/) betont Gregor Hohpe, dass die digitale Welt nicht einfach nach optimierten Regeln funktioniert, sondern auf grundlegend anderen Kostenstrukturen und Betriebsmodellen basiert. Für eine Bankengruppe bedeutet die Vereinfachung des IT-Systems nicht, die Prozesse der Big Tech blind zu kopieren, sondern eine Modernisierungsstrategie zu entwerfen, die der eigenen regulatorischen Realität entspricht.
*   **Materialeffizienz und FinOps-Effektivität:** Die Teams von Cloudflare zeigen in [*Saving another 100TB of RAM with math (and Rust)*](https://blog.cloudflare.com/saving-100-tb-of-ram-with-math/) und [*How we saved 100 terabytes of memory by optimizing 1.1.1.1’s DNS cache*](https://blog.cloudflare.com/dns-cache-memory-optimization-1111/), wie die Überarbeitung zentraler Algorithmen (konsistentes Hashing) und die Wahl sicherer Sprachen wie Rust es ermöglichen, den Speicherbedarf massiv zu reduzieren und gleichzeitig den Durchsatz zu steigern. Netflix beschreibt in [*A Tale of Two Flink Autoscalers*](https://netflixtechblog.com/a-tale-of-two-flink-autoscalers-e9f6a1b1492b?source=rss-c3aeaf49d8a4------2) den Verzicht auf Ad-hoc-Lösungen zugunsten des nativen Autoscalings von Apache Flink, um 30.000 Streaming-Jobs kosteneffizient zu verwalten.
*   **Souveränität und Aktive Resilienz:** AWS formalisiert die Bewertung regulierter Architekturen mit dem [*AWS Digital Sovereignty Lens*](https://aws.amazon.com/blogs/architecture/announcing-the-aws-digital-sovereignty-well-architected-lens/), das für unsere Multi-Cloud-Bereitstellungen unverzichtbar ist. Microsoft Azure betont in [*Your architecture diagram is not your resilience*](https://azure.microsoft.com/en-us/blog/your-architecture-diagram-is-not-your-resilience/), dass Resilienz kein statisches Schema ist, sondern eine dynamische Eigenschaft, die kontinuierlich validiert werden muss – insbesondere, wenn Verarbeitungsketten von externen KI-Diensten abhängen.

## 2. 🏗️ Skalierbare Architektur & Software Engineering

Die Beschleunigung der Codegenerierung durch KI verlagert den Flaschenhals im Software Engineering von der Entwicklung hin zu Entscheidungs-, Integrations- und Code-Review-Phasen.

*   **Das "AI Gateway"-Pattern als architektonische Nahtstelle:** InfoQ stellt in [*An Evolutionary Architecture Pattern for Managing AI’s Pace of Change*](https://www.infoq.com/articles/evolutionary-architecture-pattern/) ein evolutionäres Architekturpattern vor, das die Isolation von Abhängigkeiten zu LLMs hinter AI Gateways empfiehlt. Dieses Muster ermöglicht die Zentralisierung des semantischen Routings, des FinOps-Quotenmanagements und der Auditierbarkeit, ohne die zugrundeliegenden Geschäftsanwendungen neu architekurieren zu müssen.
*   **Standardisierung agentischer Protokolle:** AWS dokumentiert in [*MCP went stateless*](https://aws.amazon.com/blogs/architecture/mcp-went-stateless-is-your-aws-mcp-server-deployment-well-architected/) den Übergang des Model Context Protocol (MCP) zum zustandslosen Betrieb, um die horizontale Skalierbarkeit von MCP-Servern zu erleichtern. Parallel dazu ebnet Cloudflare mit [*Cloudflare Workers Accept Inbound TCP with gRPC*](https://www.infoq.com/news/2026/08/workers-inbound-tcp-grpc/) den Weg für eine hochperformante Entkopplung.

## 3. 🧠 Data & Agentic AI

Der Übergang von einfachen LLM-Wrappern zu autonomen Agentenarchitekturen erfordert eine grundlegende Überarbeitung der Datenschicht und der Zugriffskontrollmechanismen.

*   **Die Orchestrator-Steuer & gestufte Autonomie:** In [*The Orchestrator's Tax*](https://martinfowler.com/articles/orchestrator-tax.html) erklärt Martin Fowler, dass der Wert von Sub-Agenten vor allem im Schutz des Kontextfensters des Orchestrators liegt. Zur Einhegung dieser Sub-Agenten schlägt AWS das Framework [*Closing the AI agent trust gap with graduated autonomy*](https://aws.amazon.com/blogs/architecture/closing-the-ai-agent-trust-gap-with-graduated-autonomy/) vor, das die Berechtigungen der Agenten dynamisch an deren gemessenes Vertrauensniveau anpasst.
*   **Contextual Retrieval & GraphRAG:** Klassische Vektordatenbanken stoßen bei der Analyse komplexer Netzwerke (Betrug, KYC, AML) an ihre Grenzen. Neo4j (*[What is contextual retrieval?](https://neo4j.com/blog/agentic-ai/contextual-retrieval/)* ) und AWS (*[Intuitive risk investigation with Amazon Neptune](https://aws.amazon.com/blogs/database/intuitive-risk-investigation-with-amazon-neptune-and-linkurious-enterprise/)* ) zeigen, wie die Kombination von Wissensgraphen und RAG (GraphRAG) die Nachverfolgbarkeit von KI-Agenten-Entscheidungen wiederherstellt.

## 4. 💻 Agent Entwickler & Augmentierter Entwickler

Die Beschleunigung der Codegenerierung durch KI verlagert den Flaschenhals der Softwareentwicklung in die Phasen der Überprüfung und Validierung.

```
[ Durch KI generierter Code (Volumen ↗) ] ──> [ Flaschenhals: Code-Reviews ]
                                                 │
                                                 ▼
                  [ AI Gateway / Pattern Facade ] ──> [ Audit & Semantische Schutzmechanismen ]
```

*   **Der Flaschenhals der Code-Überprüfung:** GitHub Engineering (*[The cost of saying yes has changed](https://github.blog/engineering/the-cost-of-saying-yes-has-changed/)* und *[Better tools made Copilot code review worse](https://github.blog/ai-and-ml/github-copilot/better-tools-made-copilot-code-review-worse-heres-how-we-actually-improved-it/)* ) sowie The Pragmatic Engineer (*[The Pulse: concern about massive increase in code review load](https://blog.pragmaticengineer.com/the-pulse-new-trend-concern-about-massive-increase-in-code-review-load/)* ) analysieren die Auswirkungen von KI auf den DevSecOps-Zyklus. Die Codegenerierung ist nicht mehr kostspielig – die Kosten liegen nun in Eigentümerschaft, Wartung und Compliance. Um eine Überlastung der menschlichen Prüfer zu vermeiden, muss die Governance auf Risikoprofilierung und eine strikte Kontextabgrenzung setzen.

## 5. 🏦 KI & Bankgeschäfte

In einem regulierten Sektor wie dem unseren darf KI keine direkten finanziellen Berechnungen ohne Kontrolle durchführen.

*   **Hybridisierung: Probabilistische KI und deterministische Berechnungen:** Capital One stellt in [*Beyond the hallucination: Why AI needs deterministic math*](https://medium.com/capital-one-tech/beyond-the-hallucination-why-ai-needs-deterministic-math-aa9c448479ab) eine hybride Architektur vor, die probabilistische Modelle in deterministische „Wrapper“ einbettet, um absolute mathematische Genauigkeit zu gewährleisten.

## 📊 Die Technische Infografik der Woche

![Multi-region disaster recovery for Amazon API Gateway WebSocket APIs](https://d2908q01vomqb2.cloudfront.net/fc074d501302eb2b93e2554793fcaf50b3bf7291/2026/10/12/ARCHBLOG-1349-1-2.png)

### Architekturanalyse:
Diese Infografik stammt aus dem Artikel [*Multi-region disaster recovery for Amazon API Gateway WebSocket APIs*](https://aws.amazon.com/blogs/architecture/multi-region-disaster-recovery-for-amazon-api-gateway-websocket-apis/) von AWS Architecture und stellt ein Muster für **Notfallwiederherstellungspläne (Disaster Recovery) über mehrere Regionen für zustandsbehaftete, ereignisgesteuerte APIs (stateful WebSockets)** vor.

*   **Gelöstes Architekturproblem:** Im Gegensatz zu stateless REST-APIs halten WebSocket-Verbindungen einen persistenten Sitzungszustand. Bei einem regionalen Ausfall muss der Failover nicht nur den Datenverkehr umleiten, sondern auch den Anwendungszustand wiederherstellen.
*   **Schlüsselkomponenten:**
    1. **Routing & Gesundheitsprüfung:** Amazon Route 53 überwacht die primäre Region (`us-east-1`) über Kontroll-Tags (Canary Health Checks via EventBridge und CloudWatch).
    2. **Serverless-Ausführungsschicht:** API Gateway WebSocket in Kombination mit AWS Lambda zur Isolierung der Geschäftslogik.
    3. **Datenreplikation:** DynamoDB Global Tables sorgt für asynchrone Multi-Region-Replikation mit Latenzen unter einer Sekunde in die sekundäre Region (`us-west-2`).
*   **Lehre für unsere Bank:** Dieses Muster ist direkt auf unsere Echtzeit-Bankplattformen (Transaktionsbenachrichtigungen, Handel, sichere Nachrichtenübermittlung) anwendbar, die eine RTO/RPO nahe Null ohne die Komplexität physischer Infrastrukturverwaltung erfordern.

## 🗺️ Die Strategische Karte (Wardley Map) der Woche

![Wardley Map - Positionierung Strategischer Komponenten](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiu57QR02tkbGRD-7d7sxw-sOXmZ6NYJ5jBvbBnzSSUugQx-Asn5OhFI-P3TU0VSd5ldgb4JcnOEvEIe9NzYA99VkgY-hr7MQeSGMX15R82NMdpwou7Jy48E-48MLqnw6IOto2-DQCQ829Ta_XB9igN6KAkyE8TqfPmWYhXBy7S2-nt8ymYxcv83Q/w400-h236/Map02.png)
*Originalquelle: [Simon Wardley (Gardeviance)](https://blog.gardeviance.org/2024/02/a-good-enough-map.html)*

### Strategische Analyse der Karte:

1.  **Vertikale Achse (Wertschöpfungskette):** Von den sichtbaren Nutzeranforderungen oben bis zu den unsichtbaren Infrastrukturkomponenten unten auf der Karte.
2.  **Horizontale Achse (Entwicklung):** Analyse der technologischen Positionierung (*Genesis -> Custom-Built -> Product/Service -> Commodity/Utility*).
3.  **Lehren & Strategische Bewegungen für Enterprise-KI:**
    *   **Kommodifizierung von LLMs und Compute:** Die Inferenz-Infrastruktur (GPUs, vLLM-Container, Roh-LLM-APIs) bewegt sich schnell in Richtung *Commodity/Utility*. Es gibt keinen Wettbewerbsvorteil darin, eine eigene Low-Level-Inferenz-Engine zu entwickeln – außer in Fällen extremer Souveränität.
    *   **Verschiebung von AI Gateways zum Produkt:** Komponenten für semantisches Routing, Kontextkontrolle und Auditierbarkeit verlassen den *Custom-Built*-Bereich und werden zu Standardprodukten (z. B. Microsoft Foundry, Cloudflare AI Gateway).
    *   **Organisatorische Trägheit:** Der wahre Differenzierungsfaktor für die Bank liegt nun auf der oberen Ebene der Wertschöpfungskette: **die Qualität der Geschäftsmodelle, Ontologien (GraphRAG) und die Steuerungslogik agentischer Autonomie**. Eigenentwicklungen auf der niedrigen Orchestrierungsebene sind angesichts emergenter Standards eine Ressourcenverschwendung.

## 🚀 Pilotprojekte – Start innerhalb von 3 Monaten

Um diese Erkenntnisse in unsere technologische Roadmap zu integrieren, schlagen wir 3 pragmatische Pilotprojekte vor, die noch in diesem Quartal gestartet werden sollten.

### Projekt 1: **AI Gateway & Control Plane für FinOps mit LLM-Modellen**
*   **Ziel**: Validierung der Implementierung eines zentralen AI-Gateways zur Interzeption, Prüfung und Regulierung von Token-Streams zu proprietären und Open-Source-LLMs.
*   **Teamumfang**: ~10 Personen (1 Lead Architect, 2 DevOps/Platform Engineers, 3 Backend Engineers (Go/Python), 1 FinOps-Spezialist, 1 SecOps Lead, 1 Product Owner, 1 QA Automation Engineer).
*   **Dauer & Meilensteine**:
    *   *Monat 1:* Bereitstellung des Routing-Proxys (z. B. AI Gateway) und Anbindung an Azure OpenAI / AWS Bedrock.
    *   *Monat 2:* Implementierung von Echtzeit-Budgetobergrenzen (Rate-Limiting pro Anwendung) und PII/DLP-Maskierung.
    *   *Monat 3:* Tests für dynamisches Failover (Smart Model Routing zu Open-Weight-Modellen) und FinOps-Dashboard.
*   **Erfolgsmetriken**: 100 % der LLM-Anfragen werden geprüft, ohne PII-Lecks; 20 % Kostensenkung für Tokens durch intelligentes Routing.
*   **Risiken**: Zusätzliche Latenz durch den Proxy (Abhilfe: Edge-Hosting des Proxys und semantisches Caching häufiger Antworten).

### Projekt 2: **Rahmenwerk für gestufte Autonomie von KYC-Compliance-Agenten**
*   **Ziel**: Validierung der „Graduated Autonomy“-Architektur, um einem KI-Agenten die Durchführung regulatorischer KYC-Prüfungen mit dynamischer Anpassung der Berechtigungen basierend auf dem Vertrauensscore zu ermöglichen.
*   **Teamumfang**: ~10 Personen (1 Solution Architect, 2 AI/LLM Engineers, 2 Backend Engineers (Java/Spring), 1 Data Engineer (Graph-Datenbanken), 1 Compliance/KYC-FachExperte, 1 SecOps, 1 Product Owner, 1 QA Engineer).
*   **Dauer & Meilensteine**:
    *   *Monat 1:* Modellierung von Entscheidungsregeln über eine Sicherheitsrichtlinien-Engine (z. B. Cedar) und Ausführungssandbox.
    *   *Monat 2:* Integration deterministischer Wrapper für Finanzberechnungen und Kopplung mit GraphRAG (Amazon Neptune/Neo4j).
    *   *Monat 3:* Bereitstellung der Human-in-the-Loop-(HITL)-Eskalationsschleife und Verhaltensausrichtungs-Audit.
*   **Erfolgsmetriken**: Null unautorisierte Aktionen in vollständiger Autonomie; 35 % Reduzierung der Bearbeitungszeit für einfache KYC-Fälle.
*   **Risiken**: Halluzinationen des Agenten bei regulatorischen Kriterien (Abhilfe: Obligatorische Validierung durch strikte deterministische Funktionen vor jeder Entscheidung).

### Projekt 3: **Kontextfilter und Schutzmechanismen für KI-gestützte Code-Reviews**
*   **Ziel**: Behebung des Engpasses bei Pull Requests durch Integration eines zielgerichteten Code-Review-Agenten (fokussiert auf den genauen Diff), um Störfaktoren vor der manuellen Freigabe zu eliminieren.
*   **Teamumfang**: ~10 Personen (1 Tech Lead / Ingenieursarchitekt, 4 Senior Entwickler (Java/TypeScript), 2 DevOps/CI-CD Engineers, 1 DevSecOps Engineer, 1 Product Owner, 1 Agile Coach).
*   **Dauer & Meilensteine**:
    *   *Monat 1:* Definition von Kontextabgrenzungsregeln (Scoping auf den Diff) und Entfernung überflüssiger Anweisungen nach GitHub Copilot-Patterns.
    *   *Monat 2:* Integration in die CI/CD-Pipeline (GitHub Actions / GitLab CI) mit automatischer Risikobewertung von PRs.
    *   *Monat 3:* Messung der Developer Experience (DevEx) und Analyse der Akzeptanzrate generierter Hinweise.
*   **Erfolgsmetriken**: 25 % Reduzierung der Pull-Request-Zykluszeit; keine Qualitätsverschlechterung in der Abnahmephase.
*   **Risiken**: Blindes Absegnen („Rubber-Stamping“) durch Entwickler (Abhilfe: Obligatorische explizite Begründung durch den Reviewer bei Hochrisiko-PRs).

---
**💬 Diskussionsfrage:** Angesichts der massiv steigenden Menge an KI-generiertem Code und der Komplexität multi-agentenbasierter Architekturen – wie geht Ihre Organisation mit dem Engpass bei Code-Reviews und der Kontrolle der LLM-Kosten um?
