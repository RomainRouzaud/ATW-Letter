# 🚀 **Teknoloji Gündemi S50: Otonom Ajanlar, Egemen Bulut ve Teknik Borç projektörlerin altında**

Bu hafta bir dönüm noktası: ajan tabanlı yapay zeka artık geliştiriciye yalnızca yardımcı olmuyor; CI/CD boru hatlarımızı, altyapı stratejilerimizi (bare-metal'den egemen buluta kadar) ve yönetişim yükümlülüklerimizi kökten dönüştürüyor. 24 saat kesintisiz düşünebilen modellerin duyurusu, yapay zeka kodlama araçlarını hedef alan tedarik zinciri olayları ve düzenleyici baskı (DORA, AB Yapay Zeka Yasası, MiCA) arasında, banka BT direktörlüğü benzeri görülmemiş bir hızlanmayla karşı karşıya. İşte stratejik analizimiz.

## 1. 🔄 BT'nin Rasyonalizasyonu ve Basitleştirilmesi

Rasyonalizasyon artık bir seçenek değil: ekonomik hayatta kalma koşulu haline geliyor. **Railway**, yalnızca 48 çalışanla, özel bare-metal raflarını kiralık bulut kapasitesiyle birleştirerek 5 milyon kullanıcıya hizmet verebildiğini gösteriyor; iş yüklerinin maliyete göre yerleşimini belirleyen akıllı bir orkestratör tarafından yönetiliyor ([makaleyi oku](https://newsletter.pragmaticengineer.com/p/building-a-bare-metal-cloud-provider)). Bu hibrit "FinOps native" yaklaşımı, kendi barındırma stratejilerimiz konusunda bizi doğrudan sorguluyor.

Gözlemlenebilirlik açısından, **Bajaj General Insurance**, 15 TB veri üzerinde log arama gecikmesini 40-60 saniyeden bir saniyenin altına düşürerek, tiered storage ile Amazon OpenSearch Service'e geçiş yaptı ve kritik bir SPOF'yi ortadan kaldırdı ([AWS Architecture Blog](https://aws.amazon.com/blogs/architecture/how-bajaj-general-insurance-achieved-sub-second-log-search-with-amazon-opensearch-service/)). **Capital One**, telemetri toplamayı görselleştirmeden ayırmak için OpenTelemetry ile standardizasyonu ilerletiyor ve dağıtık BT'nin tamamında vendor lock-in'den kaçınıyor ([Capital One Tech](https://medium.com/capital-one-tech/centralized-observability-with-opentelemetry-e2ac6ad5a998)).

AWS, **ELB for Envoy**'un GA olmasıyla service mesh mimarilerinin rasyonalizasyonunu kolaylaştırıyor: yönetilen patching, istemci VPC'sinde Nitro izolasyonu, xDS yapılandırmasını korurken ([InfoQ](https://www.infoq.com/news/2026/12/elb-envoy-generally-available/)). Son olarak, **GitHub**, Azure çoklu bölgeye geçişini detaylandırıyor (46 birincil MySQL veritabanı aktarıldı, >1000 düğümlü Kubernetes kümeleri) önceliğe göre load shedding stratejileri ve 4 dakika 40 saniyede DR tatbikatlarıyla ([GitHub Engineering](https://blog.github.com/news-insights/company-news/github-availability-report-november-2026/)).

## 2. 🏗️ Evrimsel Mimari & Yazılım Mühendisliği

**Simon Wardley**, Wardley Maps aracılığıyla, mimari stratejinin bileşenlerin evrimini haritalamaya (Genesis → Commodity) dayanması gerektiğini, nereye yatırım yapılacağına ve nerede commoditize edileceğine karar vermek için hatırlatıyor ([Better for Less](https://medium.com/wardleymaps/better-for-less-58fe8c0a3aaa), [A good enough map](https://blog.gardeviance.org/2024/02/a-good-enough-map.html)). Bu yaklaşım, LOT'lar aracılığıyla kitlesel dış kaynak kullanımının ve maliyetli değişiklik kontrolünün anti-kalıplarını kınıyor.

İş modellemesi için, **Domain-Driven Design** (Bounded Contexts, Ubiquitous Language), monolitik veya mikroservis mimarisinden bağımsız olarak, kodu karmaşık bankacılık iş kurallarıyla hizalamak için temel olmaya devam ediyor ([ByteByteGo](https://blog.bytebytego.com/p/domain-driven-design-ddd-demystified-182)). Dağıtık veri tutarlılığı konusunda, **ByteByteGo**, güçlü tutarlılık (hesap bakiyeleri) ile gevşek tutarlılık (analitik) arasında arabuluculuk yapmak için modellerin (eventual, causal, linearizability) eksiksiz bir haritalamasını öneriyor ([The Full Spectrum Of Data Consistency Models](https://blog.bytebytego.com/p/the-full-spectrum-of-data-consistency)).

**Capital One**, uzun süreli çalışan dağıtık hesaplama iş yükleri (Ray, Spark) için hücre tabanlı (cell-based) mimarisini, draining ve multi-AZ checkpointing ile detaylandırıyor ([Capital One Tech](https://medium.com/capital-one-tech/cell-architecture-for-distributed-compute-79ef14a94a33)). **Netflix**, çıkarımını Triton Inference Server ve Open Inference Protocol aracılığıyla dış kaynaklara aktarıyor, JVM'den ayrık bir mimaride yüzlerce model türünde (klasik ML'den LLM'ye) saniyede 1 milyon isteği işliyor ([Netflix Tech Blog](https://netflixtechblog.com/inference-in-netflixs-model-serving-from-classical-ml-to-llms-28ba6b9b08f1)). Son olarak, **Cloudflare**, P-256'da yapay zeka tarafından keşfedilen matematiksel kusurların ardından, TLS sertifikaları için Ocak 2027'ye kadar kuantum sonrası kriptografiye (PQC) acil geçişi öngörüyor ([Cloudflare Blog](https://blog.cloudflare.com/pq-your-domain/)).

## 3. 🧠 Veri & Agentic AI

Veri yönetişimi, üretken yapay zeka ile **IBM watsonx.data Intelligence**'da buluşuyor: DB2 meta verilerinin anlamsal zenginleştirilmesi ve hassas bankacılık verilerinin (risk pozisyonları, işlemler) izlenebilir ve uyumlu bir şekilde doğal dille sorgulanmasını sağlayan Text-to-SQL ([IBM Data & AI](https://medium.com/ibm-data-ai/ibm-watsonx-data-intelligence-metadata-enrichment-text-to-sql-bf03eef1451b)).

Dolandırıcılık ve AML tespiti için, **Neo4j GraphAware Hume 3.3**, kaynağa kadar izlenebilir yanıtlarla (Maestro Deep Read) Agentic GraphRAG'yi ve kodlama olmadan CSV'leri soruşturma grafiğine entegre etmek için "Bring Your Own Data" özelliğini tanıtıyor ([Neo4j Blog](https://neo4j.com/blog/news/graphaware-hume-3-3/)). **AWS Neptune**, AML ile KYC ayrımı için Tag-Based Access Control (TBAC) aracılığıyla çok takımlı grafikleri güvende tutuyor ([AWS Neptune Blog](https://aws.amazon.com/blogs/database/securing-multi-team-amazon-neptune-with-tag-based-access-control/)).

Egemenlik konusunda, **Microsoft Ignite 2026**, yapay zeka ajanlarını (dolandırıcılık, KYC, skorlama) yerel olarak çalıştırmak için gizli hesaplama (AMD SEV-SNP, Intel TDX, gelecek gizli GPU'lar) ile Azure Local üzerinde Azure Foundry Local'ı duyuruyor, veri yerleşimini ve DORA uyumluluğunu garanti ediyor ([Azure Blog](https://azure.microsoft.com/en-us/blog/from-sovereign-datacenters-to-the-factory-floor-azure-on-your-terms-at-microsoft-ignite-2026/)). **Meltwater**, milylarca belge için milisaniye altı gecikme ile Graviton4 üzerinde çok katmanlı Elasticsearch mimarisini (hot/warm/cold/vector) örneklendiriyor ([AWS Architecture Blog](https://aws.amazon.com/blogs/architecture/how-meltwater-boosted-elasticsearch-performance-with-aws-graviton4/)). **IBM Instana**, muhakemeyi izlemek ve anomalileri tespit etmek için Task Hierarchy ve Trajectory (ReAct: Thought/Action/Observation) aracılığıyla yapay zeka ajanlarının gözlemlenebilirliğini sunuyor ([IBM Cloud](https://medium.com/ibm-cloud/a-walkthrough-of-task-hierarchy-and-trajectory-in-instana-6d5ef8f92dd6)). Son olarak, **AWS AgentCore Memory**, büyük ölçekli ajanlar için (200 etkileşim, 5000 eşzamanlı oturum) öznitelik filtreleme ekliyor ([Off-by-none](https://offbynone.io/issues/371/)).

## 4. 💻 Geliştirici Ajanı & Artırılmış Geliştirici

Bu hafta, otonom yazılım ajanlarının (SWE agents) ölçeklenmesini doğruluyor. **OpenAI GPT-6.3 Astra**, karmaşık refactoring işlemlerinde 24 saat otonom çalışma sağlayan "persistent reasoning" modu ve görev başına maliyetin 10'a bölünmesiyle Terminal-Bench 4.1'de mükemmel performans sergiliyor ([Simon Willison](https://simonwillison.net/2026/Dec/11/gpt-63-astra/)). **JetBrains**, Claude Code/Codex'te semantik kod araması için bir RAG pipeline entegrasyonunu, talimat dosyalarıyla (CLAUDE.md), prefetch hook'larıyla ve gerçek kazanımları ölçmek için offline benchmark'larla detaylandırıyor ([JetBrains AI](https://blog.jetbrains.com/ai/2026/12/building-a-rag-pipeline-for-semantic-code-search-a-developer-diary-and-field-notes-2/)). **Mellum2.1 Instruct** modeli (MoE 12B/2.5B), basit ajan görevleri için 1,8 kat daha hızlı yanıtlar sunuyor, yerel çıkarım için ideal ([JetBrains AI](https://blog.jetbrains.com/ai/2026/11/mellum2-1-instruct-is-out-bringing-faster-answers-for-coding-agents/)).

CI/CD pipeline'larının uyum sağlaması gerekiyor: **Stripe**, "Minions" ajanlarıyla haftada 50.000 build ile 1000'den fazla birleştirilmiş PR üretiyor, kısa feedback döngüleri, content-based caching ve pipeline'lar için DAG'ler gerektiriyor ([Refactoring.fm](https://refactoring.fm/p/how-ai-is-changing-cicd)). **Anthropic**, PR hacmi her 45 günde bir ikiye katlanırken inceleme kalitesinin nasıl korunacağını açıklıyor: insan incelemesi gerektiren değişikliklerin otomatik ayrıştırılması, revert'lerin üçte ikiye düşürülmesi, teslim edilen değişikliklerin 7 kat artması ([Claude Blog](https://claude.dev/blog/our-prs-doubled-every-45-days/)). Ayrıca kurumsal Claude Code dağıtımını güvence altına almak için "agent harnesses" anti-pattern'lerine karşı uyarıyorlar ([Claude Blog](https://claude.dev/blog/unhobbling-agent-harnesses/)).

**Mozilla**, 3 haftada Firefox'ta 146 hata bulmak için GPT-6 Cyber kullandı, düzeltmelerin insan doğrulamasıyla (human-in-the-loop) ([OpenAI](https://openai.com/business/customer-stories/mozilla-firefox-security)). **Addy Osmani**, "agentic skill decay" konusunda uyarıyor: kasıtlı öğrenme olmadan, geliştiriciler yapay zekaya çok fazla delege ederek uzmanlıklarını kaybediyor, BT'nin sürdürülebilirliğini zayıflatıyor ([Addy Osmani](https://addyosmani.com/blog/agentic-skill-decay/)). Brownfield konusunda, eski bankacılık kod tabanlarında teknik borcu artırmadan ajanları dağıtma stratejilerini detaylandırıyor ([Addy Osmani](https://addyosmani.com/blog/brownfield-agentic-engineering/)).

Tedarik zinciri güvenliği kritiktir: Mayıs 2026 **GitHub** olayı (kötü amaçlı Nx Console VS Code uzantısı bir OAuth token'ı çalıyor ve 4300 depoyu kopyalıyor), DevSecOps ortamlarında kimlik bilgilerinin rotasyonu ve erişim yönetişiminin önemini vurguluyor ([GitHub Blog](https://blog.github.com/security/update-on-the-may-2026-github-security-incident/)). **Sourcegraph**, ASP.NET'i hedef alan CVE-2026-142748 (NemesIIS)'e karşı savunmasız uygulamaları hızla tespit etmek için yapay zeka sorguları öneriyor ([Sourcegraph](https://sourcegraph.com/blog/dotnet-framework-aspnet-cve-2026-142748-find-affected-apps)).

Değerlendirme konusunda, **Qodo**, yapay zeka kod incelemelerindeki yanlış negatiflerin ölçümünü ve GitHub ReviewBench aracılığıyla sinyal/gürültü dengesini sorguluyor ([Qodo](https://www.qodo.ai/blog/how-much-should-a-code-reviewer-say-qodo-on-githubs-reviewbench/)). **Martin Fowler**, yüksek teknik borcun (CodeScene skoru 2.8'e karşı 9.7) yapay zeka ajanlarıyla inceleme maliyetini %22'den %35'e çıkardığını, "Complex Method" ve "Complex Conditional"ın en maliyetli olduğunu bildiriyor ([Martin Fowler](https://martinfowler.com/fragments/2026-11-20.html)). **Cursor** (60M$ fon toplama, Supermaven entegrasyonu), üretilen kodun yönetişimini ve vendor risk sorgulayarak ajan tabanlı IDE pazarını konsolide ediyor ([Cursor](https://cursor.com/blog/supermaven), [Cursor](https://cursor.com/blog/series-a)). Son olarak, **Cloudflare**, GPU verimini ve bellek güvenliğini optimize eden Rust tabanlı çıkarım motoru Infire'ı açık kaynak yapıyor, Kimi K2.5 ve "Agent Swarm"ı destekliyor ([Cloudflare](https://blog.cloudflare.com/open-sourcing-infire/)).

## 5. 🏦 IA & Métiers Bancaires : Retail, Asset Management, CIB & Digital Assets

### Retail Banking (Bireysel Bankacılık)
Büyük ölçekli **entity resolution** (blocking, matching, clustering), güvenilir müşteri référentielleri (Customer 360) oluşturmayı ve birden fazla açıklamanın arkasındaki gerçek varlıkları belirleyerek KYC/AML uyumunu sağlamayı mümkün kılar ([The Morning Paper](https://blog.acolyer.org/2020/12/14/entity-resolution/)). Gerçek zamanlı işlem dolandırıcılığı tespiti; graph mimarilerine (Neptune/Neo4j) ve Netflix’teki gibi 1M RPS’lik çıkarım modellerine dayanır ([Netflix Tech Blog](https://netflixtechblog.com/inference-in-netflixs-model-serving-from-classical-ml-to-llms-28ba6b9b08f1)). Gerçek zamanlı kredi skorlaması; hassas verileri confidential computing ile on-premise işlemek için egemen altyapılardan (Azure Foundry Local) yararlanır ([Azure Blog](https://azure.microsoft.com/en-us/blog/from-sovereign-datacenters-to-the-factory-floor-azure-on-your-terms-at-microsoft-ignite-2026/)).

### Asset Management (Varlık Yönetimi)
Agentic GraphRAG (Neo4j Hume 3.3), yapılandırılmamış belgeleri (finansal raporlar, earnings calls) izlenebilir yanıtlarla sorgulamayı mümkün kılar; otomatik sentez ve piyasa duyarlılığı analizi için kritiktir ([Neo4j Blog](https://neo4j.com/blog/news/graphaware-hume-3-3/)). Yönetişimli Text-to-SQL (IBM watsonx), yapılandırılmış verilere (portföyler, riskler) doğal dille erişimi demokratikleştirir; ESG uyumu ve düzenleyici raporlama için tam denetlenebilirlik sağlar ([IBM Data & AI](https://medium.com/ibm-data-ai/ibm-watsonx-data-intelligence-metadata-enrichment-text-to-sql-bf03eef1451b)).

### Corporate & Investment Banking (CIB / Kurumsal ve Yatırım Bankacılığı)
Martin Fowler’in de belirttiği gibi, karmaşık sözleşmelerin (term sheets, prospectus, 100 sayfalık CGU) IA ile çıkarımı ve denetimi, due diligence sürelerini büyük ölçüde kısaltır ([Martin Fowler](https://martinfowler.com/fragments/2026-11-20.html)). Gerçek zamanlı risk modellemesi ve türev fiyatlaması; ayrıştırılmış çıkarım mimarilerine (Triton) ve gerçek zamanlı veri pipeline’larına dayanır ([Netflix Tech Blog](https://netflixtechblog.com/inference-in-netflixs-model-serving-from-classical-ml-to-llms-28ba6b9b08f1)). Piyasa gözetimi ve piyasa suistimali tespiti; varlıklar arasındaki ilişkileri izlemek için veri graph’larını (Neptune TBAC) kullanır ([AWS Neptune Blog](https://aws.amazon.com/blogs/database/securing-multi-team-amazon-neptune-with-tag-based-access-control/)).

### Digital Assets & Crypto
**Bruce Schneier**, 3 yılda 89M$ USDT’yi saptıran “address poisoning” (benzer adresler) dolandırıcılığını anlatarak; proaktif on-chain izleme ile kurumsal custody için titiz adres doğrulamanın önemini vurgular ([Bruce Schneier](https://www.schneier.com/blog/archives/2026/12/stealing-cryptocurrency-using-look-alike-addresses.html)). MiCA uyumu ve Travel Rule; otomatik raporlama ve on-chain anomali tespiti altyapıları ile DeFi likidite riski yönetimi için deterministik garde-foular gerektirir.

## 📊 Haftanın Teknik İnfografiği

![IBM watsonx.data Intelligence : Architecture Text-to-SQL avec enrichissement sémantique des métadonnées](https://cdn-images-1.medium.com/max/1024/1*oLp0hUImLEn__rp5nDmLmA.png)

**Büyük bir banka grubu için analiz:**
Bu mimari, uyumluluk gereksinimlerimiz açısından kritik olan **Semantic Layer + yönetilen Text-to-SQL** desenini göstermektedir. Şu katmanları ayırt ediyoruz:
- **Veri alım katmanı** : güvenli konektörler aracılığıyla DB2 kaynaklarına (core banking, risk, işlemler) bağlantı.
- **Anlamsal zenginleştirme** : meta veriler üzerinde iş terimleri, açıklamalar ve kalite skorlarının uygulanması (Metadata Enrichment), IT ve iş birimleri arasında paylaşılan bir iş "sözlüğü" oluşturur.
- **Text-to-SQL motoru** : doğal dilin optimize edilmiş SQL sorgularına çevrilmesi, yönetişim katmanıyla birlikte (audit logs, yetkilere göre hassas verilerin maskelenmesi).
- **FastAPI API'si** : servisin AI ajanlarına veya iş arayüzlerine (KYC chatbot, risk copilotu) güvenli şekilde sunumu.

**Operasyonel zorluklar:** Bu mimari, karmaşık teknik şemaları doğrudan açığa çıkarmadan hassas bankacılık verilerimiz üzerinde güvenilir AI ajanları dağıtmamıza olanak tanır. Yönetişim tasarım aşamasından itibaren entegre edilmiştir (GDPR, sorguların denetlenebilirliği). IBM Cloud üzerinde ölçeklendirme için, büyük hacimlerde meta veri zenginleştirmesinin gecikmesine ve anlamsal embedding'lerin önbelleğe alınmasına dikkat etmek gerekecektir.

*Kaynak: [IBM Data & AI - watsonx.data Intelligence](https://medium.com/ibm-data-ai/ibm-watsonx-data-intelligence-metadata-enrichment-text-to-sql-bf03eef1451b)*

## 🗺️ Haftanın Stratejik Haritası (Wardley Map)

![Wardley Map - Exemple pédagogique du salon de thé par Simon Wardley](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgdDK7_kvC0fkbYJNouIDIUHo0yfvBugq5bKMmUxavEs3YKYzMNHZok1ibhTtU4jGlaRGeElExA0dVfmajAKTQHNdZJFaQbzx3RgYnMX3z2I0q9KX5ITL5ViB6f6LoXYv2aCslodOxxKJXmZdq0EeL6TBFMWUO-frYqS-M3UDfMe5JgLiodljA1Rg/w400-h145/map04.png)

**Wardley metodolojisine göre stratejik analiz:**
Bu harita, dikey değer zincirini (üstte "çay içme" kullanıcı ihtiyacından alttaki altyapı bileşenlerine kadar) ve yatay evrim eksenini (soldaki Genesis'ten sağdaki Commodity'ye) göstermektedir.

- **Değer zinciri**: İş ihtiyacının bileşenlere (su, su ısıtıcısı, fincan, çay) ve temel kamu hizmetlerine (elektrik, akan su) nasıl ayrıştığını görürüz.
- **Evrim**: Soldaki bileşenler (Genesis/Özel yapım) farklılaşabileceğimiz yerlerdir (örn: belirli bir çay için özel su ısıtıcısı), sağdakiler (Commodity) ise standartlaştırılması gerekenlerdir (örn: elektrik, su).
- **Bankacılık uygulaması**: Bilgi sistemimizde, LLM çıkarımı hızla commoditizasyona doğru evrilirken (açık kaynak modeller, standartlaştırılmış API'ler), iş anlamsal katmanı (bankacılık ontolojileri, uyumluluk kuralları) "Özel yapım" olarak kalmakta ve farklılaşmamızı oluşturmaktadır. Wardley Haritaları nereye yatırım yapacağımıza (genesis/özel bileşenler) ve nereden satın alacağımıza (commodity cloud, ELB Envoy veya OpenSearch gibi yönetilen hizmetler) karar vermemize yardımcı olur.

*Kaynak: [Simon Wardley - A good enough map](https://blog.gardeviance.org/2024/02/a-good-enough-map.html)*

## 🚀 3 Ay İçinde Başlatılacak Pilot Projeler

### Proje 1: Legacy Kod Tabanında (Brownfield) Güvenli Geliştirici Ajanı
- **Amaç** : Bir SWE ajanının (Claude Code/Codex) kritik bir legacy modülü (örn: kredi risk hesaplama) kalite ve güvenliği düşürmeden refactor edebildiğini, güçlendirilmiş insan yönetişimiyle doğrulamak.
- **Ekip Kapsamı** : 10 kişi — 3 kıdemli backend geliştirici, 2 frontend geliştirici, 1 BT mimarı, 1 CISO, 1 risk iş PO'su, 1 veri mühendisi, 1 DevOps.
- **Süre ve Kilometre Taşları** :
  - **M1** : Güvenli ajan harness'ının kurulması (Anthropic anti-pattern'leri), repo üzerinde RAG semantic code search entegrasyonu, koruma önlemlerinin tanımlanması (regresyon testleri, AI + insan incelemesi).
  - **M2** : İzole bir modül üzerinde ilk refactoring sprint'i, "code health" (CodeScene) ölçümü önce/sonra, prompt'ların ayarlanması (CLAUDE.md).
  - **M3** : İkinci bir modüle genişletme, üretilen teknik borcun değerlendirilmesi, uyumluluk raporu (AI kodunun denetlenebilirliği).
- **Başarı Kriterleri** : Hedef modülde geliştirme süresinde %30 azalma ; revert oranı < %2 ; CodeScene skoru korunmuş veya iyileştirilmiş ; PR'ların %100'ü insan + AI tarafından incelenmiş.
- **Riskler** : Agentic skill decay (geliştiricilerin yetkinlik kaybı) → sistematik incelemeler ve haftalık retrospektiflerle azaltma ; Hassas kodun modele sızması → yerel çıkarım (Mellum2.1) veya egemen ortam (Azure Foundry Local) ile azaltma.

### Proje 2: Uygulama Varlıkları Üzerinde Semantic Code Search RAG
- **Amaç** : Yeni geliştiricilerin ve ajanların legacy kodu anlamasını hızlandırmak için monolitik uygulama üzerinde anlamsal arama motoru (JetBrains Air Context tipi) dağıtmak.
- **Ekip Kapsamı** : 8 kişi — 2 backend geliştirici, 1 veri mühendisi (vector DB), 1 mimar, 1 PO, 2 iş "elçi" geliştirici, 1 güvenlik uzmanı.
- **Süre ve Kilometre Taşları** :
  - **M1** : Bir iş alanının (örn: ödemeler) vektör indekslemesi (Merkle-tree Git-aware), prefetch hook'larının kurulması.
  - **M2** : IDE'ye (VS Code/Cursor) entegrasyon, ajan talimatları (AGENTS.md), çevrimdışı benchmark'lar (tur sayısı, gecikme, maliyet).
  - **M3** : 3 ek alana genişletme, verimlilik kazancının ölçümü (bir fonksiyon arama süresi).
- **Başarı Kriterleri** : Kodda bilgi arama süresinde %40 azalma ; kapsam içindeki geliştiricilerin %70'inden fazla benimseme oranı ; 0 veri sızıntısı olayı.
- **Riskler** : Ajanın kod üzerinde halüsinasyonları → kaynakların sistematik doğrulanması (dosya/satır alıntıları) ile azaltma ; İndeksleme maliyeti → artımlı indeksleme ile azaltma.

### Proje 3: AML Uyumluluk Soruşturması için GraphRAG
- **Amaç** : Regülasyonel olarak izlenebilir ve savunulabilir yanıtlarla dolandırıcılık/AML soruşturmalarını hızlandırmak için Agentic GraphRAG'ı (Neo4j Hume veya Neptune) doğrulamak.
- **Ekip Kapsamı** : 10 kişi — 2 veri mühendisi (graph DB), 2 AML uyumluluk analisti, 1 veri mimarı, 1 uyumluluk CISO'su, 1 hukuki PO, 2 geliştirici, 1 dolandırıcılık uzmanı.
- **Süre ve Kilometre Taşları** :
  - **M1** : Anonimleştirilmiş veri örneği üzerinde grafiğin modellenmesi (varlıklar, işlemler, ilişkiler), TBAC (tag-based access control) kurulması.
  - **M2** : "Bring Your Own Data" ile GraphRAG ajanının dağıtımı (hızlı CSV entegrasyonu), yanıtların izlenebilirlik testleri (kaynağa kadar).
  - **M3** : Gerçek soruşturma vakası (sentetik veriler), manuel süreçle karşılaştırmalı soruşturma süresi ölçümü, açıklanabilirliğin hukuki doğrulaması.
- **Başarı Kriterleri** : AML soruşturma süresinde %50 azalma ; yanıtların %100'ü kaynak verilere kadar izlenebilir ; iç uyumluluk tarafından doğrulanan uyumluluk (DORA, denetlenebilirlik).
- **Riskler** : Grafikteki verilerde önyargı → algoritmaların düzenli denetimi ile azaltma ; Hassas veri maruziyeti → dinlenme anında şifreleme ve katı TBAC ile azaltma.

### Proje 4: AI İş Yükleri için Hibrit Bare-Metal/Cloud FinOps
- **Amaç** : Üretilen token başına maliyeti optimize etmek için AI çıkarım iş yüklerimiz için Railway modelini (sahip rack'ler + kiralık cloud) değerlendirmek.
- **Ekip Kapsamı** : 8 kişi — 2 altyapı mimarı, 1 FinOps, 1 veri bilimci (ML), 1 CISO, 1 BT satın alma sorumlusu, 2 DevOps, 1 platform PO.
- **Süre ve Kilometre Taşları** :
  - **M1** : Mevcut çıkarım maliyetlerinin denetimi (public cloud), modellerimiz (GPU) için bare-metal vs cloud TCO hesaplaması.
  - **M2** : İş yükü yerleşim orkestratörünün kurulması (maliyet/gecikme karar kuralları), kritik olmayan bir model üzerinde test.
  - **M3** : Kritik bir modele (geliştirici asistanı) genişletme, gerçekleştirilen tasarrufların ve gecikmenin ölçümü.
- **Başarı Kriterleri** : Test edilen kapsamda çıkarım maliyetinde %30-40 azalma ; gecikme < 200ms korunmuş ; kullanılabilirlik > %99.9.
- **Riskler** : Hibritin operasyonel karmaşıklığı → orkestrasyon otomasyonu ile azaltma ; Bare-metal'in yetersiz kullanımı riski → öngörülebilir iş yükleri (batch) bare-metal üzerinde, ani yüklenme (burst) cloud üzerinde ile azaltma.

## 🏢 Ölçeklendirilmiş Gerçek Projeler

### Railway : 48 kişiyle ölçekte Bare-Metal Bulut
- **Kategori** : BT'nin Rasyonalizasyonu ve Basitleştirilmesi
- **Bağlam ve Başlangıç Engeli** : Saf genel bulutun üstel maliyetleri olmadan 5 milyon kullanıcıya yüksek performanslı ve ekonomik bir PaaS sağlamak.
- **Mimari ve Dağıtım** : Hibrit altyapı (kiralık bulut kapasitesiyle tamamlanan özel bare-metal raflar), maliyet ve gecikmeye göre workloads yerleşimini kararlaştıran özel orkestratör. 48 kişilik yalın bir ekip.
- **Sayısal Etki ve Sonuçlar** : Saf buluta kıyasla altyapı maliyeti birkaç kat azaltıldı; azaltılmış bir ekiple 5M kullanıcıya hizmet verme kapasitesi; öngörülebilir workloads için bare-metal'in hâlâ alakalı olduğunun kanıtı.
- **Genel Kaynak** : [The Pragmatic Engineer - Building a bare-metal cloud provider with 48 people](https://newsletter.pragmaticengineer.com/p/building-a-bare-metal-cloud-provider)

### Netflix : 1M RPS'de Birleşik Çıkarım Platformu
- **Kategori** : Ölçeklenebilir Mimari ve Yazılım Mühendisliği
- **Bağlam ve Başlangıç Engeli** : JVM'ye entegre çalıştırmadan, klasik ML, deep learning ve LLM'leri çok büyük ölçekte destekleyen harici bir çıkarım hizmetine geçiş.
- **Mimari ve Dağıtım** : Triton Inference Server + Open Inference Protocol, ayrıştırılmış out-of-process mimarisi, eksiksiz iş akışı (bağlam toplama, features kodlama, çıkarım, son işlem). ~saniyede 1 milyon istek, yüzlerce model türü.
- **Sayısal Etki ve Sonuçlar** : Gerçek zaman için optimize edilmiş gecikme (içerik sıralama, dolandırıcılık tespiti); doğrusal ölçeklenebilirlik; sürümlendirilmiş modellerin yönetişimi (tek artefakt).
- **Genel Kaynak** : [Netflix Tech Blog - Inference in Netflix's Model Serving](https://netflixtechblog.com/inference-in-netflixs-model-serving-from-classical-ml-to-llms-28ba6b9b08f1)

### Neo4j GraphAware Hume 3.3 : Finansal uyumluluk için Agentic GraphRAG
- **Kategori** : Veri ve Agentic AI
- **Bağlam ve Başlangıç Engeli** : AML/dolandırıcılık analistlerinin yapılandırılmamış verileri ve karmaşık grafikleri, izlenebilir ve düzenleyici açıdan savunulabilir yanıtlarla sorgulamasına izin vermek.
- **Mimari ve Dağıtım** : Maestro Deep Read (Agentic GraphRAG), "Bring Your Own Data" özelliği (kodsuz görsel CSV entegrasyonu), soruşturma iş akışları için 13 mimari şeması. Üretimde dağıtılmış GraphAware Financial Crime Intelligence çözümü.
- **Sayısal Etki ve Sonuçlar** : Finansal soruşturmaların hızlandırılması; kaynağa kadar %100 izlenebilir yanıtlar (düzenleyiciler tarafından talep edilen açıklanabilirlik); veri analizinin demokratizasyonu (veri mühendislerini beklemeden özerk analistler).
- **Genel Kaynak** : [Neo4j Developer Blog - GraphAware Hume 3.3](https://neo4j.com/blog/news/graphaware-hume-3-3/)

### Anthropic : Ölçekte AI Kod İncelemesi (PR'lar her 45 günde bir ikiye katlanıyor)
- **Kategori** : Geliştirici Ajanı ve Artırılmış Geliştirici
- **Bağlam ve Başlangıç Engeli** : Katı uyumluluk gereksinimleriyle birlikte, Claude Code sayesinde Pull Request hacmi her 45 günde bir ikiye katlanırken kodun kalitesini ve güvenliğini korumak.
- **Mimari ve Dağıtım** : İnsan incelemesi gerektiren değişikliklerin akıllı sıralanması otomasyonu, kod üretimi için SWE ajanları, sistematik human-in-the-loop. Kurumsal ölçekte dağıtım (binlerce geliştirici).
- **Sayısal Etki ve Sonuçlar** : Geri almaların üçte iki oranında azaltılması (-%66); teslim edilen değişiklik sayısının 7 kat artması; AI tarafından üretilen kod hacminin patlamasına rağmen kalitenin korunması.
- **Genel Kaynak** : [Claude Developer Blog - Our PRs doubled every 45 days](https://claude.dev/blog/our-prs-doubled-every-45-days/)

### Bajaj General Insurance : 15 TB log üzerinde saniye altı Gözlemlenebilirlik
- **Kategori** : AI ve Bankacılık İşleri (sigorta/finans) - Gözlemlenebilirlik
- **Bağlam ve Başlangıç Engeli** : Kendi kendine yönetilen PostgreSQL/Redis üzerinde log araması için 40-60 saniyelik gecikme, özel korelasyon API'sinde SPOF, olaylar sırasında yüksek MTTR.
- **Mimari ve Dağıtım** : Çok katmanlı mimari (hot/warm/cold) ile Amazon OpenSearch Service'e geçiş, otomatik tiered storage, mikroservisler için ECS. 15 TB veri, < 1 saniye gecikme.
- **Sayısal Etki ve Sonuçlar** : MTTR'nin dramatik şekilde azaltılması; tiering yoluyla maliyet optimizasyonu; SPOF'un ortadan kaldırılması; gerçek zamanlı anomali tespitinin iyileştirilmesi (dolandırıcılık, olaylar).
- **Genel Kaynak** : [AWS Architecture Blog - Bajaj General Insurance OpenSearch](https://aws.amazon.com/blogs/architecture/how-bajaj-general-insurance-achieved-sub-second-log-search-with-amazon-opensearch-service/)

---

**💬 Tartışmayı başlatmak için soru :** Otonom ajanlar (SWE ajanları) bazı ekiplerde insanlardan daha fazla kod üretmeye başlarken, BNP Paribas'ta teknik borcun ve güvenliğin hızdan ödün verilmeden nasıl korunacağını garanti altına almak için yönetişim nasıl yapılandırılmalı — ve kurumsal mimar bu yeni "insan-makine" denkleminde hangi rolü oynuyor?
