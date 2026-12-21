# 🚀 Gerir a explosão do código de IA, soberania dos LLM e resiliência operacional

Como arquitetos de um grande grupo bancário europeu, enfrentamos um duplo desafio esta semana. De um lado, a iminente entrada em vigor da regulamentação **DORA** nos impõe uma resiliência operacional e um controle absoluto dos nossos fluxos. Do outro, a onda da IA generativa abala nosso modelo de engenharia e governança. Esta semana, minha vigilância se concentra nas dinâmicas da IA em produção, na crise de crescimento que afeta nossos ciclos de entrega de código e nas novas abordagens de infraestrutura para garantir nossa soberania e resiliência.

## 1. 🔄 Racionalização & Simplificação do SI

Como instituição financeira, a robustez de nossas fundações permanece nossa prioridade inegociável.

*   **Observabilidade e topologias dinâmicas:** A Netflix detalha como mapeiam suas dependências de serviços em grande escala em tempo real, combinando fluxos **eBPF** e Kafka ([Building Service Topology at Scale](https://netflixtechblog.com/building-service-topology-at-scale-architecture-challenges-and-lessons-learned-f4b792f3f0d8?source=rss----2615bd06b42e---4)). Sua principal lição reside no gerenciamento de *backpressure* reativo (*reactive backpressure*) para evitar o colapso dos sistemas de observabilidade durante incidentes maiores.
*   **Privacidade por Design (Zero Trust):** A Cloudflare lança em *open-source* o `pvcli` ([We’re open-sourcing our privacy proxy CLI](https://blog.cloudflare.com/open-sourcing-our-privacy-proxy-cli/)), uma ferramenta que facilita a adoção do **Oblivious HTTP (OHTTP)**. Esse protocolo permite dissociar a identidade do usuário (IP) da requisição aplicativa por meio de um relé de confiança de terceiros. Uma tecnologia promissora para nossas arquiteturas de transações anonimizadas ou telemetria altamente confidencial.
*   **Resiliência Multi-Regiões:** A AWS propõe um guia rigoroso sobre alta disponibilidade *active-active* em nossos deployments de infraestrutura ([Building multi-Region resiliency for AWS CloudFormation custom resource deployment](https://aws.amazon.com/blogs/architecture/building-multi-Region-resiliency-for-AWS-CloudFormation-custom-resource-deployment/)). Usando *locks* distribuídos via DynamoDB Global Tables, eles garantem deployments de infraestrutura multi-região sem risco de execuções concorrentes destrutivas.

## 2. 🏗️ Arquitetura Evolutiva & Engenharia de Software

Diante da volatilidade dos modelos e APIs de IA, a InfoQ propõe um *pattern* de arquitetura evolutiva indispensável: o **AI Gateway** ([An Evolutionary Architecture Pattern for Managing AI’s Pace of Change](https://www.infoq.com/articles/evolutionary-architecture-pattern/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=Architecture)). Esse componente age como uma camada de abstração e desacoplamento. Ele centraliza os *guardrails* de segurança, o roteamento semântico, a auditabilidade das requisições e o gerenciamento de identidade dos agentes sem impactar os aplicativos de negócios.

## 3. 🧠 Data & Agentic AI

A era dos POCs (Proof of Concepts) com APIs de terceiros já passou. Para um grande grupo financeiro, os desafios de soberania de dados, conformidade regulatória e controle de custos exigem uma transição para arquiteturas dominadas de ponta a ponta.

*   **Hospedagem soberana em escala:** A lição aprendida pela Netflix sobre a hospedagem interna de seus LLMs ([In-House LLM Serving at Netflix](https://netflixtechblog.com/in-house-llm-serving-at-netflix-a5a8e799ea2c?source=rss----2615bd06b42e---4)) é uma mina de ouro. Ao se basear na arquitetura vLLM e Triton Inference Server, eles demonstram que é possível desvincular finamente os artefatos dos modelos da infraestrutura de serviço. Para nossos bancos, é a prova de que hospedar nossos próprios modelos (abertos ou especializados) em nossas nuvens privadas ou ambientes híbridos não é apenas uma exigência de segurança, mas também uma opção tecnicamente e economicamente viável.
*   **A "taxa de orquestração" e o "Human-in-the-Loop":** Ao projetar sistemas de agentes complexos, Martin Fowler introduz um conceito-chave: "The Orchestrator's Tax" ([The Orchestrator's Tax](https://martinfowler.com/articles/orchestrator-tax.html)). O uso de subagentes não serve apenas para parallelizar tarefas, mas, acima de tudo, para proteger a janela de contexto (*context window*) do orquestrador principal. Uma delegação inadequada sobrecarrega o modelo central, degrada a relevância e dispara os custos de transação (tokens). Para integrar esses agentes em nossos processos regulamentados, a arquitetura orientada a eventos e serverless proposta pela AWS ([Building a serverless AI assistant at Pelago](https://aws.amazon.com/blogs/architecture/building-a-serverless-ai-assistant-at-pelago-concept-to-care-in-two-weeks/)) mostra como incorporar um controle humano obrigatório (*Human-in-the-Loop*) de forma assíncrona, garantindo conformidade sem bloquear a experiência do usuário.

## 4. 💻 Agente Desenvolvedor & Desenvolvedor Aumentado

Se a IA generativa promete multiplicar a produtividade dos nossos desenvolvedores, ela deslocou os gargalos de forma crítica dentro do nosso ciclo de vida de desenvolvimento de software (*SDLC*).

```
[Antes da IA]  Desenvolvimento (Lento) ──> Revisão de Código (Rápida) ──> Implantação
[Com IA]      Desenvolvimento (Ultra-Rápido) ──> REVISÃO DE CÓDIGO (GARGALO) ──> Implantação
```

*   **O custo real do "Sim" mudou:** Como destaca muito bem a engenharia do GitHub ([The cost of saying yes has changed](https://github.blog/engineering/the-cost-of-saying-yes-has-changed/)), gerar a primeira versão de um código não tem mais custo. O verdadeiro custo agora reside na manutenção a longo prazo, conformidade, segurança e dívida técnica (*Total Cost of Ownership*). A governança do escopo do projeto deve evoluir: em vez de debater a viabilidade técnica, devemos arbitrar sobre a responsabilidade e a capacidade humana de manter esse código gerado.
*   **O gargalo das Pull Requests:** Gergely Orosz soa o alarme ([The Pulse: concern about massive increase in code review load](https://blog.pragmaticengineer.com/the-pulse-new-trend-concern-about-massive-increase-in-code-review-load/)): a adoção em massa de assistentes de código provoca uma explosão no volume de código a ser revisado. Desenvolvedores seniores passam os dias revisando PRs massivas, arriscando fadiga cognitiva e aprovações automáticas (*rubber-stamping*). Empresas como Uber e Cloudflare estão implantando ativamente ferramentas de IA para pré-analisar os riscos das PRs. No entanto, cuidado com o efeito colateral de ferramentas de IA mal projetadas. O GitHub compartilha seus aprendizados sobre a melhoria de seu próprio agente de revisão de código ([Better tools made Copilot code review worse](https://github.blog/ai-and-ml/github-copilot/better-tools-made-copilot-code-review-worse-heres-how-we-actually-improved-it/)). Ao fornecer contexto excessivo ao agente (busca ampla em todo o repositório), a ferramenta se degradou, entrando em loops de análise infinitos (*browsing loops*). Foi ao refocar a IA no comportamento direcionado de um revisor humano (análise estrita do *diff*) que reduziram os custos em 20%, ao mesmo tempo em que melhoraram significativamente a relevância dos comentários.
*   **A modernização de arquiteturas *legacy*:** A IA não é apenas uma fábrica de novas funcionalidades, mas também uma alavanca de modernização. O estudo de caso sobre a reescrita do *runtime* Bun de Zig para Rust ([The Pulse: What can we learn from Bun’s rapid Rust rewrite with AI?](https://blog.pragmaticengineer.com/the-pulse-what-can-we-learn-from-buns-rapid-rust-rewrite-with-ai/)) demonstra que a IA muda radicalmente a equação econômica das reescritas completas de sistemas complexos, permitindo a adoção de linguagens que garantem *memory safety* a um custo até então proibitivo.

## 5. 🏦 IA & Negócios Bancários

A iminente entrada em vigor da regulamentação **DORA** nos impõe resiliência operacional e controle absoluto dos nossos fluxos. Neste contexto regulado, a soberania dos *LLMs* e a conformidade dos sistemas de agentes tornam-se questões estratégicas maiores, exigindo arquiteturas controladas de ponta a ponta e mecanismos de controle humano integrados desde a concepção.

## 🏢 Projetos Reais em Escala

*   **Netflix**: Hospedagem interna de *LLMs* em grande escala via *vLLM* e *Triton Inference Server*, e mapeamento dinâmico de topologias de serviços com *eBPF* e *Kafka*.
*   **GitHub**: Otimização de seu agente de revisão de código *Copilot*, reduzindo o contexto fornecido à IA, diminuindo os custos em 20% e melhorando a relevância.
*   **Cloudflare**: Implantação de ferramentas de IA para pré-analisar riscos de *Pull Requests* e *open-sourcing* de `pvcli` para tecnologias de proteção à privacidade (*OHTTP*).
*   **AWS**: Arquitetura *serverless* para assistente de IA com *Human-in-the-Loop* assíncrono na Pelago, e resiliência multi-região para implantações *CloudFormation*.
*   **Uber**: Uso de ferramentas de IA para pré-analisar riscos de PRs diante da explosão no volume de código gerado.

## 🚀 Projetos Piloto para Lançar em 3 Meses

Para transformar esses insights em valor concreto para nosso grupo bancário, aqui estão 4 propostas de projetos piloto aplicáveis rapidamente:

### Projeto 1: AI Gateway de Empresa Soberana
- **Objetivo**: Validar a capacidade de centralizar, auditar e proteger o consumo de LLM (externos e internos) por meio de um gateway único, sem adicionar latência crítica (> 50ms).
- **Escopo da equipe**: ~10 pessoas (1 Arquiteto de Empresa, 1 Especialista em SecOps, 2 Engenheiros DevOps, 3 Desenvolvedores Backend, 1 Engenheiro de Dados, 1 Product Owner, 1 QA).
- **Duração & Marcos**: Mês 1: Escolha técnica e roteamento semântico básico; Mês 2: Mascaramento de dados sensíveis e trilha de auditoria; Mês 3: Integração em 2 aplicações piloto e testes de carga.
- **Critérios de sucesso**: 100% dos vazamentos de dados de identificação (PII) bloqueados a montante; Latência adicional < 40ms.
- **Riscos**: Sobrecarga de latência relacionada ao processamento semântico. *Mitigação:* Modelos de filtragem ultraleves localmente no gateway.

### Projeto 2: AI-Assisted Code Guard - Automação de Revisões
- **Objetivo**: Desobstruir as revisões de código integrando um agente de IA focado em conformidade com padrões de segurança bancária e *Clean Code* no *diff*.
- **Escopo da equipe**: ~10 pessoas (1 Desenvolvedor Líder, 1 Arquiteto de Software, 4 Desenvolvedores Sênior, 1 Engenheiro AppSec, 1 Engenheiro DevOps, 1 PO, 1 QA).
- **Duração & Marcos**: Mês 1: Definição das regras críticas de codificação e configuração do agente; Mês 2: Integração na plataforma Git para comentários automáticos; Mês 3: Implantação em 3 equipes piloto e ajuste dos *prompts*.
- **Critérios de sucesso**: Tempo médio de validação de PR reduzido em 30%; Taxa de relevância dos comentários da IA > 80%.
- **Riscos**: Rejeição pelos desenvolvedores devido a falsos positivos. *Mitigação:* Escopo estrito de regras factuais no início.

### Projeto 3: Mapeamento Dinâmico Zero-Trust via eBPF
- **Objetivo**: Obter visibilidade em tempo real das topologias de microsserviços e identificar fluxos não autorizados sem modificar o código aplicativo.
- **Escopo da equipe**: ~10 pessoas (1 Arquiteto de Infraestrutura/Redes, 3 Engenheiros de Plataforma/Kubernetes, 2 Especialistas em SecOps, 2 SRE, 1 Desenvolvedor Backend, 1 PO).
- **Duração & Marcos**: Mês 1: Implantação de agentes eBPF em cluster não produtivo; Mês 2: Coleta de fluxos e criação da topologia dinâmica; Mês 3: Simulação de incidentes e validação da contrapressão automática.
- **Critérios de sucesso**: Detecção automática de 100% das comunicações inter-serviços; Sobrecarga de CPU < 1,5%.
- **Riscos**: Resistência das equipes de segurança a ferramentas de *kernel*. *Mitigação:* Garantias de eBPF em modo apenas leitura e envolvimento precoce das equipes de segurança.

### Projeto 4: Modernização de um Microsserviço Legacy para uma Versão Segura
- **Objetivo**: Avaliar a aceleração proporcionada pela IA para migrar um componente crítico *legacy* para uma linguagem moderna (Rust/Java 21) com segurança de memória aprimorada.
- **Escopo da equipe**: ~10 pessoas (1 Arquiteto Aplicativo, 4 Desenvolvedores, 2 Engenheiros QA, 1 DevOps, 1 Especialista em Segurança, 1 PO).
- **Duração & Marcos**: Mês 1: Isolamento do componente e *harness* de testes automatizados; Mês 2: Reescrita assistida por IA; Mês 3: Testes diferenciais e implantação em modo *"Shadow"*.
- **Critérios de sucesso**: Cobertura de testes de não regressão em 100%; Redução de recursos de CPU/Memória em pelo menos 40%; Tempo de migração reduzido pela metade.
- **Riscos**: Bugs lógicos sutis introduzidos pela IA. *Mitigação:* Testes *end-to-end* executados em paralelo nos sistemas antigo e novo.

---
**💬 Pergunta para engajar a discussão:** Como sua organização lida com o aumento do volume de *Pull Requests* geradas por IA? Vocês já iniciaram medidas de revisão assistida por IA ou implantação de *AI Gateways*?
