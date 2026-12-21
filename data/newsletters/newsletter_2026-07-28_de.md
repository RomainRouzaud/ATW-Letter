# 🚀 KI industrialisieren: Vom generierten Code zur kontrollierten Architektur

Diese Woche konvergieren die Erfahrungsberichte der großen Akteure der Ingenieurskunst zu einer klaren Erkenntnis: Der Engpass in der Entwicklung liegt nicht mehr in der Codegenerierung, sondern in dessen Integration, Überprüfung und architektonischer Kontrolle. Für Enterprise-Architekten in stark regulierten Branchen vollzieht sich der Übergang von isolierten Experimenten hin zu resilienten Orchestrierungsstrukturen und souveränen Inferenz-Infrastrukturen.

## 1. 🔄 Rationalisierung & Vereinfachung des IT-Systems

### 🛡️ [An Evolutionary Architecture Pattern for Managing AI’s Pace of Change](https://www.infoq.com/articles/evolutionary-architecture-pattern/) — *InfoQ*
- **Feststellung:** Traditionelle API-Gateways wurden für deterministische Dienste und strikte Schemata konzipiert. Der Aufstieg nicht-deterministischer KI-Agenten bricht dieses Modell auf.
- **Architektur-Takeaway:** Das Aufkommen von **AI Gateways** bietet eine semantische Nahtstelle ("architectural seam"), die unverzichtbar ist. Sie ermöglichen die Zentralisierung von Schutzmechanismen, dynamischem Modell-Routing, Agenten-Identität, Aktionsrichtlinien und semantischer Prüfung – ohne die Backend-Systeme zu modifizieren.
- **Schlüsselbegriffe:** `AI Gateway`, `Evolutionary Architecture`, `Governance`, `Semantic Audit`

## 2. 🏗️ Skalierbare Architektur & Software-Engineering

### 🦀 [What can we learn from Bun’s rapid Rust rewrite with AI?](https://blog.pragmaticengineer.com/the-pulse-what-can-we-learn-from-buns-rapid-rust-rewrite-with-ai/) — *The Pragmatic Engineer*
- **Feststellung:** Komplette Code-Umschreibungen waren historisch eine Falle. Dennoch hat Bun 500.000+ Zeilen von Zig nach Rust in Rekordzeit migriert – dank einer KI-gestützten Methodik.
- **Architektur-Takeaway:** KI verändert die wirtschaftliche Machbarkeit der Modernisierung kritischer Legacy-Codebasen (insbesondere für die Migration zu speichersicheren Sprachen wie Rust).
- **Schlüsselbegriffe:** `Legacy Modernization`, `Rust`, `Memory Safety`, `AI-Assisted Migration`

## 3. 🧠 Daten & Agentic AI

### 🤖 [The Orchestrator's Tax](https://martinfowler.com/articles/orchestrator-tax.html) — *Martin Fowler*
- **Feststellung:** Multi-Agenten-Systeme werden oft mit paralleler Ausführung begründet. Die eigentliche Orchestrierungs-Kostenfalle liegt jedoch im Management des Arbeitsgedächtnisses (Kontextfenster).
- **Architektur-Takeaway:** Sub-Agenten müssen als Schutzmechanismen entworfen werden, um den Kontext des Hauptmodells zu bewahren. Explizite Delegationsregeln sind entscheidend, um Denkfehler und übermäßigen Token-Verbrauch zu vermeiden.
- **Schlüsselbegriffe:** `Agentic AI`, `Context Window Management`, `Subagent Architecture`

### 🚀 [In-House LLM Serving at Netflix](https://netflixtechblog.com/in-house-llm-serving-at-netflix-a5a8e799ea2c) — *Netflix Tech Blog*
- **Feststellung:** Die Nutzung von LLMs über externe Hosting-APIs stößt bei industriellem Maßstab schnell an Grenzen – in Bezug auf Kosten, Latenz und Anpassung der Decoder.
- **Architektur-Takeaway:** Netflix teilt seine Erfahrungen mit On-Premise-Inferenz unter Verwendung von **NVIDIA Triton** und **vLLM**. Der Wechsel zu vLLM ermöglichte die Entkopplung der Modell-Artefakte von den Entwicklungen der Frontend-Server und erleichterte so den Einsatz spezialisierter Modelle (Ranking, RAG, Constrained Decoding).
- **Schlüsselbegriffe:** `Self-Hosted LLM`, `vLLM`, `Triton Inference Server`, `GPU Serving`

## 4. 💻 Entwickler-Agent & augmentierter Entwickler

### 🔍 [The Pulse: Concern about massive increase in code review load](https://blog.pragmaticengineer.com/the-pulse-new-trend-concern-about-massive-increase-in-code-review-load/) — *The Pragmatic Engineer*
- **Feststellung:** Mit der Explosion KI-generierter Pull Requests hat sich der Engpass in der Entwicklung zur Code-Review ("code review bottleneck") verlagert. Senior-Ingenieure sind durch das Code-Volumen überlastet.
- **Architektur-Takeaway:** Unternehmen wie Uber, Cloudflare oder AWS entwickeln eigene KI-basierte Review-Assistenten mit automatisierten "Risikoprofilen", um die menschliche Aufmerksamkeit auf geschäftskritische Bereiche zu lenken.
- **Schlüsselbegriffe:** `Code Review Bottleneck`, `AI Code Generation`, `Developer Governance`

## 5. 🏦 KI & Bankgeschäfte

### ⚡ [Building a serverless AI assistant at Pelago: concept to care in 2 weeks](https://aws.amazon.com/blogs/architecture/building-a-serverless-ai-assistant-at-pelago-concept-to-care-in-two-weeks/) — *AWS Architecture Blog*
- **Feststellung:** Wie lassen sich KI-Assistenten in einem regulierten Sektor (Gesundheitswesen / sensible Daten) integrieren, ohne Echtzeitfähigkeit oder Datensicherheit zu opfern?
- **Architektur-Takeaway:** Pelago implementierte ein asynchrones ereignisgesteuertes Muster (Amazon SNS, Bedrock, Lambda, DynamoDB) mit **obligatorischem Human-in-the-Loop**. Die asynchrone Vorabgenerierung ermöglicht sofortige Vorschläge für die Fachteams, ohne Risiko einer automatischen, unüberwachten KI-Ausgabe.
- **Schlüsselbegriffe:** `Serverless AI`, `Amazon Bedrock`, `Human-in-the-Loop`, `Data Privacy`

## 🚀 Pilotprojekte – Start innerhalb von 3 Monaten

### Projekt 1: Bereitstellung einer KI-Governance-Gateway
- **Ziel:** Routing, semantische Prüfung und Sicherheitsmechanismen aller KI-Agenten über ein zentrales Gateway zentralisieren – ohne Änderungen an bestehenden Backends.
- **Teamumfang:** 2 IT-Architekten, 1 Sicherheitsexperte, 1 Platform-Entwickler.
- **Dauer & Meilensteine:** 6 Wochen für den POC, 12 Wochen für die Produktivsetzung in 2 Pilot-Fachbereichen.
- **Erfolgsmetriken:** 100 % aller LLM-Aufrufe nachverfolgbar, 30 % Kostensenkung für Tokens durch intelligentes Routing, Antwortzeit < 200 ms.
- **Risiken:** Zusätzliche Latenz durch die Zwischenebene, Widerstand der Fachbereiche gegen geänderte Workflows.

### Projekt 2: Souveräne Inferenz-Infrastruktur mit vLLM
- **Ziel:** On-Premises-Inferenzkapazität für sensible Modelle bereitstellen, um Abhängigkeit von externen APIs zu verringern und Skalierungskosten zu kontrollieren.
- **Teamumfang:** 1 Infrastrukturarchitekt, 2 DevOps-Ingenieure, 1 Data Scientist.
- **Dauer & Meilensteine:** 4 Wochen für GPU-Installation, 8 Wochen für vLLM-Integration, 12 Wochen für das erste produktive Fachmodell.
- **Erfolgsmetriken:** Latenz < 500 ms für 95 % der Anfragen, 40 % geringere Kosten pro Inferenz im Vergleich zu externen APIs, garantierte Datensouveränität.
- **Risiken:** Operationelle Komplexität von GPUs, schnelle Obsoleszenz von Modellversionen.

### Projekt 3: KI-gestützter Code-Review-Assistent mit Risikoprofilen
- **Ziel:** Tool zur automatischen Analyse von KI-generierten Pull Requests (PRs) einsetzen, um manuelle Reviews auf hochriskante Bereiche zu priorisieren.
- **Teamumfang:** 1 Lead-Entwickler, 1 Softwarearchitekt, 1 Qualitätsverantwortlicher.
- **Dauer & Meilensteine:** 3 Wochen für CI/CD-Integration, 6 Wochen für Kalibrierung der Risikoprofile, 10 Wochen für Rollout in 3 Pilot-Teams.
- **Erfolgsmetriken:** 50 % Zeitersparnis bei Reviews von niedrigriskanten PRs, 90 % Erkennungsrate kritischer Sicherheitslücken vor dem Merge.
- **Risiken:** Falschmeldungen führen zu Misstrauen, kognitive Überlastung bei falscher Kalibrierung.

## 🏢 Skalierte Echtprojekte

- **Netflix:** Inhouse-LLM-Inferenz mit NVIDIA Triton und vLLM, um Modell-Artefakte von Server-Evolutionen zu entkoppeln.
- **Pelago:** Serverless-KI-Assistent im regulierten Gesundheitssektor mit obligatorischem Human-in-the-Loop und asynchronem ereignisgesteuertem Muster.
- **Bun:** Migration von 500.000+ Zeilen Zig nach Rust – KI-unterstützt in Rekordzeit.
- **Uber, Cloudflare, AWS:** Interne Code-Review-Assistenten mit automatisierten Risikoprofilen zur Bewältigung des massiv gestiegenen PR-Volumens.

---
**💬 Diskussionsfrage:** Was ist in Ihrer Organisation aktuell der eigentliche Flaschenhals: die KI-gestützte Codegenerierung oder deren Review und architektonische Integration?
