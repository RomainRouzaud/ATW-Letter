# 🚀 Industrializing Agentic AI and Streamlining the Banking IT System

This week, our technology watch confirms a major shift: we are moving from "chat" experimentation to "agentic" engineering. For a large banking group, this means our priority is no longer just generating code or content, but securing execution, controlling token consumption (AI FinOps), and integrating these agents into a robust data architecture. Here’s the essential takeaway to guide our strategy.

## 1. 🔄 Rationalization & Simplification of the IT System

The lesson from Netflix and Cloudflare is clear: technical debt is no longer an option. Martin Fowler’s article *[The Orchestrator's Tax](https://martinfowler.com/articles/orchestrator-tax.html)* reminds us that value lies in delegating to sub-agents to protect the context window. Meanwhile, Netflix demonstrates through its [memory optimizations (100 TB saved)](https://blog.cloudflare.com/cache-transcoding/) that algorithmic efficiency and the shift to Rust are immediate FinOps levers.

- **Our Stakes**: We should not try to do everything with monolithic LLMs. Apply Paracelsus’ principle ("the dose makes the poison"): each task must use the most frugal and deterministic component possible (see *[Sensible Default](https://martinfowler.com/bliki/SensibleDefault.html)*).

## 2. 🏗️ Scalable Architecture & Software Engineering

The integration of AI into the Software Development Lifecycle (SDLC) is transforming our methods. The "AI Gateway" architecture is becoming the cornerstone of our governance. It centralizes guardrails, agent identity, and semantic auditability, as detailed in this article on [Evolutionary Architecture](https://www.infoq.com/articles/evolutionary-architecture-pattern/).

## 3. 🧠 Data & Agentic AI

The shift to multi-agent systems (A2A) requires mastery of "LLM-as-a-Judge." Netflix, with its lifecycle for [AI evaluators](https://netflixtechblog.medium.com/the-lifecycle-of-llm-as-a-judge-building-aligning-and-monitoring-at-scale-c95bd8283508), sets the standard: never deploy AI in production without human validation (HITL) anchored in a continuous monitoring pipeline.

## 4. 💻 Developer Agent & Augmented Developer

Augmented software engineering tools are becoming standards. The [GitHub Copilot SDK for Java](https://github.blog/engineering/using-the-github-copilot-sdk-for-java/) and the use of MCP servers ([Model Context Protocol](https://refactoring.fm/p/how-to-design-a-good-mcp-server)) enable secure and standardized exposure of our internal capabilities to agents.

## 5. 🏦 AI & Banking Business Lines

In a regulated context, automating critical business processes (KYC, UBO detection, credit analysis) demands strict governance. Knowledge graphs for UBO detection and rigorous evaluation pipelines are prerequisites before any production deployment.

## 📊 This Week’s Technical Infographic

![Analysis of model validity through deterministic tests on Google Cloud Platform](https://cdn-images-1.medium.com/max/1024/1*IdnKHO6yHV-y0VRXNn88YQ.png)
*(Source: [Google Cloud Community & Architecture](https://medium.com/google-cloud/a-new-model-is-not-an-upgrade-until-your-evals-say-so-3bdd72d1d97e?source=rss----e52cf94d98af---4))*

**Analysis:** This chart demonstrates why, in a banking environment, blind faith in a new model is dangerous. Before the structural "fix" (Pydantic schema validation), models failed 100% of complex tasks.
**Lesson:** For our AI projects on GCP/Vertex AI, success does not come from model size, but from the **rigor of the evaluation framework**. Observability must extend beyond network monitoring to include semantic testing. If the output schema is not guaranteed, the system is not production-ready.

## 🗺️ The Strategic Wardley Map of the Week

![Wardley Map - Visualization of the value chain and component evolution](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgdDK7_kvC0fkbYJNouIDIUHo0yfvBugq5bKMmUxavEs3YKYzMNHZok1ibhTtU4jGlaRGeElExA0dVfmajAKTQHNdZJFaQbzx3RgYnMX3z2I0q9KX5ITL5ViB6f6LoXYv2aCslodOxxKJXmZdq0EeL6TBFMWUO-frYqS-M3UDfMe5JgLiodljA1Rg/w400-h145/map04.png)
*(Source: [Simon Wardley - Gardeviance](https://blog.gardeviance.org/2024/02/a-good-enough-map.html))*

**Strategic Analysis:** This map illustrates the necessary evolution of components.
- **Movement:** AI reasoning capabilities are rapidly shifting from "Genesis" (proprietary) to "Product" (managed AWS/GCP APIs).
- **Opportunity:** By automating inference via gateways, we commoditize this layer to focus on "User Value" (top of the chain). Organizational inertia lies in maintaining monolithic systems while value shifts toward more agile autonomous agents.

## 🏢 Real-World Projects Scaled Successfully

- **Netflix:** Implemented a full lifecycle for "LLM-as-a-Judge" evaluators with alignment and large-scale monitoring, demonstrating the importance of HITL in production.
- **Cloudflare:** Achieved massive memory optimization (100 TB saved) by switching to Rust and improving algorithmic efficiency, showcasing immediate FinOps gains from technical rationalization.

## 🚀 Pilot Projects to Launch Within 3 Months

### Project 1: GenAI-First Observability
- **Objective:** Deploy a token and cost tracking tool (e.g., IBM Instana or OpenTelemetry wrapper) on an existing LLM application.
- **Team Scope:** FinOps Team + DevOps Team + 1 pilot application team.
- **Timeline & Milestones:** M1 (Instrumentation) / M2 (Cost Benchmarking) / M3 (Optimization).
- **Success Criteria:** 100% visibility into token consumption and identification of 20% potential savings.
- **Risks:** Change resistance from teams, integration complexity with existing tools.

### Project 2: Enterprise AI Gateway
- **Objective:** Centralize LLM access via a platform like GCP Vertex AI with integrated Guardrails.
- **Team Scope:** Enterprise Architecture + Security + AI Project Teams.
- **Timeline & Milestones:** M1 (Audit of current access points) / M2 (Endpoint migration) / M3 (Financial reporting).
- **Success Criteria:** 100% of LLM calls routed through the gateway with full auditability.
- **Risks:** Added latency, dependency on a single cloud provider.

### Project 3: Human-in-the-Loop for Code Review
- **Objective:** Automate code review via AI agents, with strict human validation workflows for critical branches.
- **Team Scope:** Development Teams (3 pilot teams) + CISO.
- **Timeline & Milestones:** M1 (Model selection) / M2 (Rule configuration) / M3 (Testing on 3 teams).
- **Success Criteria:** 30% reduction in code review time while maintaining equivalent vulnerability detection rates.
- **Risks:** Over-reliance on AI suggestions, bypassing HITL processes.

### Project 4: Knowledge Graph for KYC
- **Objective:** Use a knowledge graph (Amazon Neptune/Neo4j) to detect UBOs (Ultimate Beneficial Owners) in KYC documents.
- **Team Scope:** Compliance Team + Data Engineers + LLM Team.
- **Timeline & Milestones:** M1 (Ontology modeling) / M2 (LLM extraction POC) / M3 (Compliance validation).
- **Success Criteria:** 95% UBO detection with a false positive rate below 5%.
- **Risks:** Source data quality, regulatory complexity of validation.

---

**💬 Discussion-Starter Question:** If your AI agents become autonomous tomorrow to approve a credit line, what is the *one* non-negotiable criterion you would enforce in your evaluation pipeline?
