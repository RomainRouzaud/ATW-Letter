# 🚀 Endüstriyel AI Hakimiyeti: Üretilen Kodun ve Otonom Ajanların Yönetimi

Değerli ekipler, değerli meslektaşlar,

Bu hafta teknoloji izlemesi, tartışmasız bir tespit etrafında şekilleniyor: **AI’nın yaratıcı keşif çağı, endüstriyel, bütçesel ve güvenlik odaklı hakimiyet gereksinimine yol veriyor.** "İlk diff" maliyetinin otomatik kod üretimiyle çökmesiyle birlikte, Bilgi Sistemine aktarılan gerçek yük artık bağlam yönetimi, kodun eleştirel incelemesi ve uygulama *TCO (Total Cost of Ownership)* hakimiyetinde yatıyor.

**Kademeli özerkliğe** sahip otonom ajan mimarilerinin ortaya çıkışı, AI entegrasyon protokollerinin **stateless**e geçişi ve Bulut ve LLM hizmetlerindeki bozulma risklerine karşı **aktif dayanıklılık** ihtiyacıyla birlikte, mimari yol haritamız pratiklik ve mühendislik titizliğini birleştirmelidir.

İyi okumalar!

---

## 1. 🔄 BT Altyapısının Rasyonelleştirilmesi ve Basitleştirilmesi

Büyük finansal kuruluşların modernizasyonundaki temel zorluk, yeni teknolojilerin benimsenmesinde değil, operasyonel modelleri ve barındırma altyapılarını, "legacy" refleksleri uygulamadan evrilme kabiliyetimizde yatıyor.

* **"Legacy’i Bulut’a Taşıma" Yanlgısını Aşmak**: Gregor Hohpe, [*The digital grass isn’t greener. It isn’t grass.*](https://architectelevator.com/transformation/digital-grass-greener/) başlıklı yazısında, geleneksel kontrol kısıtlamalarımızı Bulut ve dijital ortama yansıtma hatasına karşı uyarıda bulunuyor. Bankalar için dijital dönüşüm, modern mimariler üzerinde onay siloları oluşturmaktan ziyade, maliyetlerin ve yönetim tercihlerinin doğasını yeniden gözden geçirmeyi gerektiriyor.
* **Mimari Sapmaya Karşı Aktif Dayanıklılık**: Microsoft Azure, [*Your architecture diagram is not your resilience*](https://azure.microsoft.com/en-us/blog/your-architecture-diagram-is-not-your-resilience/) başlıklı yazısında, bir BT altyapısının dayanıklılığının sabit bir şema üzerinde teorik bir durum olmadığını, sürekli test edilmesi gereken dinamik bir özellik olduğunu vurguluyor. AI bağımlılıklarının (çıkarım API’leri, RAG boru hatları) entegrasyonuyla birlikte, sistemler, bir AI modelinin ortak kullanılamazlığı veya halüsinasyonu durumunda bile sorunsuz çalışacak şekilde tasarlanmalıdır.
* **Dijital Egemenlik ve Bankacılık Bulutu**: AWS, [*Digital Sovereignty Lens for the Well-Architected Framework*](https://aws.amazon.com/blogs/architecture/announcing-the-aws-digital-sovereignty-well-architected-lens/) adlı çerçevesini, 5 temel ilke etrafında yapılandırıyor: veri konumlandırma, erişim kontrolleri, iş sürekliliği, taşınabilirlik ve denetlenebilirlik. Hibrit barındırma tercihlerimiz için temel bir çerçeve.
* **FinOps ve Donanım Seviyesinde Verimlilik**: Cloudflare, [*Saving another 100TB of RAM with math (and Rust)*](https://blog.cloudflare.com/saving-100-tb-of-ram-with-math/) ve [*DNS Cache Memory Optimization*](https://blog.cloudflare.com/dns-cache-memory-optimization-1111/) başlıklı yazılarında, düşük seviyeli algoritmik yeniden mühendislik (tutarlı karma, Rust yapıları) sayesinde yüzlerce terabayt RAM tasarrufu sağlanabileceğini gösteriyor. Netflix ise [*Stratum Container Right-Sizing*](https://netflixtechblog.medium.com/netflix-stratum-media-processing-automated-container-right-sizing-ddf9aa68a801?source=rss-c3aeaf49d8a4------2) adlı sistemini paylaşıyor; bu sistem, konteynerlerin ihtiyati aşırı boyutlandırılmasına karşı dinamik bellek ve CPU ayarlaması yapıyor.

## 2. 🏗️ Ölçeklenebilir Mimari & Yazılım Mühendisliği

AI tarafından üretilen kodların yaygınlaşması, yazılım mühendisliğinin darboğazını *kodlamadan* *kod incelemesine* ve *bağlam yönetimine* kaydırıyor.

* **LLM evrimlerini soyutlamak için AI Gateway deseni**: InfoQ, [*An Evolutionary Architecture Pattern for Managing AI’s Pace of Change*](https://www.infoq.com/articles/evolutionary-architecture-pattern/) başlıklı makalesinde AI Gateway'lerin merkezi rolünü ele alıyor. Bu desen, semantik yönlendirmeyi, güvenlik filtrelemesini ve denetlenebilirliği merkezileştirerek iş uygulama bileşenlerini etkilemeden entegre ediyor.
* **MCP Stateless: Ölçeklenebilirliğin büyük basitleştirilmesi**: AWS Architecture, [*Model Context Protocol (MCP went stateless)*](https://aws.amazon.com/blogs/architecture/mcp-went-stateless-is-your-aws-mcp-server-deployment-well-architected/) güncellemesinin analizini yapıyor. Oturum durumu yönetimini temel protokolden kaldırarak, ajan mimarileri *sticky sessions* ihtiyacını ortadan kaldırıyor ve basit yatay yönlendirme geçitlerine (Round-Robin) entegre olabiliyor. Luca Rossi, [*How to Design a Good MCP Server*](https://refactoring.fm/p/how-to-design-a-good-mcp-server/) adlı yazısında tasarımın en iyi uygulamalarını detaylandırıyor.
* **Gerçek zamanlı gözlemlenebilirlik ve bağımlılık dayanıklılığı**: Netflix, eBPF akışları ve Kafka aracılığıyla hizmet topolojisinin dinamik haritalandırılması konusundaki deneyimlerini [*Building Service Topology at Scale*](https://netflixtechblog.com/building-service-topology-at-scale-architecture-challenges-and-lessons-learned-f4b792f3f0d8?source=rss-c3aeaf49d8a4------2) başlıklı yazısında paylaşıyor. Yazıda, büyük olaylarda sistemleri korumak için *reactive backpressure* (tepkisel geribasınç) mekanizmasının önemine vurgu yapılıyor.

---

## 3. 🧠 Veri & Ajan Odaklı AI

Ajan odaklı AI, sohbet araçlarından otonom dağıtık sistemlere evrilerek, işlem sistemleriyle eşdeğer mühendislik titizliği gerektiriyor.

* **"Orkestratör Vergisi" ve bağlamın soyutlanması**: Martin Fowler, [*The Orchestrator's Tax*](https://martinfowler.com/articles/orchestrator-tax.html) adlı makalesinde, çoklu ajan mimarisinin ana faydasının yalnızca paralel yürütme değil, ana orkestratörün *context window* (bağlam penceresini) bilişsel aşırı yüklenmeden korumak olduğunu hatırlatıyor.
* **Güven ve Kademeli Otonomi**: AWS Architecture, [*Closing the AI agent trust gap with graduated autonomy*](https://aws.amazon.com/blogs/architecture/closing-the-ai-agent-trust-gap-with-graduated-autonomy/) çerçevesini resmileştiriyor. Bu yaklaşımda, otonom ajanlara ikili (hepsi ya da hiç) erişim yerine, güvenilirlik düzeylerine ve eylemlerin geri döndürülebilirliğine dayalı dinamik izinler veriliyor.
* **Ajan Öncelikli Platformlar ve Kimlik Yönetimi**: Microsoft, [*Designing agent-first platforms*](https://azure.microsoft.com/en-us/blog/designing-agent-first-platforms-what-changes-when-agents-do-the-work/) başlıklı yazısında, ajanlara özgü, doğrulanabilir ve kurumsal günlüklerde denetlenebilir bir kimlik kazandırmak için Entra Agent ID kullanarak *Agent-First* platformları kavramını tanıtıyor.
* **AI’yı deterministik ve bağlamsal hale getirme**: Neo4j, [*What is contextual retrieval?*](https://neo4j.com/blog/agentic-ai/contextual-retrieval/) adlı yazısında, ajanların uzun vadeli belleğini ve karar izlenebilirliğini beslemek için bilgi graflarının (GraphRAG) katkısını gösteriyor.
* **Değerlendirmenin endüstriyelleştirilmesi (LLM-as-a-Judge)**: Netflix, [*The Lifecycle of LLM-as-a-Judge*](https://netflixtechblog.medium.com/the-lifecycle-of-llm-as-a-judge-building-aligning-and-monitoring-at-scale-c95bd8283508?source=rss-c3aeaf49d8a4------2) adlı yazısında sürekli değerlendirme çerçevesini detaylandırıyor. Yazıda, yargıç modellerinin sessiz sapmasını önlemek için *Human-in-the-Loop* (insan katılımlı döngü) geribildirim mekanizmasının önemine vurgu yapılıyor.

## 4. 💻 AI Aracı Geliştirici & Geliştirici Augmentasyonu

LLM çağında kod incelemenin maliyeti, mühendislik değerini bağlam hakimiyeti ve inceleme kalitesine kaydırıyor.

* **LLM çağında kod incelemenin maliyeti**: GitHub Mühendisliği, [*The cost of saying yes has changed*](https://github.blog/engineering/the-cost-of-saying-yes-has-changed/) ve [*Better tools made Copilot code review worse*](https://github.blog/ai-and-ml/github-copilot/better-tools-made-copilot-code-review-worse-heres-how-we-actually-improved-it/) makalelerinde mühendislik maliyetlerindeki kaymayı analiz ediyor. İlk sürüm yazmanın artık neredeyse maliyeti yok, ancak insan kararında asıl ölçüt uzun vadeli sahiplik maliyeti (güvenlik, uyumluluk, bakım) olmaya devam ediyor. GitHub, otomatik inceleme maliyetlerini %20 azaltmak için gereksiz bağlam birikimini sınırlayarak insan inceleyicisinin odaklanmasını taklit eden bir yaklaşım benimsedi.

---

## 5. 🏦 Yapay Zeka & Bankacılık Meslekleri

Düzenlenmiş bir sektörde, olasılıkçı YZ’nin kesin ve denetlenebilir mekanizmalarla sıkı bir şekilde çerçevelenmesi gerekir.

* **YZ’yi deterministikle bağlama**: Capital One, [*Beyond the hallucination: Why AI needs deterministic math*](https://medium.com/capital-one-tech/beyond-the-hallucination-why-ai-needs-deterministic-math-aa9c448479ab?source=rss----3db3a67cb648---4) başlıklı yazısında, olasılıkçı YZ’nin asla doğrudan finansal hesaplamalar yürütmemesi gerektiğini vurguluyor. Doğru mimari, LLM’yi **BCBS 239, GDPR** uyumluluğunu ve kararların izlenebilirliğini garanti eden *deterministik wrapper’lar* ile sarar.

---

## 📊 Haftanın Teknik İnfografisi

![Running Apache Spark Jobs on IBM watsonx.data](https://cdn-images-1.medium.com/max/1024/1*iEnJfBaAgT9D6-V7aF5WxQ.png)
*Kaynak: [IBM Data & watsonx — Running Apache Spark Jobs on IBM watsonx.data](https://medium.com/ibm-data-ai/running-apache-spark-jobs-on-ibm-watsonx-data-1467f3b7b1f0?source=rss----59d66ec33f83---4)*

### Bankacılık Mimarisi İçin Çözümleme:

Yukarıdaki mimari, **IBM watsonx.data** platformunda büyük ölçekli veri işleme süreçlerinin modernizasyonunu gösteriyor; bu model bankacılık sektörünün gereksinimlerine özellikle uygun.

1. **API REST Ayrıştırma & Asenkron Veri Alma**: Eski yaklaşımların aksine, `spark-submit` ile doğrudan hesap düğümlerine erişim yerine, giriş noktası **IAM token’i ile güvence altına alınmış bir API REST** üzerinden gerçekleştiriliyor. Bu, kurumsal planlayıcılarımız (ör. Control-M veya Airflow) aracılığıyla analitik batch’lerin koordinasyonunu, yürütme altyapısını açığa çıkarmadan sağlıyor.
2. **Lakehouse Mimarisi & Açık Format (Apache Iceberg)**: PySpark işleri, verileri doğrudan **Cloud Object Storage (COS)** üzerinde **Apache Iceberg** formatında dönüştürüp yükleyerek yapılandırıyor. Grup için bu model, analitik motorlar (Presto, Spark, Db2) arasında fiziksel veri çoğaltması olmadan tam bir birlikte çalışabilirlik sunarak FinOps gereksinimlerimize doğrudan yanıt veriyor.
3. **Güvenlik, Denetlenebilirlik & İzlenebilirlik**: IAM erişim kontrolünün her aşamaya (iş gönderimi, Python kod bucket’ına erişim, hedef tabloya yazma) yerleşik entegrasyonu, düzenleyici denetimler sırasında (BCBS 239 ve GDPR) pipeline’larımızın izlenebilirliğini garanti ederek yasal uyumluluğu sağlıyor.

## 🗺️ Haftanın Stratejik Haritası (Wardley Map)

![Wardley Map - A good enough map](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEis7Jrf_1Hy_mo_wV3aRbkan8-1IbQI1YhzuyWJt4soGNWFQvA6tL1tV5QKk_-A0iRR1HcyEzpGqZkHGU0AGpn390Y5hR2DB20-nwrbNfEqrmrK5rrjLjdeofZfCzs6CHyrXVSaH8lFMT9UdSkLM7DfCbt2zDrIXqkLFadV4Xg6H4sTn-StJzlWKQ/w400-h281/graph.png)
*Kaynak: [Simon Wardley (Gardeviance) — A good enough map](https://blog.gardeviance.org/2024/02/a-good-enough-map.html)*

### Mimari Stratejik Analiz:

Simon Wardley’nin haritalama yöntemini Bulut ve Yapay Zeka altyapılarımıza uygulamak, endüstriyel düzeyde önemli hareketleri ortaya koyuyor:

1. **Altyapı ve hesaplama bileşenlerinin emtialaşması**: Yatay eksen (*Doğuş*’tan *Emtia*’ya doğru), çıkarım hesaplaması, nesne depolama ve konteyner yürütmenin artık kamu hizmetleri (*Commodities*) haline geldiğini doğruluyor. Yönetilen Bulut hizmetlerini (GCP, AWS veya IBM Cloud üzerinden) kullanmak yerine özel barındırma platformları inşa etmeye çalışmak, organizasyonel ataleti ve zararlı teknik borç oluşturuyor.
2. **Değerin iş verilerine ve bağlama doğru kayması**: Temel dil modelleri (LLM), açık ağırlıklı (*open-weight*) modellerin yükselişiyle hızla standart ürünler/emtialar kategorisine geçerken, bankacılıkta gerçek ayırt edici değer, dikey değer zinciri boyunca yükseliyor. Değer artık **bilgi grafiklerimizde (GraphRAG)**, **semantik referanslarımızda** ve uygulama bağlamını güvence altına alma kabiliyetimizde yatıyor.
3. **Organizasyonel atalet ve mimari yanıt**: Harita, geleneksel onay süreçlerinin emtialaşmaya doğru evrilen bileşenlere uygulandığında ortaya çıkan ataleti vurguluyor. **Agnostik arayüzlerin (AI Gateways)** devreye alınması ve **durumsuz standartların (MCP gibi)** benimsenmesi, geliştirme ekiplerimizi serbest bırakırken kurumsal kontrol bariyerini korumanın stratejik kaldıracını oluşturuyor.

---

## 🏢 Ölçeklenmiş Gerçek Projeler

* **Netflix — Konteynerlerin Otomatik Boyutlandırılması**: [*Stratum*](https://netflixtechblog.medium.com/netflix-stratum-media-processing-automated-container-right-sizing-ddf9aa68a801?source=rss-c3aeaf49d8a4------2) sistemi, binlerce servis ölçeğinde CPU ve belleği dinamik olarak ayarlayarak ihtiyati aşırı boyutlandırmayla mücadele ediyor.
* **Cloudflare — Düşük Seviye Bellek Optimizasyonu**: [*Matematiksel optimizasyon ve Rust*](https://blog.cloudflare.com/saving-100-tb-of-ram-with-math/) sayesinde Cloudflare, küresel DNS altyapısında 100 TB RAM tasarrufu sağladı.
* **GitHub — Ölçeklenmiş Yapay Zeka Kod İncelemesi**: Bağlam birikimini sınırlayarak GitHub, [*Copilot*](https://github.blog/ai-and-ml/github-copilot/better-tools-made-copilot-code-review-worse-heres-how-we-actually-improved-it/) aracılığıyla otomatik inceleme maliyetlerini %20 azalttı ve odaklanmış yaklaşımın insan uzmanlığını daha iyi taklit ettiğini kanıtladı.
* **Netflix — Gerçek Zamanlı Servis Topolojisi**: [*eBPF ve Kafka*](https://netflixtechblog.com/building-service-topology-at-scale-architecture-challenges-and-lessons-learned-f4b792f3f0d8?source=rss-c3aeaf49d8a4------2) sayesinde Netflix, bağımlılıklarını dinamik olarak haritalıyor ve reaktif karşı basınçla dayanıklılığı artırıyor.

## 🚀 3 Ay İçinde Başlatılacak Pilot Projeler

Bu izleme çalışmasını operasyonel değere dönüştürmek için, stratejik önceliklerimizle doğrudan uyumlu 4 pilot proje (*PoC / MVP*) önerisi:

### Proje 1: Yapay Zeka Ağ Geçidi (AI Gateway) & MCP Stateless Dağıtımı
- **Hedef**: Merkezi bir ağ geçidinin, semantik yönlendirme, maliyet kontrolü ve güvenlik kurallarını stateless MCP sunucularına <15ms gecikme ek yüküyle uygulama kapasitesini doğrulamak.
- **Ekip Kapsamı**: 1 Çözüm Mimarı, 2 DevOps/Bulut Mühendisi, 3 Backend Geliştirici (Go/Java), 2 Güvenlik Mühendisi, 1 Veri Mühendisi, 1 Teknik Lider (~10 kişi).
- **Süre & Kilometre Taşları**:
  - *Ay 1*: AI Gateway'in Sandbox ortamına dağıtımı ve 2 dahili servis için MCP Stateless protokolünün uygulanması.
  - *Ay 2*: Dinamik yönlendirmenin entegrasyonu (açık ağırlıklı dahili model vs. harici yönetilen API) ve güvenlik koruma mekanizmalarının eklenmesi.
  - *Ay 3*: Yük altında benchmark (1000 istek/sn) ve FinOps metriklerinin sunumu.
- **Başarı Kriterleri**: Tüm isteklerin %100 kimlik doğrulamalı denetimi; akıllı yönlendirmeyle token maliyetlerinde %25 azalma; ek yanıt süresi <15ms.
- **Riskler**: Semantik yönlendirmede gecikme riski ➔ Edge proxy düzeyinde ultra hafif elçi modelleri (ör. Small Language Models / MoE) kullanın.

---

### Proje 2: BT Destek Ajanları için Kademeli Özerklik Çerçevesi
- **Hedef**: Yapay zeka ajanının, BT sisteminde güven puanına ve eylemlerin geri dönüşümlülük seviyesine göre dinamik yetkilendirme (*Graduated Autonomy*) modelini test etmek.
- **Ekip Kapsamı**: 1 Güvenlik/IAM Mimarı, 2 Python/Yapay Zeka Geliştiricisi, 2 SRE Mühendisi, 1 Teknik Lider, 2 BT Operasyonları Uzmanı, 1 Ürün Sahibi, 1 UX Tasarımcısı (~10 kişi).
- **Süre & Kilometre Taşları**:
  - *Ay 1*: Cedar/IAM erişim politikalarının modellenmesi ve BT eylemlerinin geri dönüşümlülük matrisinin tanımlanması.
  - *Ay 2*: Bedrock AgentCore / Azure Foundry'e bağlı altyapı ajanının geliştirilmesi ve insan onayının (*HITL*) entegrasyonu.
  - *Ay 3*: Hesap sıfırlamaları ve küçük olay teşhisleri üzerinde sınırlı üretim ortamına dağıtım.
- **Başarı Kriterleri**: Yetkisiz yıkıcı eylemlerin %0 uygulanması; pilot kapsamında ortalama çözüm süresinde (MTTR) %40 azalma; %100 denetim izlenebilirliği.
- **Riskler**: Ayrıcalıkların kontrolsüz yükselme riski ➔ Ajanın çalışma zamanı dışında politika kontrol sürecinin katı izolasyonu (*out-of-process Policy Engine*).

---
---
### Proje 3: FinOps Rasyonelleştirmesi – Otomatik Konteyner Boyutlandırma (Right-Sizing)
- **Hedef**: Netflix’in Stratum modelinden esinlenerek Kubernetes kümelerimizde (AKS/EKS) CPU/Bellek kaynaklarının otomatik ayarlanması (*Container Right-Sizing*) mekanizmasını uygulamak.
- **Ekip Kapsamı**: 1 Bulut Mimarı, 3 FinOps/Platform Mühendisi, 2 Kubernetes Geliştiricisi, 1 Performans Uzmanı, 1 Teknik Lider, 1 Ürün Sahibi (~9 kişi).
- **Süre & Kilometre Taşları**:
  - *Ay 1*: Gözlemlenebilirlik sondalarının dağıtımı ve kritik olmayan bir uygulama namespace’inde gerçek tüketim metriklerinin toplanması.
  - *Ay 2*: Yük profillerini analiz eden algoritmanın uygulanması ve konteyner bölümlendirme önerilerinin otomatik üretilmesi.
  - *Ay 3*: Staging ve pre-production ortamlarında otomatik boyutlandırmanın etkinleştirilmesi.
- **Başarı Kriterleri**: Kullanılmayan rezerv bellek ve CPU kaynaklarında en az %20 azalma; yük testleri sırasında hiç *Out Of Memory* (OOM) olayı yaşanmaması.
- **Riskler**: Beklenmeyen yük piklerinde yetersiz kaynak tahsisi riski ➔ Minimum ihlal edilemez güvenlik eşiklerinin (*buffers*) belirlenmesi ve KEDA metrikleriyle entegrasyon.

---
---
### Proje 4: "LLM-as-a-Judge" Modeli ile Sürekli LLM Sapma Değerlendirmesi
- **Hedef**: Bankacılık kullanım durumu (düzenleyici uyumluluk analizi) için üretilen yanıtların kalitesini otomatik olarak değerlendiren bir pipeline dağıtmak ve insan hizalama döngüsü eklemek.
- **Ekip Kapsamı**: 1 Veri/Yapay Zeka Mimarı, 3 Veri Bilimcisi / ML Mühendisi, 2 Backend Geliştiricisi, 2 Uyumluluk Uzmanı, 1 Veri Yönetimi Sorumlusu, 1 Ürün Sahibi (~10 kişi).
- **Süre & Kilometre Taşları**:
  - *Ay 1*: Uyumluluk ekibiyle referans veri setinin ("Gold Dataset") oluşturulması ve değerlendirici modelin seçimi.
  - *Ay 2*: Otomatik değerlendirme pipeline’ının dağıtımı ve doğruluk, uygunluk ve güvenlik metriklerinin kurulması.
  - *Ay 3*: Davranışsal sapmaların simülasyonu ve sistemin uyumsuz yanıtları algılama ve engelleme kapasitesinin doğrulanması.
- **Başarı Kriterleri**: LLM-Hakem ile insan değerlendirmesi arasındaki uyum oranı > %90; halüsinasyonların 2 saniyeden kısa sürede tespiti.
- **Riskler**: Hakem modelinde önyargı veya sapma riski ➔ Uzmanlar tarafından rastgele örneklemelerle düzenli kör denetim.

---
**💬 Tartışmayı Başlatmak İçin Soru:**
Bağlam pencerelerinin aşırı yükünden kaynaklanan maliyet patlaması karşısında, ana modele gönderilen bağlamı katı şekilde sınırlamalı mısınız, yoksa dağıtık çok ajanlı mimarilere büyük yatırım yapmalı mısınız – bunların getirdiği "orchestrasyon vergisi"ne rağmen?
