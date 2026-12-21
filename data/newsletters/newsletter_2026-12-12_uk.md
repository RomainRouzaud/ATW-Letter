# 🚀 **Технологічний огляд S50: автономні агенти, суверенна хмара та технічний борг у центрі уваги**

Цей тиждень позначає переломний момент: агентний ШІ більше не просто допомагає розробнику, він радикально трансформує наші пайплайни CI/CD, наші стратегії інфраструктури (від bare-metal до суверенної хмари) та наші зобов'язання щодо governance. Серед анонсів моделей, здатних міркувати 24 години поспіль, інцидентів у supply chain, що націлені на інструменти кодування ШІ, та регуляторного тиску (DORA, EU AI Act, MiCA), банківський ІТ-директорат стикається з безпрецедентним прискоренням. Ось наш стратегічний аналіз.

## 1. 🔄 Раціоналізація та спрощення ІС

Раціоналізація більше не є опцією: вона стає умовою економічного виживання. **Railway** демонструє, що лише з 48 співробітниками можна обслуговувати 5 мільйонів користувачів, поєднуючи власні стійки bare-metal та орендовані хмарні потужності, керовані інтелектуальним оркестратором, який вирішує розміщення workloads відповідно до витрат ([читати статтю](https://newsletter.pragmaticengineer.com/p/building-a-bare-metal-cloud-provider)). Цей гібридний підхід "FinOps native" безпосередньо звертається до наших власних стратегій хостингу.

Щодо observability, **Bajaj General Insurance** скоротила латентність пошуку логів з 40-60 секунд до менше однієї секунди на 15 ТБ даних, мігрувавши на Amazon OpenSearch Service з tiered storage, усунувши критичний SPOF ([AWS Architecture Blog](https://aws.amazon.com/blogs/architecture/how-bajaj-general-insurance-achieved-sub-second-log-search-with-amazon-opensearch-service/)). **Capital One** просуває стандартизацію з OpenTelemetry, щоб розв'язати збір телеметрії від її візуалізації, уникаючи vendor lock-in у всій розподіленій ІС ([Capital One Tech](https://medium.com/capital-one-tech/centralized-observability-with-opentelemetry-e2ac6ad5a998)).

AWS сприяє раціоналізації архітектур service mesh з **ELB for Envoy** у GA: кероване патчування, ізоляція Nitro у VPC клієнта, зі збереженням конфігурації xDS ([InfoQ](https://www.infoq.com/news/2026/12/elb-envoy-generally-available/)). Нарешті, **GitHub** детально описує свою міграцію на Azure multi-регіон (46 первинних баз MySQL перенесено, кластери Kubernetes >1000 вузлів) зі стратегіями load shedding за пріоритетом та DR-вправами за 4 хвилини 40 секунд ([GitHub Engineering](https://blog.github.com/news-insights/company-news/github-availability-report-november-2026/)).

## 2. 🏗️ Еволюційна Архітектура та Програмна Інженерія

**Simon Wardley** нагадує нам за допомогою своїх Wardley Maps, що архітектурна стратегія має базуватися на картографуванні еволюції компонентів (Genesis → Commodity), щоб визначати, куди інвестувати, а що комодитизувати ([Better for Less](https://medium.com/wardleymaps/better-for-less-58fe8c0a3aaa), [A good enough map](https://blog.gardeviance.org/2024/02/a-good-enough-map.html)). Цей підхід викриває антипатерни масового аутсорсингу за LOTами та дорогого контролю змін.

Для бізнес-моделювання **Domain-Driven Design** (Bounded Contexts, Ubiquitous Language) залишається ключовим для узгодження коду зі складними банківськими бізнес-правилами незалежно від монолітної чи мікросервісної архітектури ([ByteByteGo](https://blog.bytebytego.com/p/domain-driven-design-ddd-demystified-182)). Щодо узгодженості розподілених даних, **ByteByteGo** пропонує повну карту моделей (eventual, causal, linearizability) для вибору між сильною узгодженістю (залишки на рахунках) та розслабленою (аналітика) ([The Full Spectrum Of Data Consistency Models](https://blog.bytebytego.com/p/the-full-spectrum-of-data-consistency)).

**Capital One** детально описує свою cell-based архітектуру для тривалих розподілених обчислювальних навантажень (Ray, Spark) з управлінням дренажем та чекпоінтингом multi-AZ ([Capital One Tech](https://medium.com/capital-one-tech/cell-architecture-for-distributed-compute-79ef14a94a33)). **Netflix** виносить інференс через Triton Inference Server та Open Inference Protocol, обробляючи 1 мільйон запитів/секунду на сотнях типів моделей (від класичного ML до LLM) в архітектурі, відокремленій від JVM ([Netflix Tech Blog](https://netflixtechblog.com/inference-in-netflixs-model-serving-from-classical-ml-to-llms-28ba6b9b08f1)). Нарешті, **Cloudflare** анонсує термінову міграцію до постквантової криптографії (PQC) до січня 2027 року для сертифікатів TLS після виявлення ШІ математичних вразливостей у P-256 ([Cloudflare Blog](https://blog.cloudflare.com/pq-your-domain/)).

## 3. 🧠 Data & Agentic AI

Управління даними поєднується з генеративним ШІ у **IBM watsonx.data Intelligence**: семантичне збагачення метаданих DB2 та Text-to-SQL дозволяють запитувати природною мовою конфіденційні банківські дані (ризикові експозиції, транзакції) у спосіб, що піддається аудиту та відповідає нормативним вимогам ([IBM Data & AI](https://medium.com/ibm-data-ai/ibm-watsonx-data-intelligence-metadata-enrichment-text-to-sql-bf03eef1451b)).

Для виявлення шахрайства та AML **Neo4j GraphAware Hume 3.3** впроваджує Agentic GraphRAG з відповідями, що відстежуються до джерела (Maestro Deep Read), та функцією "Bring Your Own Data" для інтеграції CSV у граф розслідування без написання коду ([Neo4j Blog](https://neo4j.com/blog/news/graphaware-hume-3-3/)). **AWS Neptune** захищає графи багатокомандних середовищ за допомогою Tag-Based Access Control (TBAC) для сегрегації AML vs KYC ([AWS Neptune Blog](https://aws.amazon.com/blogs/database/securing-multi-team-amazon-neptune-with-tag-based-access-control/)).

Щодо цифрового суверенітету, **Microsoft Ignite 2026** анонсує Azure Foundry Local на Azure Local із confidential computing (AMD SEV-SNP, Intel TDX, конфіденційні GPU незабаром) для запуску агентів ШІ (шахрайство, KYC, скоринг) локально, що гарантує резиденцію даних та відповідність DORA ([Azure Blog](https://azure.microsoft.com/en-us/blog/from-sovereign-datacenters-to-the-factory-floor-azure-on-your-terms-at-microsoft-ignite-2026/)). **Meltwater** демонструє багаторівневу архітектуру Elasticsearch (hot/warm/cold/vector) на Graviton4 для мільярдів документів із субсекундною затримкою ([AWS Architecture Blog](https://aws.amazon.com/blogs/architecture/how-meltwater-boosted-elasticsearch-performance-with-aws-graviton4/)). **IBM Instana** забезпечує спостережуваність агентів ШІ через Task Hierarchy та Trajectory (ReAct: Thought/Action/Observation) для відстеження ланцюжка міркувань та виявлення аномалій ([IBM Cloud](https://medium.com/ibm-cloud/a-walkthrough-of-task-hierarchy-and-trajectory-in-instana-6d5ef8f92dd6)). Нарешті, **AWS AgentCore Memory** додає фільтрацію за атрибутами для агентів у великому масштабі (200 взаємодій, 5000 паралельних сесій) ([Off-by-none](https://offbynone.io/issues/371/)).

## 4. 💻 Агент-розробник та розробник з підсиленням

Цей тиждень підтверджує масштабування автономних програмних агентів (SWE agents). **OpenAI GPT-6.3 Astra** демонструє відмінні результати на Terminal-Bench 4.1 зі зниженням вартості за завдання в 10 разів та режимом «persistent reasoning», що дозволяє 24 години автономної роботи над складними рефакторингами ([Simon Willison](https://simonwillison.net/2026/Dec/11/gpt-63-astra/)). **JetBrains** детально описує інтеграцію RAG pipeline для семантичного пошуку коду в Claude Code/Codex із файлами інструкцій (CLAUDE.md), хуками prefetch та офлайн-бенчмарками для вимірювання реальних приростів ([JetBrains AI](https://blog.jetbrains.com/ai/2026/12/building-a-rag-pipeline-for-semantic-code-search-a-developer-diary-and-field-notes-2/)). Їхня модель **Mellum2.1 Instruct** (MoE 12B/2.5B) забезпечує відповіді у 1,8 раза швидші для простих агентних завдань, що ідеально для локального інференсу ([JetBrains AI](https://blog.jetbrains.com/ai/2026/11/mellum2-1-instruct-is-out-bringing-faster-answers-for-coding-agents/)).

Пайплайни CI/CD мають адаптуватися: **Stripe** генерує понад 1000 PR, злитих агентами «Minions», із 50 000 збірок на тиждень, що потребує коротких циклів зворотного зв'язку, content-based кешування та DAG для пайплайнів ([Refactoring.fm](https://refactoring.fm/p/how-ai-is-changing-cicd)). **Anthropic** пояснює, як підтримувати якість рев'ю, коли обсяг PR подвоювався кожні 45 днів: автоматизоване сортування змін, що потребують людського рев'ю, скорочення відкатів на дві третини, збільшення delivered-змін у 7 разів ([Claude Blog](https://claude.dev/blog/our-prs-doubled-every-45-days/)). Вони також застерігають від анти-патернів «agent harnesses» для безпечного розгортання Claude Code у корпоративному середовищі ([Claude Blog](https://claude.dev/blog/unhobbling-agent-harnesses/)).

**Mozilla** використала GPT-6 Cyber для виявлення 146 багів у Firefox за 3 тижні з людською валідацією виправлень (human-in-the-loop) ([OpenAI](https://openai.com/business/customer-stories/mozilla-firefox-security)). **Addy Osmani** попереджає про «agentic skill decay»: без свідомого навчання розробники втрачають експертизу, надмірно делегуючи ШІ, що послаблює супроводжуваність ІС ([Addy Osmani](https://addyosmani.com/blog/agentic-skill-decay/)). Щодо brownfield він детально описує стратегії розгортання агентів у legacy-кодових базах банків без погіршення технічного боргу ([Addy Osmani](https://addyosmani.com/blog/brownfield-agentic-engineering/)).

Безпека ланцюга постачання є критичною: інцидент **GitHub** травня 2026 (зловмисне розширення VS Code Nx Console, що викрало токен OAuth і скопіювало 4300 репозиторіїв) підкреслює важливість ротації облікових даних та governance доступу в середовищах DevSecOps ([GitHub Blog](https://blog.github.com/security/update-on-the-may-2026-github-security-incident/)). **Sourcegraph** пропонує ШІ-запити для швидкого виявлення застосунків, вразливих до CVE-2026-142748 (NemesIIS), що таргетить ASP.NET ([Sourcegraph](https://sourcegraph.com/blog/dotnet-framework-aspnet-cve-2026-142748-find-affected-apps)).

Щодо оцінювання, **Qodo** ставить питання вимірювання хибнонегативів у ШІ-рев'ю коду та балансу сигнал/шум через GitHub ReviewBench ([Qodo](https://www.qodo.ai/blog/how-much-should-a-code-reviewer-say-qodo-on-githubs-reviewbench/)). **Martin Fowler** повідомляє, що високий технічний борг (CodeScene score 2.8 проти 9.7) збільшує вартість рев'ю агентами ШІ з 22% до 35%, причому «Complex Method» та «Complex Conditional» є найдорожчими ([Martin Fowler](https://martinfowler.com/fragments/2026-11-20.html)). **Cursor** (залучення 60 млн $, інтеграція Supermaven) консолідує ринок агентних IDE, ставлячи питання governance згенерованого коду та vendor risk ([Cursor](https://cursor.com/blog/supermaven), [Cursor](https://cursor.com/blog/series-a)). Нарешті, **Cloudflare** відкрила вихідний код Infire — свого движка інференсу на Rust, оптимізованого для пропускної здатності GPU та безпеки пам'яті, з підтримкою Kimi K2.5 та «Agent Swarm» ([Cloudflare](https://blog.cloudflare.com/open-sourcing-infire/)).

## 5. 🏦 ШІ та банківські напрями: Retail, Asset Management, CIB та цифрові активи

### Retail Banking (Роздрібний банкінг)
**Entity resolution** у великих масштабах (blocking, matching, clustering) дозволяє створювати надійні довідники клієнтів (Customer 360) та забезпечувати відповідність KYC/AML, ідентифікуючи реальні сутності за численними описами ([The Morning Paper](https://blog.acolyer.org/2020/12/14/entity-resolution/)). Виявлення транзакційного шахрайства в реальному часі спирається на графові архітектури (Neptune/Neo4j) та моделі інференсу на 1M RPS, як у Netflix ([Netflix Tech Blog](https://netflixtechblog.com/inference-in-netflixs-model-serving-from-classical-ml-to-llms-28ba6b9b08f1)). Скоринг кредиту в реальному часі використовує суверенні інфраструктури (Azure Foundry Local) для обробки конфіденційних даних on-premise із застосуванням confidential computing ([Azure Blog](https://azure.microsoft.com/en-us/blog/from-sovereign-datacenters-to-the-factory-floor-azure-on-your-terms-at-microsoft-ignite-2026/)).

### Asset Management (Управління активами)
Agentic GraphRAG (Neo4j Hume 3.3) дозволяє запитувати неструктуровані документи (фінансові звіти, earnings calls) із простежуваними відповідями, що є критично важливим для автоматичного синтезу та аналізу ринкових настроїв ([Neo4j Blog](https://neo4j.com/blog/news/graphaware-hume-3-3/)). Керований Text-to-SQL (IBM watsonx) демократизує доступ до структурованих даних (портфелі, експозиції) через природну мову з повною аудитованістю для відповідності ESG та регуляторної звітності ([IBM Data & AI](https://medium.com/ibm-data-ai/ibm-watsonx-data-intelligence-metadata-enrichment-text-to-sql-bf03eef1451b)).

### Corporate & Investment Banking (CIB / Корпоративний та інвестиційний банкінг)
Автоматизована витяжка та аудит складних контрактів (term sheets, проспекти, УУВ на 100 сторінок) за допомогою ШІ, як зазначив Martin Fowler, різко скорочують терміни due diligence ([Martin Fowler](https://martinfowler.com/fragments/2026-11-20.html)). Моделювання ризиків та прайсинг деривативів у реальному часі спираються на роз'єднані архітектури інференсу (Triton) та потокові конвеєри даних у реальному часі ([Netflix Tech Blog](https://netflixtechblog.com/inference-in-netflixs-model-serving-from-classical-ml-to-llms-28ba6b9b08f1)). Моніторинг ринків та виявлення зловживань на ринку використовують графи даних (Neptune TBAC) для відстеження зв'язків між сутностями ([AWS Neptune Blog](https://aws.amazon.com/blogs/database/securing-multi-team-amazon-neptune-with-tag-based-access-control/)).

### Digital Assets & Crypto
**Bruce Schneier** описує шахрайство через "address poisoning" (схожі адреси), внаслідок якого за 3 роки було викрадено 89 млн $ USDT, підкреслюючи важливість проактивного on-chain моніторингу та ретельної перевірки адрес для інституційного зберігання (custody) ([Bruce Schneier](https://www.schneier.com/blog/archives/2026/12/stealing-cryptocurrency-using-look-alike-addresses.html)). Відповідність MiCA та Travel Rule потребують інфраструктур автоматизованої звітності та виявлення аномалій on-chain із детермінованими запобіжниками для управління ризиками ліквідності DeFi.

## 📊 Технічна інфографіка тижня

![IBM watsonx.data Intelligence: Архітектура Text-to-SQL із семантичним збагаченням метаданих](https://cdn-images-1.medium.com/max/1024/1*oLp0hUImLEn__rp5nDmLmA.png)

**Аналіз для великого банку:**
Ця архітектура ілюструє патерн **Semantic Layer + Text-to-SQL governed**, критичний для наших завдань compliance. Тут розрізняють:
- **Шар інжесту**: підключення до джерел DB2 (core banking, ризик, транзакції) через захищені конектори.
- **Семантичне збагачення**: застосування бізнес-термінів, описів та оцінок якості до метаданих (Metadata Enrichment), створюючи спільний бізнес-"словник" між IT та бізнесом.
- **Движок Text-to-SQL**: переклад природної мови на оптимізовані SQL-запити з шаром governance (audit logs, маскування конфіденційних даних відповідно до прав доступу).
- **API FastAPI**: безпечне надання сервісу агентам ШІ або бізнес-інтерфейсам (chatbot KYC, Risk Copilot).

**Операційні завдання:** Ця архітектура дозволяє розгортати надійних агентів ШІ на наших конфіденційних банківських даних без прямого розкриття складних технічних схем. Governance інтегровано з самого початку (GDPR, можливість аудиту запитів). Для scaling на IBM Cloud необхідно стежити за затримкою збагачення метаданих на великих обсягах та caching семантичних embeddings.

*Джерело: [IBM Data & AI - watsonx.data Intelligence](https://medium.com/ibm-data-ai/ibm-watsonx-data-intelligence-metadata-enrichment-text-to-sql-bf03eef1451b)*

## 🗺️ Стратегічна карта (Wardley Map) тижня

![Wardley Map - Навчальний приклад чайної від Simon Wardley](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgdDK7_kvC0fkbYJNouIDIUHo0yfvBugq5bKMmUxavEs3YKYzMNHZok1ibhTtU4jGlaRGeElExA0dVfmajAKTQHNdZJFaQbzx3RgYnMX3z2I0q9KX5ITL5ViB6f6LoXYv2aCslodOxxKJXmZdq0EeL6TBFMWUO-frYqS-M3UDfMe5JgLiodljA1Rg/w400-h145/map04.png)

**Стратегічний аналіз за методологією Wardley:**
Ця карта ілюструє вертикальний value chain (від user need "пити чай" вгорі до компонентів інфраструктури внизу) та горизонтальну вісь еволюції (Genesis зліва → Commodity справа).

- **Value chain**: Бачимо, як бізнес-потреба розкладається на компоненти (вода, чайник, чашка, чай) аж до базових commodities (електрика, водопровід).
- **Еволюція**: Компоненти зліва (Genesis/Custom) — це ті, де можна диференціюватися (наприклад, Custom чайник для конкретного чаю), тоді як праворуч (Commodity) мають бути стандартизовані (наприклад, електрика, вода).
- **Банківське застосування**: У нашій ІС інференс LLM швидко еволюціонує до Commodity (open-source моделі, стандартизовані API), тоді як бізнес-семантичний шар (banking ontologies, compliance rules) залишається Custom і є нашою диференціацією. Wardley Maps допомагають вирішувати, куди інвестувати (компоненти Genesis/Custom) і що купувати (commodity cloud, managed services як ELB Envoy або OpenSearch).

*Джерело: [Simon Wardley - A good enough map](https://blog.gardeviance.org/2024/02/a-good-enough-map.html)*

## 🚀 Проєкти-пілоти до запуску протягом 3 місяців

### Проєкт 1: Захищений агент-розробник для legacy codebase (Brownfield)
- **Мета** : Перевірити, чи може агент SWE (Claude Code/Codex) рефакторити критичний legacy-модуль (напр.: розрахунок кредитного ризику) без погіршення якості та безпеки, із посиленою людською gouvernanceю.
- **Склад команди** : 10 осіб — 3 senior backend-розробники, 2 front-розробники, 1 архітектор ІС, 1 RSSI, 1 PO з ризиків, 1 data engineer, 1 DevOps.
- **Тривалість та віхи** :
  - **M1** : Налаштування захищеного agent harness (anti-patterns Anthropic), інтеграція RAG semantic code search по репозиторію, визначення запобіжників (тести на відсутність регресій, рев'ю коду ІА + людиною).
  - **M2** : Перший спринт рефакторингу на ізольованому модулі, вимірювання "code health" (CodeScene) до/після, коригування промптів (CLAUDE.md).
  - **M3** : Розширення на другий модуль, оцінка згенерованого технічного боргу, звіт про відповідність (аудитованість коду, створеного ІА).
- **Критерії успіху** : Скорочення часу розробки на 30% на цільовому модулі ; рівень revert'ів < 2% ; показник CodeScene підтримується або покращується ; 100% PR перевіряються людиною + ІА.
- **Ризики** : Agentic skill decay (втрата навичок розробників) → пом'якшення через систематичні рев'ю та щотижневі ретроспективи ; Витік чутливого коду до моделі → пом'якшення через локальний інференс (Mellum2.1) або суверенне середовище (Azure Foundry Local).

### Проєкт 2: Semantic Code Search RAG для прикладного портфеля
- **Мета** : Розгорнути семантичний пошуковий движок (типу JetBrains Air Context) над нашим монолітним застосунком, щоб прискорити розуміння legacy-коду новими розробниками та агентами.
- **Склад команди** : 8 осіб — 2 backend-розробники, 1 data engineer (vector DB), 1 архітектор, 1 PO, 2 розробники-«амбасадори» бізнесу, 1 експерт з безпеки.
- **Тривалість та віхи** :
  - **M1** : Векторна індексація (Merkle-tree Git-aware) однієї бізнес-домени (напр.: платежі), налаштування prefetch-хуків.
  - **M2** : Інтеграція в IDE (VS Code/Cursor) з інструкціями для агента (AGENTS.md), офлайн-бенчмарки (кількість ходів, латентність, вартість).
  - **M3** : Розширення на 3 додаткові домени, вимірювання приросту продуктивності (час пошуку функції).
- **Критерії успіху** : Скорочення часу пошуку інформації в коді на 40% ; рівень впровадження > 70% розробників у межах периметра ; 0 інцидентів витоку даних.
- **Ризики** : Галюцинації агента щодо коду → пом'якшення через систематичну перевірку джерел (цитування файлів/рядків) ; Вартість індексації → пом'якшення через інкрементальну індексацію.

### Проєкт 3: GraphRAG для розслідування відповідності AML
- **Мета** : Перевірити Agentic GraphRAG (Neo4j Hume або Neptune) для прискорення розслідувань шахрайства/AML із простежуваними та регуляторно захищеними відповідями.
- **Склад команди** : 10 осіб — 2 data engineers (graph DB), 2 аналітики відповідності AML, 1 архітектор даних, 1 RSSI відповідності, 1 юридичний PO, 2 розробники, 1 експерт із шахрайства.
- **Тривалість та віхи** :
  - **M1** : Моделювання графа (сутності, транзакції, зв'язки) на вибірці анонімізованих даних, налаштування TBAC (tag-based access control).
  - **M2** : Розгортання агента GraphRAG із "Bring Your Own Data" (швидка інтеграція CSV), тести простежуваності відповідей (до джерела).
  - **M3** : Реальний кейс розслідування (синтетичні дані), вимірювання часу розслідування vs ручний процес, юридична валідація пояснюваності.
- **Критерії успіху** : Скорочення часу розслідування AML на 50% ; 100% відповідей простежуються до вихідних даних ; відповідність валідована внутрішньою функцією відповідності (DORA, аудованість).
- **Ризики** : Упередження в даних графа → пом'якшення через регулярний аудит алгоритмів ; Розкриття чутливих даних → пом'якшення через шифрування в стані спокою та суворий TBAC.

### Проєкт 4: Гібридний FinOps Bare-Metal/Cloud для навантажень ІА
- **Мета** : Оцінити модель Railway (власні стійки + орендований cloud) для наших навантажень інференсу ІА з метою оптимізації вартості за згенерований токен.
- **Склад команди** : 8 осіб — 2 архітектори інфраструктури, 1 FinOps, 1 data scientist (ML), 1 RSSI, 1 відповідальний за ІТ-закупівлі, 2 DevOps, 1 PO платформи.
- **Тривалість та віхи** :
  - **M1** : Аудит поточних витрат на інференс (публічний cloud), розрахунок TCO bare-metal vs cloud для наших моделей (GPU).
  - **M2** : Налаштування оркестратора розміщення навантажень (правила рішень вартість/латентність), тест на некритичній моделі.
  - **M3** : Розширення на критичну модель (асистент розробника), вимірювання досягнутої економії та латентності.
- **Критерії успіху** : Зниження вартості інференсу на 30–40% у тестовому периметрі ; латентність підтримується < 200 мс ; доступність > 99,9%.
- **Ризики** : Операційна складність гібрида → пом'якшення через автоматизацію оркестрації ; Ризик недовикористання bare-metal → пом'якшення через передбачувані навантаження (batch) на bare-metal, burst на cloud.

## 🏢 Реальні Проєкти, Масштабовані до Промислового Рівня

### Railway: Хмара на Bare-Metal у масштабі з командою з 48 осіб
- **Категорія**: Раціоналізація та Спрощення ІС
- **Контекст та Початковий Блокер**: Забезпечення продуктивної та економічної PaaS для 5 мільйонів користувачів без експоненційних витрат на чистий публічний хмарний сервіс.
- **Архітектура та Розгортання**: Гібридна інфраструктура (власні стійки bare-metal, доповнені орендованими хмарними потужностями), кастомний оркестратор, що визначає розміщення навантажень відповідно до вартості та затримки. Lean-команда з 48 співробітників.
- **Вимірюваний Вплив та Результати**: Вартість інфраструктури зменшена в кілька разів порівняно з чистим хмарним рішенням; здатність обслуговувати 5 млн користувачів із скороченою командою; демонстрація того, що bare-metal залишається актуальним для передбачуваних навантажень.
- **Публічне Джерело**: [The Pragmatic Engineer - Building a bare-metal cloud provider with 48 people](https://newsletter.pragmaticengineer.com/p/building-a-bare-metal-cloud-provider)

### Netflix: Уніфікована платформа інференсу на 1 млн RPS
- **Категорія**: Масштабована Архітектура та Програмна Інженерія
- **Контекст та Початковий Блокер**: Перехід від виконання, вбудованого в JVM, до винесеного сервісу інференсу, що підтримує класичний ML, deep learning та LLM у надвеликому масштабі.
- **Архітектура та Розгортання**: Triton Inference Server + Open Inference Protocol, архітектура out-of-process із роз'єднанням, повний workflow (збір контексту, кодування ознак, інференс, постобробка). ~1 мільйон запитів за секунду, сотні типів моделей.
- **Вимірюваний Вплив та Результати**: Оптимізована затримка для реального часу (ранжування контенту, виявлення шахрайства); лінійна масштабованість; керування версійованими моделями (єдиний артефакт).
- **Публічне Джерело**: [Netflix Tech Blog - Inference in Netflix's Model Serving](https://netflixtechblog.com/inference-in-netflixs-model-serving-from-classical-ml-to-llms-28ba6b9b08f1)

### Neo4j GraphAware Hume 3.3: Agentic GraphRAG для фінансової комплаєнс
- **Категорія**: Data & Agentic AI
- **Контекст та Початковий Блокер**: Надання аналітикам AML/протидії шахрайству можливості запитувати неструктуровані дані та складні графи з відповідями, що піддаються аудиту та є регуляторно захищеними.
- **Архітектура та Розгортання**: Maestro Deep Read (Agentic GraphRAG), функціональність "Bring Your Own Data" (візуальна інтеграція CSV без коду), 13 архітектурних схем для робочих процесів розслідування. Рішення GraphAware Financial Crime Intelligence розгорнуто у продакшені.
- **Вимірюваний Вплив та Результати**: Прискорення фінансових розслідувань; відповіді на 100% простежувані до джерела (пояснюваність, яку вимагають регулятори); демократизація аналізу даних (автономні аналітики без очікування data engineers).
- **Публічне Джерело**: [Neo4j Developer Blog - GraphAware Hume 3.3](https://neo4j.com/blog/news/graphaware-hume-3-3/)

### Anthropic: AI-рев'ю коду у масштабі (PR подвоюються кожні 45 днів)
- **Категорія**: Агент-розробник та Доповнений Розробник
- **Контекст та Початковий Блокер**: Підтримка якості та безпеки коду в умовах, коли обсяг Pull Requests подвоювався кожні 45 днів завдяки Claude Code, за суворих вимог до комплаєнс.
- **Архітектура та Розгортання**: Інтелектуальна автоматизація тріажу змін, що потребують людського перегляду, SWE-агенти для генерації коду, систематичний human-in-the-loop. Розгортання у масштабі підприємства (тисячі розробників).
- **Вимірюваний Вплив та Результати**: Скорочення revert'ів на дві третини (-66%); семикратне збільшення кількості доставлених змін; збереження якості незважаючи на вибухове зростання обсягу AI-генерованого коду.
- **Публічне Джерело**: [Claude Developer Blog - Our PRs doubled every 45 days](https://claude.dev/blog/our-prs-doubled-every-45-days/)

### Bajaj General Insurance: Субсекундна спостережуваність на 15 ТБ логів
- **Категорія**: IA та Банківські/Фінансові Бізнес-процеси (страхування/фінанси) — Observability
- **Контекст та Початковий Блокер**: Затримка 40–60 секунд для пошуку логів у самостійно керованих PostgreSQL/Redis, SPOF в кастомному API кореляції, високий MTTR під час інцидентів.
- **Архітектура та Розгортання**: Міграція на Amazon OpenSearch Service з багаторівневою архітектурою (hot/warm/cold), автоматичний tiered storage, ECS для мікросервісів. 15 ТБ даних, затримка < 1 секунди.
- **Вимірюваний Вплив та Результати**: Різке скорочення MTTR; оптимізація витрат завдяки тіерингу; усунення SPOF; покращення виявлення аномалій у реальному часі (шахрайство, інциденти).
- **Публічне Джерело**: [AWS Architecture Blog - Bajaj General Insurance OpenSearch](https://aws.amazon.com/blogs/architecture/how-bajaj-general-insurance-achieved-sub-second-log-search-with-amazon-opensearch-service/)

---

**💬 Питання для початку дискусії:** Оскільки автономні агенти (SWE agents) починають генерувати більше коду, ніж люди в деяких командах, як структурувати в BNP Paribas керування (governance), щоб гарантувати, що швидкість не досягається ціною технічного боргу та безпеки — і яку роль відіграє архітектор підприємства в цьому новому рівнянні «людина-машина»?
