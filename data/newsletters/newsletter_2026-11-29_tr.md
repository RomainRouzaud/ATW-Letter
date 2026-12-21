# 🚀 Ajan YZ, Hibrit Bulut & Rasyonelleştirme: Kurumsal Mimariyi Yeniden Tanımlayan Hafta

Bu hafta, teknoloji gündemi, ajan YZ ve hibrit bulut mimarilerinin eşi görülmemiş bir ivme kazanmasıyla damgasını vurdu. YZ artık basit bir destek aracı değil, kritik iş akışlarındaki otonom bir aktör haline geldi. BT altyapısı maliyetlerindeki patlama karşısında, SI’nın rasyonelleştirilmesi de ekonomik bir zorunluluk haline geldi. Netflix, GitHub, AWS ve Cloudflare’ın deneyimleri, YZ’nin endüstriyel ölçekte benimsenmesini sağlarken teknik borç ve düzenleyici riskleri kontrol altında tutmak için somut mimari kalıplar sunuyor.

## 1. 🔄 SI Rasyonelleştirmesi & Basitleştirme

Üretken YZ, kod üretiminin maliyetini neredeyse sıfıra indirdi, ancak gerçek maliyet yönetişim ve gözlemlenebilirlikte gizli:

- **GitHub** ([The cost of saying yes has changed](https://github.blog/engineering/the-cost-of-saying-yes-has-changed/)): Ana varsayım, YZ’nin kod üretimini hızlandırdığı, ancak sahiplik maliyetinin (bakım, güvenlik, uyumluluk) patladığıdır. Çözüm, bir bileti onaylamadan önce tahmin testi olarak hızlı diff’ler kullanmak ve anlık hız yerine gelecekteki teknik borç üzerinde karar vermektir.

- **AWS/Azure** ([AI transformation across the infrastructure lifecycle](https://azure.microsoft.com/en-us/blog/ai-transformation-across-the-infrastructure-lifecycle-from-supply-chain-to-fleet-operations/)): "YZ’den önce Yalınlaşma" kalıbı, YZ enjekte etmeden önce süreçleri basitleştirmeyi öneriyor. Netflix, ajan talimatlarını yeniden yönlendirerek bağlam aşırı yükünü önleyerek maliyetleri %20 azalttı.

- **Cloudflare** ([How we saved 100 terabytes of memory with math (and Rust)](https://blog.cloudflare.com/saving-100-tb-of-ram-with-math/)): Mikro optimizasyonlar makro kazançlar sağlıyor: Cloudflare, yük dengeleyicisinin Rust uygulaması gözden geçirerek küresel ölçekte 100 TB RAM tasarrufu sağladı. Bu ilke, verimerkezlerimizin alt katmanlarının denetlenmesinde de uygulanabilir.

- **Last Week in AWS** ([Infinidash: AWS's New Observability Play Has Great Bones and a Terrible Bedside Manner](https://www.lastweekinaws.com/blog/cloudwatch-omni-infinidash-review/)): AWS’nin yeni gözlemlenebilirlik yaklaşımının eleştirel analizi, yeni çözümler benimsenmeden önce izleme araçlarının rasyonelleştirilmesinin önemini vurguluyor.

- **IBM Cloud** ([Is Instana using more JVM memory than expected?](https://medium.com/ibm-cloud/is-instana-eating-your-jvms-memory-a-practical-guide-to-finding-out-19d8eb2a1b1a?source=rss----c8f32937a4b7---4) ve [From REST API to Instana Dashboard](https://medium.com/ibm-cloud/from-rest-api-to-instana-dashboard-1ffb5c005001?source=rss----c8f32937a4b7---4)): Gözlemlenebilirlik araçlarının bellek tüketimini optimize etme ve REST API’lerden etkin panolar oluşturma konusunda pratik rehberler.

## 2. 🏗️ Ölçeklenebilir Mimari & Yazılım Mühendisliği

Geleneksel mimariler, otonom ajanlar ve çok bölgeli dayanıklılık ihtiyaçları karşısında sınırlarını ortaya koyuyor:

- **Martin Fowler** ([The Orchestrator's Tax](https://martinfowler.com/articles/orchestrator-tax.html)): Ajanların gerçek maliyeti, paralel yürütmeden değil, orkestratörün bağlam penceresinin korunmasından kaynaklanır. LLM’lerin bilişsel aşırı yükünü önlemek için net yetki devri kuralları tanımlanmalıdır.

- **Netflix** ([Building Service Topology at Scale](https://netflixtechblog.com/building-service-topology-at-scale-architecture-challenges-and-lessons-learned-f4b792f3f0d8)): eBPF ve Kafka kullanarak hizmet bağımlılıklarını gerçek zamanlı olarak haritalandırmak ve core banking mimarilerindeki tek arıza noktalarını tespit etmek.

- **AWS** ([Building multi-Region resiliency for AWS CloudFormation](https://aws.amazon.com/blogs/architecture/building-multi-Region-resiliency-for-AWS-CloudFormation-custom-resource-deployment/)): DynamoDB Global Tables aracılığıyla dağık kilitler uygulayarak çok bölgeli dağıtımlarda çift yürütmeleri önlemek; aylık kapanış gibi kritik iş akışlarına uygulanabilir.

- **GitHub** ([Inside GitHub's new Git storage architecture](https://github.blog/engineering/architecture-optimization/inside-githubs-new-git-storage-architecture/)): Depo büyümesini optimize eden yeni Git depolama mimarisi; iç sürüm kontrol sistemlerimize uygulanabilir istek akışı kalıpları sunar.

- **Sam Newman** ([Microservices are your last resort](https://refactoring.fm/p/microservices-should-be-your-last)): Microservislerin varsayılan bir kalıp yerine son çare olarak değerlendirilmesi gerektiği üzerine düşünce; mimari basitliği teşvik eder.

- **Cloudflare** ([Probing DNS at Cloudflare](https://blog.cloudflare.com/probing-dns-at-cloudflare/)): Büyük ölçekli DNS çözümleme mekanizmalarının keşfi; ağ altyapısı optimizasyonlarını örneklendirir.

## 3. 🧠 Veri & Ajan Odaklı AI

Veriler, ajanlar için oksijen haline geliyor ve sıkı bir yönetişim gerektiriyor:

- **Martin Fowler** ([Making Your Data Ready for Agentic AI](https://martinfowler.com/articles/making-data-ready-for-agentic-ai.html)): Birçok kuruluş, ajan odaklı AI’nın temiz veriler olmadan çalışacağını düşünüyor. Çözüm, verileri yönetilen varlıklar olarak yapılandırmak (Data Mesh, semantik ontolojiler) ve halüsinasyonları önlemek için tekil referans depoları oluşturmaktan geçiyor.

- **Martin Fowler** ([Data Contracts](https://martinfowler.com/articles/data-contracts.html)): Sistemler arası değişimlerin kalitesini ve uyumluluğunu garanti altına almak için veri sözleşmelerinin yönetişim mekanizması olarak tanıtımı; AI ajanları için hayati önem taşıyor.

- **Netflix** ([Engineering AI Discover](https://netflixtechblog.com/engineering-ai-discover-e244944cdc38?source=rss-c3aeaf49d8a4------2)): Büyük ölçekli AI keşif sistemlerinin içerik önerisi için uygulanması.

- **Netflix** ([Fact-Checking at Scale](https://netflixtechblog.com/fact-checking-at-scale-building-a-more-accurate-and-efficient-synopsis-factuality-system-d7d85859d808?source=rss-c3aeaf49d8a4------2)): Büyük ölçekli özet doğrulama sisteminin inşa edilmesi; üretilen içeriklerin doğruluğunu ve verimliliğini garanti altına alıyor.

- **Google Cloud** ([They didn't want the data. They wanted the Gemini quota](https://medium.com/google-cloud/they-didnt-want-the-data-they-wanted-the-gemini-quota-eaa72346f8fc?source=rss----e52cf94d98af---4)): Bulut ortamında AI kaynaklarının kota ve yönetişim zorluklarının analizi.

- **IBM watsonx.data** ([Running Apache Spark Jobs](https://medium.com/ibm-data-ai/running-apache-spark-jobs-on-ibm-watsonx-data-1467f3b7b1f0?source=rss----59d66ec33f83---4) ve [Metadata Enrichment & Text-to-SQL](https://medium.com/ibm-data-ai/ibm-watsonx-data-intelligence-metadata-enrichment-text-to-sql-bf03eef1451b?source=rss----59d66ec33f83---4)): watsonx.data üzerinde Spark işleri yürütme kalıpları ve Text-to-SQL için meta veri zenginleştirme.

## 4. 💻 AI Geliştirici Ajanı & Geliştirici Artırımı

Geliştirici artırımı çağı, yazılım yaşam döngüsünü kökten dönüştürüyor:

- **GitHub Copilot** ([How we make AI coding more cost efficient](https://github.blog/ai-and-ml/github-copilot/how-we-make-ai-coding-more-cost-efficient-without-sac)): Kaliteden ödün vermeden AI kodlama maliyetlerinin optimize edilmesi.

- **AWS/Cognition** ([AI coding agents on Amazon EC2 Mac: How Cognition scales Devin for macOS](https://aws.amazon.com/blogs/architecture/ai-coding-agents-on-amazon-ec2-mac-how-cognition-scales-devin-for-macos/)): macOS geliştirme için EC2 Mac üzerinde Devin ajanın ölçeklendirilmesi.

- **GitHub** ([Building the Agent Host Protocol for sessions that continue across devices](https://github.blog/engineering/engineering-principles/building-the-agent-host-protocol-for-sessions-that-continue-across-devices/)): Ajan oturumlarının farklı cihazlar arasında devam etmesini sağlayan yeni protokol, geliştirici çalışmalarının sürekliliği için kritik.

- **Anthropic** ([How Anthropic builds software in 2026 with Katelyn Lesse](https://newsletter.pragmaticengineer.com/p/how-anthropic-builds-software-in)): Anthropic’in 2026’daki yazılım geliştirme sürecinde AI ajanlarının entegrasyonuna dair deneyim paylaşımı.

- **Cloudflare** ([Introducing Search for Agents](https://blog.cloudflare.com/search-for-agents/)): AI ajanları için özel arama özelliğinin tanıtımı, otonom sistemlerin bilgi erişimini kolaylaştırıyor.

- **AWS/Bee** ([How Bee implemented Zero Operator Access for personal AI on AWS](https://aws.amazon.com/blogs/architecture/how-bee-implemented-zero-operator-access-for-personal-ai-on-aws/)): Kişisel AI için "Zero Operator Access" mimarisi, güvenlik ve gizliliğin sağlanması.

- **Jeremy Daly** ([Issue #371: Could your SaaS be replaced by a Markdown File?](https://offbynone.io/issues/371/) ve [Issue #370: Live from AI Engineer World's Fair](https://offbynone.io/issues/370/)): SaaS’in evrimine dair düşünceler ve AI Engineer World's Fair 2026 konferansından geri bildirimler.

## 5. 🏦 AI & Bankacılık Meslekleri

Bankacılık ve düzenlenmiş sektörde somut uygulamalar:

- **Neo4j** ([AML investigations: Following suspicious activity beyond the alert](https://neo4j.com/blog/fraud-detection/aml-investigations-following-suspicious-activity-beyond-the-alert/)): GraphRAG kullanılarak karmaşık kara para aklama şemalarının (örn: Azerbaijani Laundromat) tespiti ve işlem izleme sistemleriyle entegrasyon, risklerin 360° görünümü için.

- **AWS Neptune/MUFG Bank** ([How MUFG Bank cut flowchart work by 90%](https://aws.amazon.com/blogs/database/how-mufg-bank-aims-to-cut-flowchart-work-by-up-to-90-with-ontology-grounded-ai-on-amazon-neptune-and-amazon-bedrock/)): Ontoloji + LLM ile bankacılık süreçlerinin (uluslararası havaleler) standardize edilmesi, uyumluluk prosedürlerine (MiFID II, GDPR) uygulanabilir.

## 📊 Haftanın Teknik İnfografisi

![GitHub Depolama Mimarisi](https://github.blog/wp-content/uploads/2026/11/customer-growth.png?resize=1024%2C483)

![Bee Zero Operator Access Mimarisi](https://d2908q01vomqb2.cloudfront.net/fc074d501302eb2b93e2554793fcaf50b3bf7291/2026/11/19/archblog-1627-bee_arch_final.png)

## 🗺️ Haftanın Stratejik Haritası (Wardley Map)

- **Simon Wardley** ([A good enough map](https://blog.gardeviance.org/2024/02/a-good-enough-map.html))

![Wardley Haritası](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgdDK7_kvC0fkbYJNouIDIUHo0yfvBugq5bKMmUxavEs3YKYzMNHZok1ibhTtU4jGlaRGeElExA0dVfmajAKTQHNdZJFaQbzx3RgYnMX3z2I0q9KX5ITL5ViB6f6LoXYv2aCslodOxxKJXmZdq0EeL6TBFMWUO-frYqS-M3UDfMe5JgLiodljA1Rg/w400-h145/map04.png)

## 🚀 3 Ay İçinde Başlatılacak Pilot Projeler

### Proje 1: Kişisel AI için Zero Operator Access Uygulaması
- **Hedef**: Hassas sistemlere operatör erişimi olmadan çalışanların kişisel AI ajanlarını kullanabilmelerini sağlayan güvenli bir mimari dağıtmak
- **Ekip Kapsamı**: Bulut güvenliği ekibi + AI mimarları (3-4 kişi)
- **Süre & Kilometre Taşları**: 3 ay (A1: akış denetimi, A2: AWS üzerinde POC, A3: pilot dağıtım)
- **Başarı Kriterleri**: AI ajanları tarafından işlenen kişisel verilerde insan erişiminin %100 azaltılması
- **Riskler**: Mevcut araçlarla entegrasyon karmaşıklığı, ekiplerin değişime direnci

### Proje 2: Sistemler Arası Veri Sözleşmeleri Kurulumu
- **Hedef**: Core banking sistemleri ile yeni AI hizmetleri arasında resmi veri sözleşmeleri oluşturarak kaliteyi garantilemek ve halüsinasyonları önlemek
- **Ekip Kapsamı**: Veri mimarları + uyumluluk ekipleri (4-5 kişi)
- **Süre & Kilometre Taşları**: 3 ay (A1: şema tanımları, A2: 2 pilot akışta uygulama, A3: genelleme)
- **Başarı Kriterleri**: Kapsanan akışlarda 0 veri kalitesi olayı, hata ayıklama sürelerinde %50 azalma
- **Riskler**: Aşırı katılık inovasyonu yavaşlatabilir, sözleşme bakım maliyetleri

### Proje 3: Geliştirici Oturumlarının Sürekliliği için Agent Host Protocol Dağıtımı
- **Hedef**: Geliştiricilerin AI ajan oturumlarını farklı cihazlarda (masaüstü, dizüstü, mobil) devam ettirebilmelerini sağlamak
- **Ekip Kapsamı**: Geliştirici platformu ekibi + DevOps (3 kişi)
- **Süre & Kilometre Taşları**: 2,5 ay (A1: GitHub protokol entegrasyonu, A2: çoklu cihaz testleri, A3: pilot ekip dağıtımı)
- **Başarı Kriterleri**: Oturumların %90’ının bağlam kaybı olmadan devam ettirilmesi, geliştirici memnuniyeti > 4/5
- **Riskler**: Kalıcı oturumlarda güvenlik sorunları, mevcut IDE’lerle uyumluluk

## 🏢 Ölçeklenmiş Gerçek Projeler

- **Cloudflare**: Yük dengeleyiciyi matematiksel optimizasyon ve Rust ile iyileştirerek 100 TB RAM tasarrufu sağladı, küresel ölçekte mikro-optimizasyonların etkisini kanıtladı.

- **GitHub**: Depo büyümesinin desteklenmesi için yeni Git depolama mimarisi ve sorgulama akışı optimizasyonları.

- **Netflix**: eBPF ve Kafka ile hizmet topolojilerinin gerçek zamanlı haritalandırması ve büyük ölçekli senaryo doğrulama sistemi.

- **MUFG Bank**: Amazon Neptune ve Bedrock üzerinde ontolojik AI ile akış şeması çalışmalarında %90’lık azalma.

- **Cognition**: Amazon EC2 Mac üzerinde macOS geliştirme için Devin ajanının üretim ölçeğinde ölçeklendirilmesi.

---

**💬 Tartışmayı Başlatmak İçin Soru:** AI ajanları tarafından tetiklenen yönetim maliyetlerindeki patlama karşısında, mimari incelemelerinizde geliştirme hızı ile teknik borcun sürdürülebilirliği arasında tercih yapmak için hangi metrikleri önceliklendiriyorsunuz?
