# 🚀 Industrialisierung von Agentic AI und Rationalisierung der Banken-IT

Diese Woche bestätigt die Technologiebeobachtung einen entscheidenden Wandel: Wir gehen von der experimentellen "Chat"-Phase zur ingenieurmäßigen "Agenten"-Entwicklung über. Für eine große Bankengruppe bedeutet dies, dass unsere Priorität nicht mehr nur darin besteht, Code oder Inhalte zu generieren, sondern die Ausführung abzusichern, den Token-Verbrauch zu kontrollieren (FinOps IA) und diese Agenten in eine robuste Datenarchitektur zu integrieren. Hier sind die wichtigsten Erkenntnisse zur Ausrichtung unserer Strategie.

## 1. 🔄 Rationalisierung & Vereinfachung der IT

Die Lehre von Netflix und Cloudflare ist klar: Technische Schulden sind keine Option mehr. Der Artikel *[The Orchestrator's Tax](https://martinfowler.com/articles/orchestrator-tax.html)* von Martin Fowler erinnert uns daran, dass der Wert in der Delegation an Sub-Agenten liegt, um das Kontextfenster zu schützen. Gleichzeitig zeigt Netflix mit seinen [Speicheroptimierungen (100 TB eingespart)](https://blog.cloudflare.com/cache-transcoding/), dass algorithmische Effizienz und der Wechsel zu Rust sofort wirksame FinOps-Hebel sind.

- **Herausforderung für uns**: Wir sollten nicht versuchen, alles mit monolithischen LLMs zu lösen. Wenden wir das Paracelsus-Prinzip an ("Die Dosis macht das Gift"): Jede Aufgabe sollte die sparsamste und deterministischste Komponente nutzen (siehe *[Sensible Default](https://martinfowler.com/bliki/SensibleDefault.html)*).

## 2. 🏗️ Skalierbare Architektur & Software-Engineering

Die Integration von KI in den Software-Lebenszyklus (SDLC) verändert unsere Methoden. Die "AI Gateway"-Architektur wird zum Dreh- und Angelpunkt unserer Governance. Sie ermöglicht die Zentralisierung von Schutzmechanismen (Guardrails), der Agentenidentität und der semantischen Nachverfolgbarkeit, wie in diesem Artikel über [Evolutionary Architecture](https://www.infoq.com/articles/evolutionary-architecture-pattern/) detailliert beschrieben.

## 3. 🧠 Daten & Agentic AI

Der Übergang zu Multi-Agenten-Systemen (A2A) erfordert die Beherrschung von "LLM-as-a-Judge". Netflix zeigt mit seinem Lebenszyklus für [KI-Bewerter](https://netflixtechblog.medium.com/the-lifecycle-of-llm-as-a-judge-building-aligning-and-monitoring-at-scale-c95bd8283508) den Weg auf: Keine KI in der Produktion ohne menschliche Validierung (HITL), die in einem kontinuierlichen Monitoring-Pipeline verankert ist.

## 4. 💻 Entwickler-Agent & Augmentierter Entwickler

Tools für augmentiertes Software-Engineering werden zum Standard. Das [GitHub Copilot SDK für Java](https://github.blog/engineering/using-the-github-copilot-sdk-for-java/) und die Nutzung von MCP-Servern ([Model Context Protocol](https://refactoring.fm/p/how-to-design-a-good-mcp-server)) ermöglichen es, unsere internen Fähigkeiten Agenten auf sichere und standardisierte Weise zugänglich zu machen.

## 5. 🏦 KI & Bankgeschäfte

In einem regulierten Umfeld erfordert die Automatisierung kritischer Geschäftsprozesse (KYC, Identifizierung der wirtschaftlich Berechtigten, Kreditanalyse) eine strenge Governance. Die Verwendung von Wissensgraphen zur Erkennung von UBOs und die Einrichtung strenger Bewertungspipelines sind Voraussetzungen für jede Produktionsfreigabe.

## 📊 Die Technische Infografik der Woche

![Analyse der Modellvalidität durch deterministische Tests auf Google Cloud Platform](https://cdn-images-1.medium.com/max/1024/1*IdnKHO6yHV-y0VRXNn88YQ.png)
*(Quelle: [Google Cloud Community & Architecture](https://medium.com/google-cloud/a-new-model-is-not-an-upgrade-until-your-evals-say-so-3bdd72d1d97e?source=rss----e52cf94d98af---4))*

**Analyse:** Diese Tabelle zeigt, warum im Bankenumfeld der blinde Glaube an ein neues Modell gefährlich ist. Vor dem strukturellen "Fix" (Überprüfung der Pydantic-Schemata) scheiterten die Modelle zu 100 % an komplexen Aufgaben.
**Lehre:** Für unsere KI-Projekte auf GCP/Vertex AI kommt der Erfolg nicht von der Modellgröße, sondern von der **Strenge des Bewertungsrahmens**. Beobachtbarkeit darf sich nicht auf Netzwerk-Monitoring beschränken, sondern muss semantische Tests umfassen. Wenn das Ausgabeschema nicht garantiert ist, ist das System nicht produktionsreif.

## 🗺️ Die Strategische Karte (Wardley Map) der Woche

![Wardley Map - Visualisierung der Wertschöpfungskette und der Evolution der Komponenten](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgdDK7_kvC0fkbYJNouIDIUHo0yfvBugq5bKMmUxavEs3YKYzMNHZok1ibhTtU4jGlaRGeElExA0dVfmajAKTQHNdZJFaQbzx3RgYnMX3z2I0q9KX5ITL5ViB6f6LoXYv2aCslodOxxKJXmZdq0EeL6TBFMWUO-frYqS-M3UDfMe5JgLiodljA1Rg/w400-h145/map04.png)
*(Quelle: [Simon Wardley - Gardeviance](https://blog.gardeviance.org/2024/02/a-good-enough-map.html))*

**Strategische Analyse:** Diese Karte veranschaulicht die notwendige Evolution der Komponenten.
- **Bewegung:** KI-Reasoning-Fähigkeiten wandern schnell von der „Genesis“ (eigene Entwicklung) in den Bereich „Produkt“ (verwaltete AWS/GCP-APIs).
- **Chance:** Durch die Automatisierung der Inferenz über Gateways wird diese Schicht kommodifiziert, sodass wir uns auf den „Nutzerwert“ (oben in der Kette) konzentrieren können. Die organisatorische Trägheit liegt im Festhalten an monolithischen Systemen, während sich der Wert zu agileren autonomen Agenten verlagert.

## 🏢 Skalierte Echtprojekte

- **Netflix:** Implementierung eines vollständigen Lebenszyklus für „LLM-as-a-Judge“-Bewerter mit Alignment und großflächigem Monitoring – Demonstration der Bedeutung von **HITL** in der Produktion.
- **Cloudflare:** Massive Speicheroptimierung (100 TB eingespart) durch Umstieg auf Rust und algorithmische Effizienz – Veranschaulichung der direkten **FinOps**-Vorteile durch technische Rationalisierung.

## 🚀 Pilotprojekte – Start innerhalb von 3 Monaten

### Projekt 1: „GenAI-first“-Observabilität
- **Ziel:** Bereitstellung eines Tools zur Token- und Kostenverfolgung (z. B. IBM Instana oder OpenTelemetry-Wrapper) für eine bestehende LLM-Anwendung.
- **Teamumfang:** FinOps-Team + DevOps-Team + 1 Pilot-Anwendungsteam.
- **Dauer & Meilensteine:** M1 (Instrumentierung) / M2 (Kosten-Benchmarking) / M3 (Optimierung).
- **Erfolgsmetriken:** 100 % Transparenz über Token-Verbrauch und Identifikation von 20 % potenziellen Einsparungen.
- **Risiken:** Change-Resistenz der Teams, Integrationskomplexität mit bestehenden Tools.

### Projekt 2: Unternehmensweite AI-Gateway
- **Ziel:** Zentralisierung des LLM-Zugriffs über eine Plattform wie **GCP Vertex AI** mit integrierten Guardrails.
- **Teamumfang:** Enterprise Architecture + Sicherheit + KI-Projektteams.
- **Dauer & Meilensteine:** M1 (Audit der aktuellen Zugriffe) / M2 (Migration der Endpoints) / M3 (Finanz-Reporting).
- **Erfolgsmetriken:** 100 % der LLM-Aufrufe über die Gateway mit vollständiger Auditierbarkeit.
- **Risiken:** Zusätzliche Latenz, Abhängigkeit von einem einzigen Cloud-Anbieter.

### Projekt 3: Human-in-the-Loop für Code
- **Ziel:** Automatisierung der Code-Reviews durch KI-Agenten mit strenger menschlicher Validierung für kritische Branches.
- **Teamumfang:** Entwicklungsteams (3 Pilotteams) + CISO.
- **Dauer & Meilensteine:** M1 (Modellauswahl) / M2 (Regelkonfiguration) / M3 (Test mit 3 Teams).
- **Erfolgsmetriken:** 30 % Reduzierung der Code-Review-Zeit bei gleichbleibender Erkennungsrate von Schwachstellen.
- **Risiken:** Falsches Vertrauen in KI-Vorschläge, Umgehung des HITL-Prozesses.

### Projekt 4: Wissensgraph für KYC
- **Ziel:** Nutzung eines Wissensgraphen (**Amazon Neptune/Neo4j**) zur Erkennung von **UBOs** (Wirtschaftlich Berechtigte) in KYC-Dokumenten.
- **Teamumfang:** Compliance-Team + Data Engineers + LLM-Team.
- **Dauer & Meilensteine:** M1 (Ontologie-Modellierung) / M2 (LLM-Extraktion-PoC) / M3 (Compliance-Validierung).
- **Erfolgsmetriken:** 95 % Erkennungsrate der UBOs bei einer False-Positive-Rate unter 5 %.
- **Risiken:** Qualität der Quelldaten, regulatorische Komplexität der Validierung.

---
**💬 Diskussionsfrage:** Wenn Ihre KI-Agenten morgen autonom Kreditlinien genehmigen – welches wäre das *einzige* nicht verhandelbare Kriterium, das Sie in Ihrer Bewertungspipeline durchsetzen würden?
