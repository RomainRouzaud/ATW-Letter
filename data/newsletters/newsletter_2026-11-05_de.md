# 🚀 Technologie-Beobachtung #124: Das Zeitalter der Agentenarchitektur und der augmentierten Ingenieurskunst

Diese Woche bestätigt die Technologie-Beobachtung einen entscheidenden Wandel in unseren Praktiken: Wir gehen von der experimentellen "Chat-basierten" Nutzung zu einer **industriellen Agenten-Ingenieurskunst** über. Der Fokus liegt nicht mehr nur auf der Codegenerierung, sondern auf Governance, Stückkosten (FinOps) und der Beherrschung von Abhängigkeitsketten in komplexen Systemen.

## 1. 🔄 Rationalisierung & Vereinfachung der IT-Landschaft

Die zentrale Lehre aus den Erfahrungen von Netflix und Cloudflare ist klar: Leistung ist eine Funktion der Einfachheit. Cloudflare sparte 100 TB RAM durch algorithmische Optimierungen (konsistentes Hashing in Rust), während Netflix seine Flink-Autoscaling-Systeme neu bewertet, um auf Community-Open-Source zu standardisieren. Für eine große Bank unterstreicht dies die Bedeutung, die Proliferation proprietärer Komponenten ("build vs. adopt") zu vermeiden und sich auf robuste, standardisierte Grundlagen zu konzentrieren.

- [Speicheroptimierung bei Cloudflare](https://blog.cloudflare.com/saving-100-tb-of-ram-with-math/)
- [Autoscaling von Apache Flink bei Netflix](https://netflixtechblog.com/a-tale-of-two-flink-autoscalers-e9f6a1b1492b)

## 2. 🏗️ Skalierbare Architektur & Software-Engineering

Das Aufkommen von **AI Gateways** und dem **Model Context Protocol (MCP)** ist ein zentrales Thema für unsere Architektur. Diese Muster ermöglichen die Entkopplung von KI-Modellen von unseren Anwendungen und bieten einen einzigen Kontrollpunkt für Audit, Compliance und Sicherheit. Der Übergang zu *stateless* Architekturen für das MCP-Protokoll ist eine Schlüsselmöglichkeit für unsere Serverless-Bereitstellungen (AWS Lambda, Bedrock) und ermöglicht horizontale Skalierbarkeit ohne komplexes Session-Management.

- [AI Gateway und evolutionäre Architektur](https://www.infoq.com/articles/evolutionary-architecture-pattern/)
- [MCP und Stateless-Architektur](https://aws.amazon.com/blogs/architecture/mcp-went-stateless-is-your-aws-mcp-server-deployment-well-architected/)

## 3. 🧠 Daten & Agentic AI

Daten bleiben der Treibstoff, doch ihre Struktur wird nun von den Anforderungen der Agenten bestimmt. Erfahrungen mit **GraphRAG** (Kombination von graphenbasierten Datenbanken wie Amazon Neptune mit LLMs) zeigen eine drastische Reduzierung (bis zu 90%) des Aufwands für die Geschäftsmodellierung. Durch die Verankerung von LLMs in strengen Ontologien eliminieren wir das Risiko von Halluzinationen und gewährleisten die für unsere KYC/AML-Prozesse erforderliche regulatorische Konformität.

- [MUFG Bank: 90% Effizienzsteigerung bei der Modellierung](https://aws.amazon.com/blogs/database/how-mufg-bank-aims-to-cut-flowchart-work-by-up-to-90-with-ontology-grounded-ai-on-amazon-neptune-and-amazon-bedrock/)
- [Kontextuelle Abfrage und GraphRAG](https://neo4j.com/blog/agentic-ai/contextual-retrieval/)

## 4. 💻 Entwickler-Agent & augmentierter Entwickler

Wir betreten das Zeitalter des **augmentierten Software-Engineerings**. Agenten sind nicht mehr nur Eingabehilfen, sondern Orchestratoren (z. B. Claude Code, Qodo).

- **Das Produktivitätsparadoxon**: Tools wie GitHub Copilot (über sein Java-SDK) oder Cursor verändern die Art der Arbeit. Der Engpass hat sich vom Codieren zur Code-Review verlagert.
- **Governance und Sicherheit**: Die Automatisierung von Reviews und Tests durch Agenten (z. B. Google Mantis) ist nun unverzichtbar. Dennoch müssen wir wachsam gegenüber *Skill Decay* (Erosion technischer Fähigkeiten) bleiben: Der Mensch muss weiterhin der "Pilot" sein, der die architektonische Struktur validiert.
- **Infrastruktur**: GitHub und Anthropic definieren die Versionskontrolle neu, um Agenten zu unterstützen, die "kontinuierlich codieren", ohne Repositories zu sperren.

- [GitHub Copilot SDK für Java](https://github.blog/engineering/using-the-github-copilot-sdk-for-java/)
- [Governance von Entwickler-Agenten mit JetBrains](https://blog.jetbrains.com/ai/2026/11/livestream-scaling-agentic-development-with-air-governance/)

## 5. 🏦 KI & Bankgeschäfte

In einem stark regulierten Sektor wie dem Bankwesen wirft die Einführung von **Agentic AI** spezifische Herausforderungen in den Bereichen Compliance und Governance auf. Das Beispiel der **MUFG Bank** zeigt, wie die Verankerung von LLMs in strengen Ontologien die für **KYC/AML-Prozesse** erforderliche regulatorische Konformität gewährleistet – bei gleichzeitiger drastischer Reduzierung des Aufwands für die Geschäftsmodellierung. Für eine große Bankengruppe unterstreicht dies die Bedeutung, die Proliferation proprietärer Komponenten zu vermeiden und sich stattdessen auf robuste, standardisierte Grundlagen zu konzentrieren.

---

## 📊 Die Technische Infografik der Woche

![Analyse der Validierung von KI-Modellen durch deterministische Tests (Google Cloud/Vertex AI)](https://cdn-images-1.medium.com/max/1024/1*L-sfIHDoKW1COd8Dyq7Pkg.png)

*Quelle: [Google Cloud Community – A New Model Is Not an Upgrade Until Your Evals Say So](https://medium.com/google-cloud/a-new-model-is-not-an-upgrade-until-your-evals-say-so-3bdd72d1d97e)*

**Analyse**: Dieses Schema veranschaulicht die zentrale Bedeutung deterministischer Tests (basierend auf **Pydantic-Schemata** und Compliance-Tests) bei der Integration neuer LLMs. Vor der Schema-Korrektur war die Übereinstimmungsrate mit den Geschäftsanforderungen gering. Danach stieg die Performance deutlich an.
**Operative Lehre**: Ein Agent sollte **niemals** ohne eine umfassende Suite struktureller Tests (Canary-Tests, Schema-Validierung) in Produktion gehen. In einer Bank stellt ein Agent, der ein falsches Transaktionsdateiformat generiert, ein kritisches Risiko dar.

---

## 🗺️ Die Strategische Karte (Wardley Map) der Woche

![Wardley Map – Die Evolution des Application Stacks & Serverless](https://cdn-images-1.medium.com/max/1024/1*-oZD4wPJkqOPQbuLPSCF0Q.jpeg)

*Quelle: [Simon Wardley — On playing chess (Wardley Maps Publication)](https://medium.com/wardleymaps/on-playing-chess-2634b825dbac)*

**Analyse**: Diese Karte verdeutlicht die Umkehrung der Schwerkraft in der Softwareentwicklung: Durch die Verlagerung von Berechnung und Runtime in den Bereich der **Commodity/Utility** (über **Serverless** und verwaltete Plattformen) verschwindet die Infrastruktur für Entwickler vollständig. Die historisch durch **Yak Shaving** (Serverkonfiguration, OS-Patches, Kapazitätsplanung) verschwendete Zeit weicht der direkten Geschäftlogik.
**Strategische Bewegung**: Mit dem Aufkommen von **Developer Agents** beginnt auch die Codeproduktion selbst, in den Bereich der industriellen Commodity abzurutschen. Der Mehrwert des Ingenieurs liegt nicht mehr im Schreiben von Codezeilen, sondern verschiebt sich an die Spitze der Wertschöpfungskette: **Orchestrierung von Agenten-Workflows, kontextuelle Sicherheit und globale Resilienz des IT-Systems**.

---
---
## 🚀 Pilotprojekte – Start innerhalb von 3 Monaten

### Projekt 1: Pilot Agent Developer (Gesteuert)
- **Ziel**: Validierung der Nutzung einer agentischen IDE (z. B. **Cursor/Continue**) in einem Legacy-Repository mit **Air Governance** zur Kostenüberwachung.
- **Teamumfang**: 1 Team mit 10 Personen.
- **Dauer & Meilensteine**: M1 (Installation/Richtlinien), M2 (Einfache Wartungsaufgaben), M3 (Produktivitätsmessung).
- **Erfolgsmetriken**: Reduzierung der Debug-Zeit um 20 %, Einhaltung des Token-Budgets.
- **Risiken**: **Skill Decay**, unkontrollierte Kostenabweichung durch Token-Nutzung.

### Projekt 2: Pilot GraphRAG für Compliance
- **Ziel**: Automatisierte Extraktion von **UBO (Ultimate Beneficial Owner)** aus KYC-Dokumenten über **Amazon Neptune**.
- **Teamumfang**: Data Engineer, Data Scientist, Compliance-Experte.
- **Dauer & Meilensteine**: 3 Monate (Ontologie-Design, Neptune-Integration, Compliance-Tests).
- **Erfolgsmetriken**: Genauigkeit > 95 % im Vergleich zur manuellen Analyse.
- **Risiken**: Qualität der Quelldaten, **DSGVO-Konformität**.

### Projekt 3: Pilot AI Gateway
- **Ziel**: Zentralisierung aller LLM-Aufrufe über ein Gateway zur Kosten- und Inhaltsüberwachung.
- **Teamumfang**: Architekt, Ops.
- **Dauer & Meilensteine**: M1 (Lösungsauswahl), M2 (Bereitstellung), M3 (Anwendungsintegration).
- **Erfolgsmetriken**: 100 %ige Sichtbarkeit aller Anfragen, kontrollierte Kosten pro Token.
- **Risiken**: Zusätzliche Latenz, Abhängigkeit vom Gateway-Anbieter.

## 🏢 Echte Projekte im großen Maßstab

1. **MUFG Bank (Rationalisierung)**:
   - **Projekt**: Ontology-grounded AI zur Standardisierung globaler operativer Workflows (Amazon Neptune/Bedrock).
   - **Ergebnis**: 90%ige Reduzierung der Dokumentationszeit für Prozesse (11 Tage → 1 Tag). [Referenz: AWS Database Blog](https://aws.amazon.com/blogs/database/how-mufg-bank-aims-to-cut-flowchart-work-by-up-to-90-with-ontology-grounded-ai-on-amazon-neptune-and-amazon-bedrock/)

2. **Netflix (Skalierbare Architektur)**:
   - **Projekt**: Stratum Resource Tuner (Automatisiertes Right-Sizing).
   - **Ergebnis**: Automatisierte Optimierung von Container-Ressourcen mit drastischer Senkung der Laufzeitkosten. [Referenz: Netflix Tech Blog](https://netflixtechblog.medium.com/netflix-stratum-media-processing-automated-container-right-sizing-ddf9aa68a801)

3. **Capital One (Daten & Agentic AI)**:
   - **Projekt**: Einsatz von Agentensystemen für präzises Code-Reasoning.
   - **Ergebnis**: Industrialisierung der Sicherheit im Software-Lebenszyklus durch Tools wie FinRT. [Referenz: Capital One Tech](https://medium.com/capital-one-tech/advancing-safe-agentic-ai-asks-symposium-highlights-bbba40b19784)

4. **Dynata (Augmentierter Entwickler)**:
   - **Projekt**: AI-DLC-Methodik in Kombination mit Kiro IDE.
   - **Ergebnis**: Auslieferung komplexer Features in 1 Sprint statt 4 durch enge Verzahnung von Dokumentation (Jira/Confluence) und Code. [Referenz: AWS Architecture Blog](https://aws.amazon.com/blogs/architecture/how-dynata-scaled-ai-across-the-development-lifecycle-with-ai-dlc-and-kiro-ide/)

---
**💬 Diskussionsfrage:** Sind wir bereit zu akzeptieren, dass unser Mehrwert von morgen nicht mehr in der Codezeile liegt, sondern in der Fähigkeit, die Agenten zu orchestrieren, die ihn schreiben und validieren?
