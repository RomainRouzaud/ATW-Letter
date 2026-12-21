# 🚀 Kurumsal Mimari #42: Efsaneden Pragmatik Olana – AI Çağında Maliyetleri, Orkestrasyonu ve Dayanıklılığı Yeniden Düşünmek

Değerli meslektaşlarım ve ağdaki meslektaşlarım, bu hafta, generatif AI pilotlarının naif coşkusundan keskin bir kopuşu işaret ediyor. Endüstri, karlılığın (FinOps AI), bağlam egemenliğinin ve aktif dayanıklılığın kritik bir olgunluk aşamasına giriyor. Cloudflare'daki ağ belleği yönetiminden çoklu ajan mimarilerine kadar net sinyaller ortaya çıkıyor ve verimlilik kazançlarının artık LLM'leri çevreleyen titiz kurumsal mühendislikten geleceğini gösteriyor.

## 1. 🔄 BT Sisteminin Rasyonelleştirilmesi ve Basitleştirilmesi

Yarının Bulut'un gerçek bütçe kısıtlaması, artık yalnızca VM hesaplama saatleriyle değil, **token başına maliyet** ve altyapı bellek ayak izi ile ölçülecek.

- **"Ücretsiz kod" yanılgısı ve FinOps tuzağı**: AI, ilk kod sürümünün maliyetini düşürdü, ancak [GitHub Engineering](https://github.blog/engineering/the-cost-of-saying-yes-has-changed/) belirtildiği gibi, gerçek yönetim artık toplam sahip olma maliyetine (TCO: güvenlik, uyumluluk, bakım) dayanıyor. Aynı zamanda, [Schneider Electric](https://blog.se.com/datacenter/2026/09/08/cost-per-token-ai-data-centers/) ve [Microsoft Azure](https://azure.microsoft.com/en-us/blog/the-economics-of-agent-optimization-from-pilots-to-measurable-returns/) **Cost Per Token**’ı modern mimarilerin ana metrikleri olarak konumlandırıyor. GitHub, FinOps paradoksunu gösteriyor: bir ajansa iletilen token’ları aşırı kontrollü bir şekilde azaltmak, ajanın bağlamını geri almak için çoklu istekler yapması gerekiyorsa daha maliyetli olabilir.
- **Algoritmik verimliliğin gücü**: Bulut altyapılarımızı rasyonelleştirmek ve genel maliyeti düşürmek için düşük seviyeli optimizasyon hâlâ son derece etkili. [Cloudflare](https://blog.cloudflare.com/saving-100-tb-of-ram-with-math/), Rust ile yeniden yazım ve tutarlı karma algoritmalarının gözden geçirilmesinin, küresel ölçekte **100 TB RAM** tasarruf etmesini sağladığını açıklıyor. [Netflix](https://netflixtechblog.medium.com/netflix-stratum-media-processing-automated-container-right-sizing-ddf9aa68a801) ise, üretimdeki konteyner boyutlarını otomatik olarak ayarlamak ve geliştirme ekiplerinin önleyici boyutlandırma sorununu çözmek için *Stratum Resource Tuner* aracını detaylandırıyor.
- **Yönetim paradigma değişimi**: [Gregor Hohpe (Architect Elevator)](https://architectelevator.com/transformation/digital-grass-greener/) bize, geleneksel kontrollerin ve yönetimin bulut ve dijital ortamlara uygulanmasının temel bir hata olduğunu hatırlatıyor: dijital dünya, fiziksel kısıtlamaları ve maliyet yapılarını paylaşmıyor. Bu dönüşümü yönetmek için mimar, teknik gerçekleri stratejik anlatımla birleştirmek zorunda ([Logos × Pathos](https://architectelevator.com/architecture/left-right-brain/)). Son olarak, [Martin Fowler](https://martinfowler.com/bliki/SensibleDefault.html) katı "en iyi uygulamalar" yerine **Sensible Defaults** (akıllıca varsayılan seçimler) benimsemeyi önererek, ürün ekiplerine sorumluluk veriyor.

## 2. 🏗️ Ölçeklenebilir Mimari & Yazılım Mühendisliği

Kod üreten araçlar dizinlerimizi doldurdukça, yazılım mühendisliğinin darboğazı kod yazmaktan **kod incelemesine ve güvenliğine** kaydı.

- **Aktif Dayanıklılık ve "Slide Architecture"ın Sonlandırılması**: Microsoft Azure’ın [tavizsiz bir yazısında](https://azure.microsoft.com/en-us/blog/your-architecture-diagram-is-not-your-resilience/), teorik bir mimari şemanın, SI’nın gerçek arızalara veya AI bağımlılık sapmalarına karşı dayanıklılığını hiçbir şekilde garanti etmediği vurgulanıyor. Yüksek kullanılabilirlik açısından, [AWS Architecture Blog](https://aws.amazon.com/blogs/architecture/building-multi-Region-resiliency-for-AWS-CloudFormation-custom-resource-deployment/) çok bölgeli izolasyon kalıpları ve dağılmış kilitler sunarken, [Cloudflare](https://blog.cloudflare.com/post-quantum-dnssec-1111/) kriptografik riskleri öngörerek, büyük ölçekte post-kuantum DNSSEC (ML-DSA-44) doğrulaması test ediyor.
- **Entegrasyon Protokollerinin Standartlaştırılması**: [AI Gateway (InfoQ)](https://www.infoq.com/articles/evolutionary-architecture-pattern/) gibi AI arayüzlerinin ortaya çıkışı, koruma mekanizmaları, semantik yönlendirme ve uyumluluğu uygulamak için ideal mimari dikiş olarak öne çıkıyor – uygulamaları etkilemeden. Aynı zamanda, [Model Context Protocol (MCP)](https://aws.amazon.com/blogs/architecture/mcp-went-stateless-is-your-aws-mcp-server-deployment-well-architected/) protokolünün %100 **Stateless** moduna geçişi, bulut altyapılarında ajanların yatay yönlendirmesini kökten basitleştiriyor.

## 3. 🧠 Veri & Ajan Tabanlı AI

Otonom ajan mimarilerinin başarısı, artık modellerin dikkat yönetimine ve altta yatan verilerin yapılandırılmasına sıkı sıkıya bağlı.

- **Orkestrasyon Vergisi (The Orchestrator's Tax)**: [Martin Fowler](https://martinfowler.com/articles/orchestrator-tax.html), AI ajan sistemlerindeki orkestrasyon maliyetini analiz ediyor. Alt ajanların gerçek değeri, sadece paralel yürütme değil, ana modelin **bağlam penceresini (context window)** koruması. Gürültüyü azaltmak, dikkati korur ve akıl yürütme bozulmasını önler. [Gergely Orosz (Pragmatic Engineer)](https://newsletter.pragmaticengineer.com/p/openai-software-factory), OpenAI’de performans düşüşlerini (*Perf Factory*) kendiliğinden düzeltebilen otonom ajan fabrikalarıyla bu kavramı örnekliyor.
- **Ajanlar için Veri Altyapıları: Vektörel RAG’ın Ötesinde**: Veri siloları, otonom ajanların başarıya ulaşmasının birinci engeli ([Martin Fowler](https://martinfowler.com/articles/making-data-ready-for-agentic-ai.html)). Karmaşık problemleri çözmek için endüstri, **GraphRAG** ([Neo4j](https://neo4j.com/blog/agentic-ai/contextual-retrieval/)) ve grafik görselleştirmeye ([AWS Neptune & Linkurious](https://aws.amazon.com/blogs/architecture/intuitive-risk-investigation-with-amazon-neptune-and-linkurious-enterprise/)) yöneliyor.
- **Ölçekte Güven ve Hizalama**: [Netflix Tech Blog](https://netflixtechblog.medium.com/the-lifecycle-of-llm-as-a-judge-building-aligning-and-monitoring-at-scale-c95bd8283508), *LLM-as-a-Judge* değerlendirme hattını detaylandırıyor; model yargıçlarının sapmasını önlemek için sistematik olarak insan gözetimini (Human-in-the-Loop) entegre ediyor.

## 4. 💻 Ajan Geliştirici & Geliştirici Augmentasyonu

AI asistanlarının kitlesel benimsenmesi, kod incelemesi üzerinde eşsiz bir bilişsel yük oluşturuyor.

- **Kod İncelemesinin Darboğazı**: AI asistanlarının kitlesel benimsenmesi, kod incelemesi üzerinde eşsiz bir bilişsel yük oluşturuyor ([Pragmatic Engineer](https://blog.pragmaticengineer.com/the-pulse-new-trend-concern-about-massive-increase-in-code-review-load/)). [GitHub Engineering](https://github.blog/ai-and-ml/github-copilot/better-tools-made-copilot-code-review-worse-heres-how-we-actually-improved-it/), okul örneği bir vaka sunuyor: bir kod inceleme ajanına SI’ye çok geniş erişim vermek, gürültü birikimi nedeniyle geri bildirimlerin alakasını düşürüyor. Ajanı sıkı *diff* odaklı hale getirmek, maliyetleri %20 azaltırken geri bildirim kalitesini artırdı.

## 5. 🏦 YZ & Bankacılık Meslekleri

Yüksek düzeyde düzenlenmiş bir sektörde, otonom ajanların dağıtımı, deterministik garantiler ve sıkı yönetişim gerektirir.

- **Deterministik finansal hesaplamalar**: [Capital One Tech](https://medium.com/capital-one-tech/beyond-the-hallucination-why-ai-needs-deterministic-math-aa9c448479ab), LLM'lerin KYC, kara para aklama ile mücadele gibi kesin finansal hesaplamaları (hallüsinasyon riski olmadan) gerçekleştirebilmesi için **deterministik wrapper'larla** birleştirilmesi gerektiğini kanıtlıyor.
- **Düzenlenmiş ortamlarda kademeli özerklik**: Bir bankada ajanları üretime nasıl dağıtabilirsiniz? [AWS, Kademeli Özerklik (Graduated Autonomy) kavramını](https://aws.amazon.com/blogs/architecture/closing-the-ai-agent-trust-gap-with-graduated-autonomy/) öneriyor: Ajanın yetkileri, ölçülen güvenilirlik düzeyine göre dinamik olarak kazanıp kaybettiği, düzenleyici uyumluluk için kritik bir çerçeve.

## 🏢 Ölçeklenebilir Gerçek Projeler

- **OpenAI — Perf Factory**: Performans düşüşlerini kendi kendine tespit edip düzeltebilen otonom ajan fabrikaları ([Pragmatic Engineer](https://newsletter.pragmaticengineer.com/p/openai-software-factory)).
- **Netflix — Stratum & LLM-as-a-Judge**: Üretimdeki konteynerlerin otomatik ayarlanması ve insan denetimli model değerlendirme hattı ([Stratum](https://netflixtechblog.medium.com/netflix-stratum-media-processing-automated-container-right-sizing-ddf9aa68a801), [LLM-as-a-Judge](https://netflixtechblog.medium.com/the-lifecycle-of-llm-as-a-judge-building-aligning-and-monitoring-at-scale-c95bd8283508)).
- **Cloudflare — Bellek optimizasyonu ve post-kuantum kriptografi**: Rust ve tutarlı hashleme ile 100 TB RAM tasarrufu ([blog](https://blog.cloudflare.com/saving-100-tb-of-ram-with-math/)), post-kuantum DNSSEC testleri ([blog](https://blog.cloudflare.com/post-quantum-dnssec-1111/)).
- **GitHub — Geliştirilmiş kod incelemesi**: Copilot Code Review'un, sıkı diff odaklanmasıyla %20 maliyet düşürülerek iyileştirilmesi ([blog](https://github.blog/ai-and-ml/github-copilot/better-tools-made-copilot-code-review-worse-heres-how-we-actually-improved-it/)).

## 🚀 3 Ay İçinde Başlatılacak Pilot Projeler

### Proje 1: FinOps Çerçevesi & Bağlam Penceresi Optimizasyonu
- **Hedef**: Bağlam penceresinin hedeflenmiş yönetiminin (gürültü temizleme, özel alt ajanlar) **token maliyetlerini %25 azaltma** hipotezini doğrulamak – dahili kodlama asistanlarında PR kalitesini bozmadan.
- **Ekip Kapsamı**: 1 Kurumsal Mimari Uzmanı, 1 FinOps Uzmanı, 1 Baş Geliştirici, 4 Fullstack Geliştirici, 1 Veri Analisti, 1 Ürün Sahibi, 1 DevSecOps (~10 kişi).
- **Süre & Kilometre Taşları**:
  - **Ay 1**: Mevcut token maliyetleri baz çizgisinin ölçülmesi ve asistan sorgularındaki gürültünün nitelendirilmesi.
  - **Ay 2**: Bağlam bölme kurallarının uygulanması ve ağır görevler için özel alt ajanların dağıtımı.
  - **Ay 3**: 4 haftalık A/B testi, token tüketiminin ve üretilen kod kalitesinin karşılaştırmalı analizi.
- **Başarı Kriterleri**: Onaylanan PR başına global token maliyetinde %25 azalma; İnsan inceleyiciler tarafından PR kabul oranında stabilite veya %10 artış.
- **Riskler**: Aşırı bağlam filtrelemesi tekrarlayan sorgu döngüleri oluşturabilir. *Azaltma*: Zorunlu kayar geçmiş minimum tutulmalı ve eşikler otomatik benchmark’lar aracılığıyla ayarlanmalı.

---

### Proje 2: Kurumsal AI Gateway & Stateless MCP Protokolü
- **Hedef**: Merkezi bir AI Gateway’in (stateless MCP protokolünü destekleyen) %100’lük akışları dahili veya açık kaynak modellerine yönlendirerek, gerçek zamanlı denetim ve akıllı yönlendirme (*smart routing*) sağladığını kanıtlamak.
- **Ekip Kapsamı**: 1 Çözüm Mimarı, 1 Bulut Teknoloji Lideri, 3 Backend Geliştirici (Java/Rust), 2 DevSecOps Mühendisi, 1 Platform Mühendisi, 1 Ürün Sahibi, 1 Veri Güvenliği Sorumlusu (~10 kişi).
- **Süre & Kilometre Taşları**:
  - **Ay 1**: AI Gateway MVP katmanının dağıtımı (semantik yönlendirme ve güvenlik kuralları loglama).
  - **Ay 2**: 2 dahili microservisin stateless MCP standardına geçişi.
  - **Ay 3**: Yük testleri (Load Testing) ve AWS/Azure üzerindeki açık kaynak modellerine dinamik geçiş (yüksek trafik sırasında).
- **Başarı Kriterleri**: Gateway p95 gecikme süresi < 15ms; %100 semantik denetimli sorgular (PII sızıntısı olmadan); Ajan altyapısında *sticky session* yok.
- **Riskler**: Merkezi darboğaz (SPOF) riski. *Azaltma*: Çoklu bölgelerde aktif-aktif EKS kümeleri üzerinde dağıtım ve "Circuit Breaker" politikası.

---
### Proje 3: GraphRAG & Belirlenimci Wrapper’lar (KYC/AML Uyumluluğu)
- **Hedef**: Graf veritabanı (GraphRAG) ve belirlenimci hesaplama modüllerini birleştiren hibrit bir mimarinin, **karmaşık şirket yapılarının analiz süresini %40 azaltma** hipotezini doğrulamak – finansal oranlarda hiçbir *hallucination* olmadan.
- **Ekip Kapsamı**: 1 Veri Mimarı, 2 Veri Mühendisi, 1 NLP/IA Uzmanı, 2 Backend Geliştirici, 1 KYC Uyumluluk Uzmanı, 1 Ürün Sahibi, 1 QA Otomasyon, 1 DevSecOps (~10 kişi).
- **Süre & Kilometre Taşları**:
  - **Ay 1**: KYC/AML verilerinin anonimleştirilmiş örnekleri üzerinde bilgi grafiğinin (Neo4j / Amazon Neptune) modellenmesi.
  - **Ay 2**: Bağlamsal RAG pipeline’ının uygulanması ve hesap birleştirme için belirlenimci matematiksel wrapper’ların geliştirilmesi.
  - **Ay 3**: Risk analistlerinin manuel sürecine karşı *Shadow Testing* ile karşılaştırmalı kabul aşaması.
- **Başarı Kriterleri**: Matematiksel *hallucination* oranı kesinlikle %0; Karmaşık Nihai Yararlanıcı Sahiplerinin (UBO) tespitinde %40 zaman kazancı.
- **Riskler**: İşlemsel SI ve graf senkronizasyonu karmaşıklığı. *Azaltma*: Kafka üzerinden olay tabanlı CDC (Change Data Capture) pipeline’ı kullanmak.

---
### Proje 4: SRE/Ops Ajanları için Kademeli Özerklik Çerçevesi
- **Hedef**: **Graduated Autonomy** çerçevesini test etmek – SRE ajanlarının, tekrarlayan güven skoru bazında Seviye 1 düzeltilme eylemlerini özerk olarak yürütmesini sağlamak.
- **Ekip Kapsamı**: 1 Kurumsal Güvenlik Mimarı, 2 IAM/Güvenlik Mühendisi, 2 SRE/Sistem Yöneticisi, 2 Backend Geliştirici, 1 Ürün Sahibi, 1 Risk Yöneticisi, 1 Uyumluluk Sorumlusu (~10 kişi).
- **Süre & Kilometre Taşları**:
  - **Ay 1**: Ajan güven değeri değerlendirme tablosunun tanımlanması ve dinamik erişim kurallarının uygulanması (AWS Cedar / OPA üzerinden).
  - **Ay 2**: Ajanın *Human-in-the-Loop* modunda dağıtımı (sadece öneri, insan onayı gerekli).
  - **Ay 3**: Düşük kritiklikli olaylar (ör: pod yeniden başlatma, cache temizleme) için özerkliğin etkinleştirilmesi (güvenilirlik geçmişine dayalı).
- **Başarı Kriterleri**: Seviye 1 arızalarında MTTR (Ortalama Onarım Süresi) %50 azalma; Yetki yükseltme izinsizliği sıfır.
- **Riskler**: *Prompt Injection* riski (yetki türetme için talimat enjeksiyonu). *Azaltma*: LLM yürütme motoru ile güvenlik politikası motorunun kesin ayrımı (IAM politikaları ajan sürecinin dışında değerlendirilir).

---
Haftaya görüşmek üzere,
**Kurumsal Mimarınız**

---
**💬 Tartışmayı başlatmak için soru:** Endüstri, IA’nın keşfinden sıkı endüstriyel entegrasyonuna geçerken, özerk ajanlara tanınan özgürlük ile bağlam pencerelerinin ve hesaplama maliyetlerinin kontrolü arasındaki dengeyi nasıl sağlıyorsunuz? Uygulama mimarisi seçim kriterlerinizde *Cost Per Token* kavramını resmileştirdiniz mi?
