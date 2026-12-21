# 🚀 Gestionar la explosión del código de IA, soberanía de los LLM y resiliencia operativa

Como arquitectos dentro de un gran grupo bancario europeo, esta semana nos enfrentamos a un doble desafío. Por un lado, la inminente entrada en vigor de la normativa **DORA** nos exige una resiliencia operativa y un control absoluto de nuestros flujos. Por otro, la ola de la IA generativa está transformando nuestro modelo de ingeniería y gobernanza. Esta semana, mi vigilancia se centra en las dinámicas de la IA en producción, la crisis de crecimiento que sufren nuestros ciclos de entrega de código y los nuevos enfoques de infraestructura para garantizar nuestra soberanía y resiliencia.

## 1. 🔄 Racionalización y simplificación del SI

Como institución financiera, la solidez de nuestros cimientos sigue siendo nuestra prioridad innegociable.

*   **Observabilidad y topologías dinámicas:** Netflix detalla cómo mapean sus dependencias de servicios a gran escala en tiempo real combinando flujos **eBPF** y Kafka ([Building Service Topology at Scale](https://netflixtechblog.com/building-service-topology-at-scale-architecture-challenges-and-lessons-learned-f4b792f3f0d8?source=rss----2615bd06b42e---4)). Su principal lección radica en la gestión de la contrapresión reactiva (*reactive backpressure*) para evitar el colapso de los sistemas de observabilidad durante incidentes mayores.
*   **Privacidad por diseño (Zero Trust):** Cloudflare libera en *open-source* `pvcli` ([We’re open-sourcing our privacy proxy CLI](https://blog.cloudflare.com/open-sourcing-our-privacy-proxy-cli/)), una herramienta que facilita la adopción de **Oblivious HTTP (OHTTP)**. Este protocolo permite disociar la identidad del usuario (IP) de la solicitud aplicativa mediante un relé de confianza de terceros. Una tecnología clave para nuestras arquitecturas de transacciones anonimizadas o telemetría altamente confidencial.
*   **Resiliencia multi-región:** AWS propone una guía rigurosa sobre la alta disponibilidad *active-active* de nuestros despliegues de infraestructura ([Building multi-Region resiliency for AWS CloudFormation custom resource deployment](https://aws.amazon.com/blogs/architecture/building-multi-Region-resiliency-for-AWS-CloudFormation-custom-resource-deployment/)). Mediante el uso de bloqueos distribuidos con DynamoDB Global Tables, aseguran los despliegues de infraestructura multi-región sin riesgo de ejecuciones concurrentes destructivas.

## 2. 🏗️ Arquitectura evolutable e ingeniería de software

Ante la volatilidad de los modelos y las API de IA, InfoQ propone un patrón de arquitectura evolutable imprescindible: el **AI Gateway** ([An Evolutionary Architecture Pattern for Managing AI’s Pace of Change](https://www.infoq.com/articles/evolutionary-architecture-pattern/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=Architecture)). Este componente actúa como una capa de abstracción y desacoplamiento. Centraliza los *guardrails* de seguridad, el enrutamiento semántico, la auditabilidad de las solicitudes y la gestión de identidad de los agentes sin impactar las aplicaciones de negocio.

## 3. 🧠 Datos e IA Agente

Ya no es la era de los POC (*Proof of Concepts*) con APIs de terceros. Para un gran grupo financiero, los desafíos de soberanía de datos, cumplimiento normativo y control de costes exigen una transición hacia arquitecturas dominadas de extremo a extremo.

*   **El alojamiento soberano a escala:** La experiencia de Netflix sobre el alojamiento interno de sus LLM ([*In-House LLM Serving at Netflix*](https://netflixtechblog.com/in-house-llm-serving-at-netflix-a5a8e799ea2c?source=rss----2615bd06b42e---4)) es una mina de oro. Basándose en la arquitectura *vLLM* y *Triton Inference Server*, demuestran que es posible desacoplar finamente los artefactos de los modelos de la infraestructura de servicio. Para nuestros bancos, es la prueba de que alojar nuestros propios modelos (abiertos o especializados) en nuestros *clouds* privados o entornos híbridos no solo es un requisito de seguridad, sino también una opción técnicamente y económicamente viable.
*   **El impuesto de orquestación y el "Human-in-the-Loop":** Al diseñar sistemas de agentes complejos, Martin Fowler introduce un concepto clave: *"The Orchestrator's Tax"* ([*The Orchestrator's Tax*](https://martinfowler.com/articles/orchestrator-tax.html)). El uso de subagentes no sirve únicamente para paralizar tareas, sino sobre todo para proteger la ventana de contexto (*context window*) del orquestador principal. Una delegación incorrecta sobrecarga el modelo central, degrada la pertinencia y dispara los costes de transacción (tokens). Para integrar estos agentes en nuestros procesos regulados, la arquitectura basada en eventos y *serverless* propuesta por AWS ([*Building a serverless AI assistant at Pelago*](https://aws.amazon.com/blogs/architecture/building-a-serverless-ai-assistant-at-pelago-concept-to-care-in-two-weeks/)) muestra cómo incrustar un control humano obligatorio (*Human-in-the-Loop*) de manera asíncrona, garantizando el cumplimiento sin bloquear la experiencia de usuario.

## 4. 💻 Agente Desarrollador & Desarrollador Aumentado

Si la IA generativa promete multiplicar la productividad de nuestros desarrolladores, desplaza los cuellos de botella de manera crítica dentro de nuestro ciclo de vida de desarrollo de software (SDLC).

```
[Antes de IA]  Desarrollo (Lento) ──> Revisión de Código (Rápida) ──> Despliegue
[Con IA]      Desarrollo (Ultra-Rápido) ──> REVISIÓN DE CÓDIGO (CUELLO DE BOTELLA) ──> Despliegue
```

*   **El coste real del "Sí" ha cambiado:** Como señala muy bien la ingeniería de GitHub ([The cost of saying yes has changed](https://github.blog/engineering/the-cost-of-saying-yes-has-changed/)), generar la primera versión de un código ya no cuesta nada. El verdadero coste ahora radica en el mantenimiento a largo plazo, el cumplimiento normativo, la seguridad y la deuda técnica (*Total Cost of Ownership*). La gobernanza del alcance del proyecto debe evolucionar: en lugar de debatir la viabilidad técnica, debemos arbitrar sobre la responsabilidad y la capacidad humana para mantener ese código generado.
*   **El cuello de botella de las Pull Requests:** Gergely Orosz lanza la alarma ([The Pulse: concern about massive increase in code review load](https://blog.pragmaticengineer.com/the-pulse-new-trend-concern-about-massive-increase-in-code-review-load/)): la adopción masiva de asistentes de código provoca una explosión en el volumen de código a revisar. Los desarrolladores senior pasan sus jornadas revisando PRs masivas, arriesgando fatiga cognitiva y aprobaciones automáticas (*rubber-stamping*). Empresas como Uber o Cloudflare implementan herramientas de IA para preanalizar el riesgo de las PRs. No obstante, cuidado con el efecto perverso de las malas herramientas de IA. GitHub comparte sus aprendizajes sobre la mejora de su propio agente de revisión de código ([Better tools made Copilot code review worse](https://github.blog/ai-and-ml/github-copilot/better-tools-made-copilot-code-review-worse-heres-how-we-actually-improved-it/)). Al proporcionar demasiado contexto al agente (búsqueda amplia en todo el repositorio), la herramienta se degradó al entrar en bucles de análisis infinitos (*browsing loops*). Fue al recentrar la IA en el comportamiento específico de un revisor humano (análisis estricto del *diff*) como redujeron los costes en un 20 % y mejoraron significativamente la pertinencia de los comentarios.
*   **La modernización de arquitecturas legacy:** La IA no es solo una fábrica de nuevas funcionalidades, sino también una palanca de modernización. El caso de estudio sobre la reescritura del runtime Bun de Zig a Rust ([The Pulse: What can we learn from Bun’s rapid Rust rewrite with AI?](https://blog.pragmaticengineer.com/the-pulse-what-can-we-learn-from-buns-rapid-rust-rewrite-with-ai/)) demuestra que la IA cambia radicalmente la ecuación económica de las reescrituras completas de sistemas complejos, permitiendo adoptar lenguajes que garantizan la seguridad de memoria (*memory safety*) a un coste hasta ahora prohibitivo.

## 5. 🏦 IA & Negocios Bancarios

La inminente entrada en vigor de la regulación **DORA** nos exige una resiliencia operativa y un control absoluto de nuestros flujos. En este contexto regulado, la soberanía de los LLM y la conformidad de los sistemas de agentes se convierten en temas estratégicos clave, requiriendo arquitecturas controladas de extremo a extremo y mecanismos de control humano integrados desde el diseño.

## 🏢 Proyectos Reales Escalados

*   **Netflix:** Alojamiento interno de LLM a gran escala mediante vLLM y Triton Inference Server, y mapeo dinámico de topologías de servicios con eBPF y Kafka.
*   **GitHub:** Optimización de su agente de revisión de código Copilot al reducir el contexto proporcionado a la IA, disminuyendo los costes en un 20 % y mejorando la pertinencia.
*   **Cloudflare:** Implementación de herramientas de IA para preanalizar riesgos de Pull Requests y código abierto de `pvcli` para tecnologías de protección de la privacidad (OHTTP).
*   **AWS:** Arquitectura serverless para asistente de IA con *Human-in-the-Loop* asíncrono en Pelago, y resiliencia multirregión para despliegues de CloudFormation.
*   **Uber:** Uso de herramientas de IA para preanalizar el riesgo de las PRs ante la explosión de volumen de código generado.

## 🚀 Proyectos Piloto para Lanzar en 3 Meses

Para transformar estos *insights* en valor concreto para nuestro grupo bancario, aquí tienes 4 propuestas de proyectos piloto aplicables rápidamente:

### Proyecto 1: *AI Gateway* de Empresa Soberana
- **Objetivo**: Validar la capacidad de centralizar, auditar y asegurar el consumo de LLM (externos e internos) mediante una pasarela única sin añadir latencia crítica (> 50 ms).
- **Perímetro del equipo**: ~10 personas (1 Arquitecto Empresarial, 1 Experto en *SecOps*, 2 Ingenieros *DevOps*, 3 Desarrolladores *Backend*, 1 *Data Engineer*, 1 *Product Owner*, 1 *QA*).
- **Duración y hitos**: Mes 1: Elección técnica y enrutamiento semántico básico; Mes 2: Ofuscación de datos sensibles y *audit trail*; Mes 3: Integración en 2 aplicaciones piloto y pruebas de carga.
- **Criterios de éxito**: 100 % de fugas de datos de identificación (*PII*) bloqueadas *upstream*; Latencia adicional < 40 ms.
- **Riesgos**: Sobrecarga de latencia por procesamiento semántico. *Mitigación*: Modelos de filtrado ultraligeros en local en la pasarela.

### Proyecto 2: *AI-Assisted Code Guard* – Automatización de Revisiones
- **Objetivo**: Descongestionar las revisiones de código integrando un agente de IA enfocado en el cumplimiento de estándares de seguridad bancaria y *Clean Code* sobre el *diff*.
- **Perímetro del equipo**: ~10 personas (1 *Lead Developer*, 1 Arquitecto de Software, 4 Desarrolladores *Senior*, 1 Ingeniero *AppSec*, 1 Ingeniero *DevOps*, 1 *PO*, 1 *QA*).
- **Duración y hitos**: Mes 1: Definición de reglas de codificación críticas y configuración del agente; Mes 2: Integración en la plataforma Git para comentarios automáticos; Mes 3: Despliegue en 3 equipos piloto y ajuste de *prompts*.
- **Criterios de éxito**: Tiempo medio de validación de *PR* reducido en un 30 %; Tasa de relevancia de los comentarios de la IA > 80 %.
- **Riesgos**: Rechazo por parte de los desarrolladores ante falsos positivos. *Mitigación*: Ámbito estricto de reglas factuales al inicio.

### Proyecto 3: Cartografía Dinámica *Zero-Trust* mediante eBPF
- **Objetivo**: Obtener visibilidad en tiempo real de las topologías de microservicios e identificar flujos no autorizados sin modificar el código aplicativo.
- **Perímetro del equipo**: ~10 personas (1 Arquitecto de Infraestructura/Red, 3 Ingenieros de Plataforma/*Kubernetes*, 2 Especialistas en *SecOps*, 2 *SRE*, 1 Desarrollador *Backend*, 1 *PO*).
- **Duración y hitos**: Mes 1: Despliegue de agentes eBPF en *cluster* no productivo; Mes 2: Recopilación de flujos y creación de la topología dinámica; Mes 3: Simulación de incidentes y validación de la contrapresión automática.
- **Criterios de éxito**: Detección automática del 100 % de las comunicaciones inter-servicios; Sobrecarga de CPU < 1.5 %.
- **Riesgos**: Resistencia de los equipos de seguridad ante herramientas de *kernel*. *Mitigación*: Garantías eBPF en modo solo lectura e implicación temprana de los equipos de seguridad.

### Proyecto 4: Modernización de un Microservicio *Legacy* hacia una Versión Segura
- **Objetivo**: Evaluar la aceleración proporcionada por la IA para migrar un componente crítico *legacy* a un lenguaje moderno (Rust/Java 21) con mayor seguridad de memoria.
- **Perímetro del equipo**: ~10 personas (1 Arquitecto Aplicativo, 4 Desarrolladores, 2 Ingenieros *QA*, 1 *DevOps*, 1 Experto en Seguridad, 1 *PO*).
- **Duración y hitos**: Mes 1: Aislamiento del componente y arnés de pruebas automatizadas; Mes 2: Reescritura asistida por IA; Mes 3: Pruebas diferenciales y despliegue en modo *"Shadow"*.
- **Criterios de éxito**: Cobertura de pruebas de no regresión del 100 %; Reducción de recursos CPU/Memoria de al menos un 40 %; Tiempo de migración reducido a la mitad.
- **Riesgos**: *Bugs* lógicos sutiles introducidos por la IA. *Mitigación*: Pruebas *end-to-end* ejecutadas en paralelo en el sistema antiguo y nuevo.

---
**💬 Pregunta para fomentar el debate:** ¿Cómo afronta su organización el aumento del volumen de *Pull Requests* generadas por IA? ¿Ya han iniciado procesos de revisión asistida por IA o despliegue de *AI Gateways*?
