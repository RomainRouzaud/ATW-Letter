# 🚀 Industrielle Beherrschung von KI: Governance von generiertem Code und autonomen Agenten

Liebe Teams, liebe Kolleginnen und Kollegen,

die dieswöchige Technologiebeobachtung dreht sich um eine unabweisbare Erkenntnis: **Das Zeitalter der kreativen KI-Entdeckung weicht der Forderung nach industrieller, budgetärer und sicherheitstechnischer Beherrschung.** Während die Kosten für den „ersten Diff“ durch automatisierte Codegenerierung sinken, verlagert sich die tatsächliche Belastung für das IT-System nun auf die Governance des Kontexts, die kritische Codeprüfung und die Kontrolle der *TCO (Total Cost of Ownership)* von Anwendungen.

Angesichts des Aufkommens von Architekturen mit **autonomen Agenten mit abgestufter Autonomie**, des Wechsels von KI-Integrationsprotokollen zu **Stateless** und der Notwendigkeit einer **aktiven Resilienz** gegenüber dem Risiko von Dienstabbau in Cloud- und LLM-Umgebungen muss unsere Architekturstrategie Pragmatismus mit ingenieurtechnischer Strenge verbinden.

Gute Lektüre!

---

## 1. 🔄 Rationalisierung & Vereinfachung der IT-Landschaft

Die größte Herausforderung bei der Modernisierung großer Finanzunternehmen besteht nicht in der Einführung neuer Technologien, sondern in unserer Fähigkeit, Betriebsmodelle und Aufnahmeanforderungen weiterzuentwickeln – ohne dabei in „Legacy“-Reflexe zu verfallen.

* **Überwindung der „Legacy-auf-Cloud“-Transpositionsverzerrung**: In seinem Beitrag [*The digital grass isn’t greener. It isn’t grass.*](https://architectelevator.com/transformation/digital-grass-greener/) warnt Gregor Hohpe vor dem klassischen Fehler, traditionelle Kontrollzwänge auf Cloud- und digitale Umgebungen zu übertragen. Für Banken erfordert die digitale Transformation, die Natur von Kosten und Governance-Entscheidungen neu zu denken, anstatt Silos der Genehmigung auf modernen Architekturen zu replizieren.
* **Aktive Resilienz gegen Architekturdrift**: Microsoft Azure betont in [*Your architecture diagram is not your resilience*](https://azure.microsoft.com/en-us/blog/your-architecture-diagram-is-not-your-resilience/), dass die Resilienz eines IT-Systems kein statischer Zustand ist, der in einem Diagramm festgehalten wird, sondern eine dynamische Eigenschaft, die kontinuierlich getestet werden muss. Mit der Integration von KI-Abhängigkeiten (Inferenz-APIs, RAG-Pipelines) müssen Systeme so gestaltet sein, dass sie auch bei Ausfällen oder Halluzinationen eines Partner-KI-Modells stabil funktionieren.
* **Digitale Souveränität und Banken-Cloud**: AWS formalisiert sein [*Digital Sovereignty Lens for the Well-Architected Framework*](https://aws.amazon.com/blogs/architecture/announcing-the-aws-digital-sovereignty-well-architected-lens/), das auf fünf Säulen basiert: Datenlokalisierung, Zugriffskontrollen, Business Continuity, Portabilität und Auditierbarkeit. Ein essenzieller Rahmen für unsere Entscheidungen zur hybriden Hosting-Strategie.
* **FinOps & Effizienz auf Hardware-Ebene**: Cloudflare zeigt in [*Saving another 100TB of RAM with math (and Rust)*](https://blog.cloudflare.com/saving-100-tb-of-ram-with-math/) und [*DNS Cache Memory Optimization*](https://blog.cloudflare.com/dns-cache-memory-optimization-1111/), dass eine algorithmische Neugestaltung auf niedriger Ebene (konsistentes Hashing, Rust-Strukturen) Hundert Terabyte RAM einsparen kann. Netflix teilt seinerseits [*Stratum Container Right-Sizing*](https://netflixtechblog.medium.com/netflix-stratum-media-processing-automated-container-right-sizing-ddf9aa68a801?source=rss-c3aeaf49d8a4------2), ein automatisiertes System zur dynamischen Anpassung von Speicher und CPU, um übermäßiges vorsorgliches Überdimensionieren von Containern zu vermeiden.

## 2. 🏗️ Skalierbare Architektur & Software Engineering

Die Proliferation von durch KI generiertem Code verlagert den Flaschenhals im Software Engineering vom *Coding* hin zu *Code Review* und *Kontextmanagement*.

* **Das AI-Gateway-Pattern zur Entkopplung von LLM-Evolutionen**: InfoQ stellt in [*An Evolutionary Architecture Pattern for Managing AI’s Pace of Change*](https://www.infoq.com/articles/evolutionary-architecture-pattern/) die zentrale Rolle von AI Gateways vor. Dieses Pattern ermöglicht die Zentralisierung des semantischen Routings, der Sicherheitsfilterung und der Auditierbarkeit, ohne die geschäftskritischen Anwendungskomponenten zu beeinflussen.
* **MCP Stateless: Deutliche Vereinfachung der Skalierbarkeit**: AWS Architecture analysiert das große Update von [*Model Context Protocol (MCP went stateless)*](https://aws.amazon.com/blogs/architecture/mcp-went-stateless-is-your-aws-mcp-server-deployment-well-architected/). Durch die Entfernung der Sitzungszustandsverwaltung aus dem Basisprotokoll eliminieren Agentenarchitekturen *Sticky Sessions* und lassen sich nun über einfache horizontale Round-Robin-Routing-Gateways integrieren. Luca Rossi erläutert zudem Best Practices im Design in [*How to Design a Good MCP Server*](https://refactoring.fm/p/how-to-design-a-good-mcp-server/).
* **Echtzeit-Observabilität und Resilienz von Abhängigkeiten**: Netflix teilt seine Erfahrungen zur dynamischen Topologie-Kartierung von Diensten über eBPF-Streams und Kafka in [*Building Service Topology at Scale*](https://netflixtechblog.com/building-service-topology-at-scale-architecture-challenges-and-lessons-learned-f4b792f3f0d8?source=rss-c3aeaf49d8a4------2) und betont dabei den reaktiven Backpressure (*reactive backpressure*), um Systeme bei schweren Vorfällen zu schützen.

---

## 3. 🧠 Daten & Agentic AI

Agentic AI entwickelt sich vom konversationellen Gadget zu einem autonomen verteilten System, das eine ingenieurtechnische Präzision erfordert, die der von Transaktionssystemen entspricht.

* **Die „Orchestrator-Steuer“ und die Entkopplung des Kontexts**: In [*The Orchestrator's Tax*](https://martinfowler.com/articles/orchestrator-tax.html) erinnert Martin Fowler daran, dass der Hauptvorteil einer Multi-Agenten-Architektur nicht nur in der parallelen Ausführung liegt, sondern im Schutz des Kontextfensters (*context window*) des Hauptorchestrators vor kognitiver Überlastung.
* **Vertrauen und gestufte Autonomie**: AWS Architecture formalisiert das Framework [*Closing the AI agent trust gap with graduated autonomy*](https://aws.amazon.com/blogs/architecture/closing-the-ai-agent-trust-gap-with-graduated-autonomy/). Statt binärer Zugriffsrechte (Alles-oder-nichts) erhalten autonome Agenten dynamische Berechtigungen, die auf ihrem gemessenen Zuverlässigkeitsniveau und der Rückgängigkeit ihrer Handlungen basieren.
* **Agent-First-Plattformen und Identitätsmanagement**: Microsoft führt in [*Designing agent-first platforms*](https://azure.microsoft.com/en-us/blog/designing-agent-first-platforms-what-changes-when-agents-do-the-work/) das Konzept von *Agent-First*-Plattformen ein, die auf Entra Agent ID setzen, um Agenten eine eigene, überprüfbare und auditierbare Identität in den Unternehmensprotokollen zu verleihen.
* **Anbindung von KI an deterministische und kontextuelle Systeme**: Neo4j demonstriert in [*What is contextual retrieval?*](https://neo4j.com/blog/agentic-ai/contextual-retrieval/) den Mehrwert von Wissensgraphen (GraphRAG) für die Langzeitspeicherung und Entscheidungsnachverfolgbarkeit von Agenten.
* **Industrialisierung der Bewertung (LLM-as-a-Judge)**: Netflix beschreibt in [*The Lifecycle of LLM-as-a-Judge*](https://netflixtechblog.medium.com/the-lifecycle-of-llm-as-a-judge-building-aligning-and-monitoring-at-scale-c95bd8283508?source=rss-c3aeaf49d8a4------2) sein umfassendes Framework für kontinuierliche Bewertungen und betont dabei die menschliche Rückkopplungsschleife (*Human-in-the-Loop*), um die stille Abweichung der Bewertungsmodelle zu vermeiden.

## 4. 💻 Agent-Entwickler & Augmentierter Entwickler

Die Kosten der Code-Review im Zeitalter der LLMs verlagern den Wert der Ingenieursarbeit hin zu Kontextbeherrschung und Review-Qualität.

* **Die Kosten der Code-Review im Zeitalter der LLMs**: GitHub Engineering analysiert in [*The cost of saying yes has changed*](https://github.blog/engineering/the-cost-of-saying-yes-has-changed/) und [*Better tools made Copilot code review worse*](https://github.blog/ai-and-ml/github-copilot/better-tools-made-copilot-code-review-worse-heres-how-we-actually-improved-it/), wie sich die Ingenieurskosten verschieben. Während das Schreiben einer ersten Version kaum noch Kosten verursacht, bleibt das entscheidende menschliche Kriterium die langfristige Besitzkosten (Sicherheit, Compliance, Wartung). GitHub hat seine Kosten für automatisierte Reviews sogar um 20 % gesenkt, indem es die unnötige Anhäufung von Kontext reduzierte, um die gezielte Fokussierung eines menschlichen Reviewers nachzuahmen.

---

## 5. 🏦 KI & Bankgeschäfte

In einem stark regulierten Sektor muss probabilistische KI streng durch deterministische und prüfbare Mechanismen eingehegt werden.

* **KI an deterministische Systeme koppeln**: Capital One betont in [*Beyond the hallucination: Why AI needs deterministic math*](https://medium.com/capital-one-tech/beyond-the-hallucination-why-ai-needs-deterministic-math-aa9c448479ab?source=rss----3db3a67cb648---4), dass probabilistische KI niemals direkt finanzielle Berechnungen ausführen sollte. Die richtige Architektur umgibt das LLM mit *deterministischen Wrappern*, die die regulatorische Konformität (BCBS 239, DSGVO) und die Nachverfolgbarkeit von Entscheidungen gewährleisten.

---

## 📊 Die Technische Infografik der Woche

![Running Apache Spark Jobs on IBM watsonx.data](https://cdn-images-1.medium.com/max/1024/1*iEnJfBaAgT9D6-V7aF5WxQ.png)
*Quelle: [IBM Data & watsonx — Running Apache Spark Jobs on IBM watsonx.data](https://medium.com/ibm-data-ai/running-apache-spark-jobs-on-ibm-watsonx-data-1467f3b7b1f0?source=rss----59d66ec33f83---4)*

### Entschlüsselung für die Bankenarchitektur:

Die oben dargestellte Architektur veranschaulicht die Modernisierung großskaliger Datenverarbeitungsprozesse auf der Plattform **IBM watsonx.data** – ein Muster, das besonders gut zu den Anforderungen der Bankenbranche passt.

1. **Entkopplung von REST-API & Asynchroner Ingestion**: Im Gegensatz zu Legacy-Ansätzen, die auf `spark-submit` mit direktem Zugriff auf die Rechenknoten setzen, erfolgt der Einstieg hier über eine **IAM-gesicherte REST-API**. Dies ermöglicht die Orchestrierung analytischer Batch-Jobs aus unseren Unternehmens-Schedulern (z. B. Control-M oder Airflow), ohne die Ausführungsinfrastruktur freizulegen.
2. **Lakehouse-Architektur & Offenes Format (Apache Iceberg)**: PySpark-Jobs transformieren die Daten und laden strukturierte Daten direkt in **Cloud Object Storage (COS)** im **Apache-Iceberg-Format**. Für unsere Gruppe bietet dieses Muster eine vollständige Interoperabilität zwischen Analyse-Engines (Presto, Spark, Db2) ohne physische Datenredundanz und adressiert damit direkt unsere FinOps-Herausforderungen.
3. **Sicherheit, Prüfbarkeit & Nachverfolgbarkeit**: Die native Integration der IAM-Zugriffskontrolle auf jeder Stufe (Job-Einreichung, Zugriff auf den Python-Code-Bucket, Schreiben in die Zieltabelle) garantiert eine Nachverfolgbarkeit, die den regulatorischen Anforderungen (BCBS 239 und DSGVO) entspricht – ein entscheidender Faktor bei Audits unserer regulatorischen Pipelines.

## 🗺️ Die Strategische Karte (Wardley Map) der Woche

![Wardley Map - A good enough map](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEis7Jrf_1Hy_mo_wV3aRbkan8-1IbQI1YhzuyWJt4soGNWFQvA6tL1tV5QKk_-A0iRR1HcyEzpGqZkHGU0AGpn390Y5hR2DB20-nwrbNfEqrmrK5rrjLjdeofZfCzs6CHyrXVSaH8lFMT9UdSkLM7DfCbt2zDrIXqkLFadV4Xg6H4sTn-StJzlWKQ/w400-h281/graph.png)
*Quelle: [Simon Wardley (Gardeviance) — A good enough map](https://blog.gardeviance.org/2024/02/a-good-enough-map.html)*

### Strategische Architekturanalyse:

Die Anwendung der Wardley-Mapping-Methode auf unsere Cloud- und KI-Infrastrukturen zeigt bedeutende industrielle Verschiebungen auf:

1. **Kommodifizierung von Infrastruktur- und Rechenkomponenten**: Die horizontale Achse (von *Genesis* zu *Commodity*) bestätigt, dass Inferenzrechnen, Objektspeicher und Containerausführung heute öffentliche Versorgungsleistungen (*Commodities*) sind. Der Versuch, benutzerdefinierte Hosting-Plattformen aufzubauen, anstatt verwaltete Cloud-Dienste (auf GCP, AWS oder IBM Cloud) zu nutzen, erzeugt eine schädliche organisatorische Trägheitsschuld.
2. **Wertverschiebung hin zu Geschäfts- und Kontextdaten**: Während Basissprachmodelle (LLM) schnell in die Kategorie standardisierter Produkte/*Commodities* übergehen (begünstigt durch den Aufstieg von *open-weight*-Modellen), verlagert sich der eigentliche differenzierende Wert der Bank die vertikale Wertschöpfungskette hinauf. Der Wert liegt nun in unseren **Wissensgraphen (GraphRAG)**, unseren **semantischen Referenzsystemen** und unserer Fähigkeit, den Anwendungskontext zu sichern.
3. **Organisatorische Trägheit und architektonische Antwort**: Die Karte hebt die Trägheit hervor, die durch traditionelle Genehmigungsprozesse verursacht wird, wenn sie auf Komponenten angewendet werden, die sich in Richtung *Commodity* entwickeln. Die Einrichtung **agnostischer Gateways (AI Gateways)** und die Übernahme **zustandsloser Standards (wie MCP)** stellen den strategischen Hebel dar, um unsere Entwicklungsteams zu entlasten und gleichzeitig die Unternehmenskontrollbarriere aufrechtzuerhalten.

---

## 🏢 Skalierte Echtprojekte

* **Netflix — Automatisierte Container-Größenanpassung**: Das System [*Stratum*](https://netflixtechblog.medium.com/netflix-stratum-media-processing-automated-container-right-sizing-ddf9aa68a801?source=rss-c3aeaf49d8a4------2) passt CPU und Speicher dynamisch an und bekämpft so das vorsorgliche Überdimensionieren im Maßstab von Tausenden von Diensten.
* **Cloudflare — Niedrigstufige Speicheroptimierung**: Dank [*mathematischer Optimierung und Rust*](https://blog.cloudflare.com/saving-100-tb-of-ram-with-math/) spart Cloudflare 100 TB RAM in seiner globalen DNS-Infrastruktur ein.
* **GitHub — KI-gestützte Code-Review im großen Maßstab**: Durch die Beschränkung der Kontextakkumulation hat GitHub die Kosten für automatisierte Reviews mit [*Copilot*](https://github.blog/ai-and-ml/github-copilot/better-tools-made-copilot-code-review-worse-heres-how-we-actually-improved-it/) um 20 % gesenkt und damit gezeigt, dass gezielte Fokussierung menschliche Expertise besser nachahmt.
* **Netflix — Echtzeit-Service-Topologie**: Über [*eBPF und Kafka*](https://netflixtechblog.com/building-service-topology-at-scale-architecture-challenges-and-lessons-learned-f4b792f3f0d8?source=rss-c3aeaf49d8a4------2) kartiert Netflix seine Abhängigkeiten dynamisch mit reaktiver Gegenwirkung für Resilienz.

## 🚀 Pilotprojekte – Umsetzung innerhalb von 3 Monaten

Um aus dieser Marktbeobachtung operativen Mehrwert zu generieren, schlagen wir 4 Pilotprojekte (*PoC / MVP*) vor, die direkt auf unsere strategischen Prioritäten ausgerichtet sind:

### Projekt 1: Bereitstellung eines **AI Gateway** & **MCP Stateless**
- **Ziel**: Validierung der Fähigkeit eines zentralen Gateways, semantische Routing-Regeln, Kostenkontrolle und Sicherheitsvorgaben auf stateless MCP-Tool-Server anzuwenden – ohne Latenzverschlechterung (<15 ms Overhead).
- **Teamumfang**: 1 Lösungsarchitekt, 2 DevOps/Cloud-Ingenieure, 3 Backend-Entwickler (Go/Java), 2 Sicherheitsingenieure, 1 Data Engineer, 1 Tech Lead (~10 Personen).
- **Dauer & Meilensteine**:
  - *M1*: Bereitstellung des AI Gateway in einer Sandbox-Umgebung und Implementierung des MCP-Stateless-Protokolls für 2 interne Dienste.
  - *M2*: Integration des dynamischen Routings (internes Open-Weight-Modell vs. extern verwaltete API) und Einbindung von Sicherheitsvorkehrungen.
  - *M3*: Lasttest (1000 req/s) und Auswertung der FinOps-Metriken.
- **Erfolgsmetriken**: 100 % der Anfragen mit klarer Identitätszuordnung; 25 % Kostensenkung für Tokens durch intelligentes Routing; zusätzliche Antwortzeit < 15 ms.
- **Risiken**: Latenz beim semantischen Routing ➔ Einsatz ultra-leichter Modelle (z. B. Small Language Models / Mixture of Experts) auf der Edge-Proxy-Ebene.

---

### Projekt 2: Framework für **gestufte Autonomie** von IT-Support-Agenten
- **Ziel**: Test eines dynamischen Berechtigungsmodells (*Graduated Autonomy*), bei dem ein KI-Agent Remediation-Maßnahmen im IT-System basierend auf seinem Vertrauensscore und der Reversibilität der Aktionen durchführt.
- **Teamumfang**: 1 Sicherheitsarchitekt/IAM, 2 Python/AI-Entwickler, 2 SRE-Ingenieure, 1 Tech Lead, 2 IT-Operations-Domänenexperten, 1 Product Owner, 1 UX-Designer (~10 Personen).
- **Dauer & Meilensteine**:
  - *M1*: Modellierung der Cedar/IAM-Zugriffsrichtlinien und Definition der Reversibilitätsmatrix für IT-Aktionen.
  - *M2*: Entwicklung des Infrastruktur-Agents mit Anbindung an Bedrock AgentCore / Azure Foundry und Integration der menschlichen Freigabe (*Human-in-the-Loop*).
  - *M3*: Eingeschränkte Produktionsbereitstellung für Passwortrücksetzungen und Diagnose von Minor Incidents.
- **Erfolgsmetriken**: Keine nicht autorisierte destruktive Aktion; 40 % Reduktion der durchschnittlichen Lösungszeit (MTTR) im Pilotbereich; 100 % Audit-Traceability.
- **Risiken**: Unkontrollierte Eskalation von Berechtigungen ➔ Strenge Isolation des Richtlinienkontrollprozesses außerhalb der Agenten-Laufzeit (*out-of-process Policy Engine*).

---
---
### Projekt 3: **FinOps-Optimierung** durch automatisiertes **Right-Sizing von Containern**
- **Ziel**: Implementierung eines Mechanismus zur automatischen Anpassung von CPU-/Speicherressourcen (*Container Right-Sizing*) nach dem Netflix-Stratum-Modell in unseren Kubernetes-Clustern (AKS/EKS).
- **Teamumfang**: 1 Cloud-Architekt, 3 FinOps/Platform-Ingenieure, 2 Kubernetes-Entwickler, 1 Performance-Experte, 1 Tech Lead, 1 Product Owner (~9 Personen).
- **Dauer & Meilensteine**:
  - *M1*: Bereitstellung von Observability-Sonden und Sammlung realer Verbrauchsdaten in einem nicht-kritischen Application-Namespace.
  - *M2*: Implementierung des Algorithmus zur Lastprofilanalyse und Generierung automatisierter Empfehlungen für Container-Aufteilungen.
  - *M3*: Aktivierung des automatischen Skalierens in Staging- und Pre-Production-Umgebungen.
- **Erfolgsmetriken**: Mindestens 20 % Reduktion ungenutzter reservierter CPU-/Speicherressourcen; keine *Out-Of-Memory*-Fehler (OOM) bei Lasttests.
- **Risiken**: Unterprovisionierung bei unerwarteten Lastspitzen ➔ Festlegung minimaler, unverletzlicher Sicherheitspuffer und Integration mit KEDA-Metriken.

---
---
### Projekt 4: **Kontinuierliche Bewertung von LLM-Drifts** mit dem **„LLM-as-a-Judge“-Pattern**
- **Ziel**: Aufbau einer automatisierten Pipeline zur Qualitätsbewertung generativer Antworten für einen Banken-Anwendungsfall (Regulatory-Compliance-Analyse) mit menschlicher Alignment-Schleife.
- **Teamumfang**: 1 Data/AI-Architekt, 3 Data Scientists / ML-Ingenieure, 2 Backend-Entwickler, 2 Compliance-Fachexperten, 1 Data-Governance-Manager, 1 PO (~10 Personen).
- **Dauer & Meilensteine**:
  - *M1*: Erstellung des Referenzdatensatzes („Gold Dataset“) mit dem Compliance-Team und Auswahl des Bewertungsmodells.
  - *M2*: Bereitstellung der automatisierten Bewertungspipeline und Einrichtung von Metriken für Treue, Relevanz und Sicherheit.
  - *M3*: Simulation von Verhaltensdrifts und Validierung der Fähigkeit des Systems, nicht-konforme Antworten zu erkennen und zu blockieren.
- **Erfolgsmetriken**: Übereinstimmungsrate zwischen LLM-Judge und menschlicher Bewertung > 90 %; Erkennung von Halluzinationen in unter 2 Sekunden.
- **Risiken**: Verzerrung oder Drift des Judge-Modells selbst ➔ Regelmäßige Blind-Audits durch zufällige Stichproben, die Fachexperten vorgelegt werden.

---
**💬 Diskussionsfrage:** Angesichts der explodierenden Kosten durch übergroße Kontextfenster: Sollten Sie die strikte Begrenzung des an ein Hauptmodell gesendeten Kontexts priorisieren – oder massiv in verteilte Multi-Agent-Architekturen investieren, trotz der damit verbundenen *„Orchestrierungs-Steuer“*?
