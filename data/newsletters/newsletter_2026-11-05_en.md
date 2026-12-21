# 🚀 Tech Watch #124: The Era of Agentic Architecture and Augmented Engineering

This week’s tech watch confirms a major shift in our practices: we are moving from "chat-based" experimentation to **industrial agentic engineering**. The focus is no longer solely on code generation but on governance, unit cost (FinOps), and mastering dependency chains in complex systems.

## 1. 🔄 SI Rationalization & Simplification

The key lesson from Netflix and Cloudflare’s experience reports is clear: performance is a function of simplicity. Cloudflare saved 100 TB of RAM through algorithmic optimizations (consistent hashing in Rust), while Netflix is reassessing its Flink autoscaling systems to standardize on community open-source. For a major banking group, this underscores the importance of avoiding the proliferation of proprietary components ("build vs. adopt") and focusing on robust, standardized foundations.

- [Cloudflare Memory Optimization](https://blog.cloudflare.com/saving-100-tb-of-ram-with-math/)
- [Apache Flink Autoscaling at Netflix](https://netflixtechblog.com/a-tale-of-two-flink-autoscalers-e9f6a1b1492b)

## 2. 🏗️ Scalable Architecture & Software Engineering

The rise of **AI Gateways** and the **Model Context Protocol (MCP)** is a foundational topic for our architecture. These patterns decouple AI models from our applications, providing a single control point for auditing, compliance, and security. The shift to *stateless* architectures for MCP is a key opportunity for our serverless deployments (AWS Lambda, Bedrock), enabling horizontal scalability without complex session management.

- [AI Gateway and Evolutionary Architecture](https://www.infoq.com/articles/evolutionary-architecture-pattern/)
- [MCP and Stateless Architecture](https://aws.amazon.com/blogs/architecture/mcp-went-stateless-is-your-aws-mcp-server-deployment-well-architected/)

## 3. 🧠 Data & Agentic AI

Data remains the fuel, but its structure is now dictated by agent needs. Feedback on **GraphRAG** (combining graph databases like Amazon Neptune with LLMs) shows a drastic reduction (up to 90%) in business modeling efforts. By anchoring LLMs in rigorous ontologies, we eliminate hallucination risks and ensure the regulatory compliance required in KYC/AML processes.

- [MUFG Bank: 90% Gain in Modeling Efficiency](https://aws.amazon.com/blogs/database/how-mufg-bank-aims-to-cut-flowchart-work-by-up-to-90-with-ontology-grounded-ai-on-amazon-neptune-and-amazon-bedrock/)
- [Contextual Retrieval and GraphRAG](https://neo4j.com/blog/agentic-ai/contextual-retrieval/)

## 4. 💻 Developer Agent & Augmented Developer

We are entering the era of **augmented software engineering**. Agents are no longer just input assistants but orchestrators (e.g., Claude Code, Qodo).

- **The Productivity Paradox**: Tools like GitHub Copilot (via its Java SDK) or Cursor are transforming the nature of work. The bottleneck has shifted from coding to code review.
- **Governance and Security**: Automation of reviews and tests by agents (e.g., Google Mantis) is now imperative. However, we must remain vigilant against *Skill Decay* (erosion of technical skills): humans must remain the "pilots" validating architectural structure.
- **Infrastructure**: GitHub and Anthropic are redefining version control to support agents that "code continuously" without locking repositories.

- [GitHub Copilot SDK for Java](https://github.blog/engineering/using-the-github-copilot-sdk-for-java/)
- [Developer Agent Governance with JetBrains](https://blog.jetbrains.com/ai/2026/11/livestream-scaling-agentic-development-with-air-governance/)

## 5. 🏦 AI & Banking Business Lines

In a heavily regulated sector like banking, the adoption of agentic AI raises specific compliance and governance challenges. The example of MUFG Bank demonstrates how grounding LLMs in rigorous ontologies ensures the regulatory compliance required in KYC/AML processes, while drastically reducing business modeling efforts. For a major banking group, this underscores the importance of avoiding the proliferation of proprietary components and focusing on robust, standardized foundations.

## 📊 Technical Infographic of the Week

![Analysis of AI Model Validation via Deterministic Testing (Google Cloud/Vertex AI)](https://cdn-images-1.medium.com/max/1024/1*L-sfIHDoKW1COd8Dyq7Pkg.png)

*Source: [Google Cloud Community - A New Model Is Not an Upgrade Until Your Evals Say So](https://medium.com/google-cloud/a-new-model-is-not-an-upgrade-until-your-evals-say-so-3bdd72d1d97e)*

**Analysis**: This diagram highlights the critical importance of deterministic testing (based on Pydantic schemas and compliance checks) when integrating new LLMs. Before schema correction, business expectation alignment was poor. Afterward, performance surged.
**Operational Takeaway**: Never deploy an agent in production without a suite of structural tests (canaries, schema validation). In banking, an agent hallucinating a transaction file format is a critical risk.

## 🗺️ Wardley Map of the Week

![Wardley Map - The Evolution of Application Stacks & Serverless](https://cdn-images-1.medium.com/max/1024/1*-oZD4wPJkqOPQbuLPSCF0Q.jpeg)

*Source: [Simon Wardley — On playing chess (Wardley Maps Publication)](https://medium.com/wardleymaps/on-playing-chess-2634b825dbac)*

**Analysis**: This map reveals the inversion of software engineering gravity: by pushing computation and runtime execution toward public utility (*Commodity/Utility* via Serverless and managed platforms), infrastructure becomes entirely transparent to developers. The time historically wasted on *Yak Shaving* (server configuration, OS patching, capacity planning) disappears in favor of direct business logic.
**Strategic Shift**: With the emergence of developer agents, code production itself begins shifting toward industrial commodity. The engineer’s value no longer lies in writing lines of code but moves up the value chain: orchestrating agent workflows, contextual security, and overall SI resilience.

## 🚀 Pilot Projects to Launch Within 3 Months

### Project 1: Governed Developer Agent Pilot
- **Objective**: Validate the use of an agentic IDE (e.g., Cursor/Continue) on a Legacy repository with Air Governance to monitor costs.
- **Team Scope**: 1 team of 10 people.
- **Timeline & Milestones**: M1 (Installation/Policy), M2 (Simple maintenance tasks), M3 (Productivity measurement).
- **Success Criteria**: 20% reduction in debugging time, adherence to token budget.
- **Risks**: Skill decay, unmanaged token cost drift.

### Project 2: GraphRAG for Compliance Pilot
- **Objective**: Automate UBO (Ultimate Beneficial Owner) extraction from KYC documents via Amazon Neptune.
- **Team Scope**: Data Engineer, Data Scientist, Compliance Expert.
- **Timeline & Milestones**: 3 months (ontology design, Neptune integration, compliance testing).
- **Success Criteria**: >95% accuracy compared to manual analysis.
- **Risks**: Source data quality, GDPR regulatory compliance.

### Project 3: AI Gateway Pilot
- **Objective**: Centralize all LLM calls via a Gateway to monitor costs and content.
- **Team Scope**: Architect, Ops.
- **Timeline & Milestones**: M1 (Solution selection), M2 (Deployment), M3 (Application integration).
- **Success Criteria**: 100% request visibility, controlled cost/token.
- **Risks**: Added latency, gateway vendor dependency.

## 🏢 Real-World Large-Scale Projects

1. **MUFG Bank (Rationalization)**:
   - **Project**: Ontology-grounded AI for global operational flow standardization (Amazon Neptune/Bedrock).
   - **Outcome**: 90% reduction in procedure documentation time (11 days → 1 day). [Reference: AWS Database Blog](https://aws.amazon.com/blogs/database/how-mufg-bank-aims-to-cut-flowchart-work-by-up-to-90-with-ontology-grounded-ai-on-amazon-neptune-and-amazon-bedrock/)

2. **Netflix (Scalable Architecture)**:
   - **Project**: Stratum Resource Tuner (Automated Right-Sizing).
   - **Outcome**: Automated container resource optimization, drastically cutting runtime costs. [Reference: Netflix Tech Blog](https://netflixtechblog.medium.com/netflix-stratum-media-processing-automated-container-right-sizing-ddf9aa68a801)

3. **Capital One (Data & Agentic AI)**:
   - **Project**: Deployment of agent systems for faithful code reasoning.
   - **Outcome**: Industrialized security in the software lifecycle via tools like FinRT. [Reference: Capital One Tech](https://medium.com/capital-one-tech/advancing-safe-agentic-ai-asks-symposium-highlights-bbba40b19784)

4. **Dynata (Augmented Developer)**:
   - **Project**: AI-DLC methodology coupled with Kiro IDE.
   - **Outcome**: Delivery of complex features in 1 sprint instead of 4, through tight integration between documentation (Jira/Confluence) and code. [Reference: AWS Architecture Blog](https://aws.amazon.com/blogs/architecture/how-dynata-scaled-ai-across-the-development-lifecycle-with-ai-dlc-and-kiro-ide/)

---

**💬 Discussion-Starter Question:** Are we ready to accept that our value-add tomorrow may no longer lie in writing the code, but in orchestrating the agents that write and validate it?
