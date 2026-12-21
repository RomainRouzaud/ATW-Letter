# 🚀 Vigilância Tecnológica #124: A era da Arquitetura de Agentes e da Engenharia Aumentada

Esta semana, a vigilância tecnológica confirma uma virada significativa em nossas práticas: passamos da experimentação *"chat-based"* para uma **engenharia de agentes industrial**. O foco não está mais apenas na geração de código, mas na governança, no custo unitário (*FinOps*) e no controle das cadeias de dependências em sistemas complexos.

## 1. 🔄 Racionalização & Simplificação do SI

A principal lição dos *feedback* de experiência da Netflix e Cloudflare é clara: o desempenho é uma função da simplicidade. A Cloudflare economizou 100 TB de RAM por meio de otimizações algorítmicas (*consistent hashing* em Rust), enquanto a Netflix reavalia seus sistemas de *autoscaling* Flink para padronizar no *open-source* comunitário. Para um grande grupo bancário, isso reforça a importância de evitar a proliferação de componentes proprietários (*"build vs adopt"*) e concentrar-se em fundações robustas e padronizadas.

- [Otimização de memória na Cloudflare](https://blog.cloudflare.com/saving-100-tb-of-ram-with-math/)
- [Autoscaling do Apache Flink na Netflix](https://netflixtechblog.com/a-tale-of-two-flink-autoscalers-e9f6a1b1492b)

## 2. 🏗️ Arquitetura Evolutiva & Engenharia de Software

O surgimento dos **AI Gateways** e do **Model Context Protocol (MCP)** é o tema central para nossa arquitetura. Esses *patterns* permitem desacoplar os modelos de IA de nossas aplicações, oferecendo um ponto único de controle para auditoria, conformidade e segurança. A transição para arquiteturas *stateless* no protocolo MCP é uma oportunidade-chave para nossas implantações *serverless* (AWS Lambda, Bedrock), possibilitando escalabilidade horizontal sem gerenciamento de sessões complexas.

- [AI Gateway e Arquitetura Evolutiva](https://www.infoq.com/articles/evolutionary-architecture-pattern/)
- [MCP e Arquitetura Stateless](https://aws.amazon.com/blogs/architecture/mcp-went-stateless-is-your-aws-mcp-server-deployment-well-architected/)

## 3. 🧠 Dados & IA de Agentes

Os dados continuam sendo o combustível, mas sua estrutura agora é ditada pelas necessidades dos agentes. Os *feedback* sobre o **GraphRAG** (integração de bancos de dados orientados a grafos, como Amazon Neptune, com LLM) mostram uma redução drástica (até 90%) nos esforços de modelagem de negócios. Ao ancorar os LLM em ontologias rigorosas, eliminamos o risco de *hallucination* e garantimos a conformidade regulatória necessária em nossos processos *KYC/AML*.

- [MUFG Bank: 90% de ganho na modelagem](https://aws.amazon.com/blogs/database/how-mufg-bank-aims-to-cut-flowchart-work-by-up-to-90-with-ontology-grounded-ai-on-amazon-neptune-and-amazon-bedrock/)
- [Recuperação contextual e GraphRAG](https://neo4j.com/blog/agentic-ai/contextual-retrieval/)

## 4. 💻 Agente Desenvolvedor & Desenvolvedor Aumentado

Estamos entrando na era da **engenharia de software aumentada**. Os agentes não são mais apenas assistentes de entrada, mas orquestradores (ex: Claude Code, Qodo).

- **O paradoxo da produtividade**: Ferramentas como GitHub Copilot (via seu SDK para Java) ou Cursor transformam a natureza do trabalho. O gargalo deixou de ser a codificação para ser a revisão de código.
- **Governança e Segurança**: A automação de revisões e testes por agentes (ex: Google Mantis) agora é imperativa. No entanto, devemos permanecer vigilantes em relação ao *Skill Decay* (erosão de habilidades técnicas): o ser humano deve permanecer o "piloto" que valida a estrutura arquitetural.
- **Infraestrutura**: GitHub e Anthropic redefinem o controle de versão para suportar agentes que "codificam continuamente" sem bloquear os repositórios.

- [GitHub Copilot SDK for Java](https://github.blog/engineering/using-the-github-copilot-sdk-for-java/)
- [Governança de agentes desenvolvedores com JetBrains](https://blog.jetbrains.com/ai/2026/11/livestream-scaling-agentic-development-with-air-governance/)

## 5. 🏦 IA & Negócios Bancários

Em um setor regulamentado como o bancário, a adoção de IA agentica levanta questões específicas de conformidade e governança. O exemplo do MUFG Bank ilustra como o ancoramento de LLM em ontologias rigorosas permite garantir a conformidade regulatória necessária nos processos KYC/AML, ao mesmo tempo que reduz drasticamente os esforços de modelagem de negócios. Para um grande grupo bancário, isso destaca a importância de evitar a proliferação de componentes proprietários e concentrar-se em fundações robustas e padronizadas.

## 📊 A Infografia Técnica da Semana

![Análise da validação de modelos de IA por testes determinísticos (Google Cloud/Vertex AI)](https://cdn-images-1.medium.com/max/1024/1*L-sfIHDoKW1COd8Dyq7Pkg.png)

*Fonte: [Google Cloud Community - A New Model Is Not an Upgrade Until Your Evals Say So](https://medium.com/google-cloud/a-new-model-is-not-an-upgrade-until-your-evals-say-so-3bdd72d1d97e)*

**Análise**: Este esquema ilustra a importância capital dos testes determinísticos (baseados em esquemas Pydantic e testes de conformidade) durante a integração de novos LLM. Antes da correção do esquema, a taxa de correspondência às expectativas de negócios era medíocre. Após, o desempenho disparou.
**Ensino operacional**: Nunca implantar um agente em produção sem uma bateria de testes estruturais (canaries, controle de esquema). Em um banco, um agente que alucina um formato de arquivo de transação é um risco crítico.

## 🗺️ O Mapa Estratégico (Wardley Map) da Semana

![Wardley Map - A Evolução da Stack Aplicativa & do Serverless](https://cdn-images-1.medium.com/max/1024/1*-oZD4wPJkqOPQbuLPSCF0Q.jpeg)

*Fonte: [Simon Wardley — On playing chess (Wardley Maps Publication)](https://medium.com/wardleymaps/on-playing-chess-2634b825dbac)*

**Análise**: Este mapa evidencia a inversão da gravidade da engenharia de software: ao empurrar o cálculo e o runtime de execução para a utilidade pública (*Commodity/Utility* via Serverless e plataformas gerenciadas), a infraestrutura desaparece completamente para os desenvolvedores. O tempo historicamente desperdiçado com *Yak Shaving* (configuração de servidores, patches de SO, planejamento de capacidade) some em favor da lógica de negócios direta.
**Movimento estratégico**: Com o surgimento dos agentes desenvolvedores, a própria produção de código inicia seu deslizamento para a commoditização industrial. O valor agregado do engenheiro não reside mais na digitação de linhas de código, mas sobe ao topo da cadeia de valor: a orquestração de fluxos de agentes, a segurança contextual e a resiliência global do SI.

## 🚀 Projetos Piloto para Iniciar em 3 Meses

### Projeto 1: Piloto de Agente Desenvolvedor (Governado)
- **Objetivo**: Validar o uso de uma IDE agentica (tipo Cursor/Continue) em um repositório Legacy com Air Governance para monitorar os custos.
- **Escopo da equipe**: 1 equipe de 10 pessoas.
- **Duração & Marcos**: M1 (Instalação/Política), M2 (Tarefas de manutenção simples), M3 (Medição de produtividade).
- **Critérios de sucesso**: Redução de 20% no tempo de debug, respeito ao orçamento de tokens.
- **Riscos**: Decaimento de habilidades (*skill decay*), deriva de custos de tokens não controlada.

### Projeto 2: Piloto de GraphRAG para Conformidade
- **Objetivo**: Automatizar a extração de UBO (*Beneficiário Efetivo*) a partir de documentos KYC via Amazon Neptune.
- **Escopo da equipe**: Engenheiro de Dados, Cientista de Dados, Especialista em Conformidade.
- **Duração & Marcos**: 3 meses (concepção de ontologia, integração com Neptune, testes de conformidade).
- **Critérios de sucesso**: Precisão > 95% em relação à análise manual.
- **Riscos**: Qualidade dos dados-fonte, conformidade regulatória com o RGPD.

### Projeto 3: Piloto de AI Gateway
- **Objetivo**: Centralizar todas as chamadas LLM via um Gateway para monitorar custos e conteúdo.
- **Escopo da equipe**: Arquiteto, Ops.
- **Duração & Marcos**: M1 (Escolha da solução), M2 (Implantação), M3 (Integração com aplicações).
- **Critérios de sucesso**: Visibilidade 100% das requisições, custo/token controlado.
- **Riscos**: Latência adicionada, dependência do fornecedor do gateway.

## 🏢 Projetos Reais em Escala

1. **MUFG Bank (Racionalização)**:
   - **Projeto**: IA baseada em ontologia para padronização de fluxos operacionais globais (Amazon Neptune/Bedrock).
   - **Resultado**: Redução de 90% no tempo de documentação de procedimentos (11 dias → 1 dia). [Referência: AWS Database Blog](https://aws.amazon.com/blogs/database/how-mufg-bank-aims-to-cut-flowchart-work-by-up-to-90-with-ontology-grounded-ai-on-amazon-neptune-and-amazon-bedrock/)

2. **Netflix (Arquitetura Escalável)**:
   - **Projeto**: Stratum Resource Tuner (Automated Right-Sizing).
   - **Resultado**: Otimização automatizada de recursos de contêineres, reduzindo drasticamente os custos de execução. [Referência: Netflix Tech Blog](https://netflixtechblog.medium.com/netflix-stratum-media-processing-automated-container-right-sizing-ddf9aa68a801)

3. **Capital One (Dados & IA Agente)**:
   - **Projeto**: Implantação de sistemas de agentes para raciocínio fiel sobre código.
   - **Resultado**: Industrialização da segurança no ciclo de vida do software por meio de ferramentas como FinRT. [Referência: Capital One Tech](https://medium.com/capital-one-tech/advancing-safe-agentic-ai-asks-symposium-highlights-bbba40b19784)

4. **Dynata (Desenvolvedor Aumentado)**:
   - **Projeto**: Metodologia AI-DLC acoplada ao Kiro IDE.
   - **Resultado**: Entrega de funcionalidades complexas em 1 sprint em vez de 4, por meio de integração estreita entre documentação (Jira/Confluence) e código. [Referência: AWS Architecture Blog](https://aws.amazon.com/blogs/architecture/how-dynata-scaled-ai-across-the-development-lifecycle-with-ai-dlc-and-kiro-ide/)

---
**💬 Pergunta para engajar a discussão:** Estamos prontos para aceitar que nosso valor agregado de amanhã não estará mais na linha de código, mas na capacidade de orquestrar os agentes que a escrevem e a validam?
