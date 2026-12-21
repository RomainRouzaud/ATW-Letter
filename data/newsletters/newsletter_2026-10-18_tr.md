# 🚀 AI Ajanlarını, Bulut FinOps ve BT Sistemlerinin Aktif Dayanıklılığını Yönetmek

Bu hafta, teknoloji sektörü ve büyük bankacılık aktörlerinin deneyim paylaşımları, endüstriyel olgunluğa ulaşmanın kaçınılmaz olduğunu gösteriyor: artık izole deneylerin zamanı değil, karmaşıklık ve maliyetlerin kontrol altına alınması gerekiyor. AI ajanları yazılım üretimini yeniden tanımlarken, "orkestrasyon vergisi" ve modellerin bilişsel aşırı yükü riskini beraberinde getiriyor; bu riskleri katı mimari kalıplar ile sınırlamak gerekiyor. Aynı zamanda, donanım sadelikçiliği ve bulut ortamlarının aktif yönetimi, BT sistemlerimizin egemenliği ve mali sürdürülebilirliği için zorunlu hale geliyor.

## 1. 🔄 BT Sistemlerinin Rasyonelleştirilmesi ve Basitleştirilmesi

Büyük dönüşümlerin klasik tuzağı, dijital "saf oyuncularının" uygulamalarını kopyalamak istemek, ancak şirketin düzenleyici kısıtları ve teknolojik mirasına uygun bir yönetim modeli oluşturamamaktır.

*   **"Cloud Native Cargo Cult" Yanılgısını Aşmak:** Gregor Hohpe, [*The digital grass isn’t greener. It isn’t grass.*](https://architectelevator.com/transformation/digital-grass-greener/) başlıklı yazısında, dijital dünyanın sadece optimize edilmiş kurallara göre değil, temel maliyet yapıları ve operasyonel modellere göre işlediğini vurguluyor. Bir banka grubu için BT sistemini basitleştirmek, Big Tech'in süreçlerini körü körüne kopyalamak değil, düzenleyici gerçekliğine uygun bir modernizasyon yol haritası tasarlamaktır.
*   **Donanım Sadelikçiliği ve FinOps Verimliliği:** Cloudflare ekipleri, [*Saving another 100TB of RAM with math (and Rust)*](https://blog.cloudflare.com/saving-100-tb-of-ram-with-math/) ve [*How we saved 100 terabytes of memory by optimizing 1.1.1.1’s DNS cache*](https://blog.cloudflare.com/dns-cache-memory-optimization-1111/) makalelerinde, temel algoritmaların (tutarlı karmala) gözden geçirilmesi ve Rust gibi güvenli dillerin kullanımının, bellek ayak izini büyük ölçüde azaltırken verimi artırdığını gösteriyor. Netflix ise [*A Tale of Two Flink Autoscalers*](https://netflixtechblog.com/a-tale-of-two-flink-autoscalers-e9f6a1b1492b?source=rss-c3aeaf49d8a4------2) başlıklı yazısında, 30.000 veri akışı işinin maliyetini kontrol altına almak için özel çözümlerden Apache Flink'in yerleşik otomatik ölçeklendirme özelliğine geçişini anlatıyor.
*   **Egemenlik ve Aktif Dayanıklılık:** AWS, çoklu bulut dağıtımlarını çerçevelemek için [*AWS Digital Sovereignty Lens*](https://aws.amazon.com/blogs/architecture/announcing-the-aws-digital-sovereignty-well-architected-lens/) adını verdiği araçla düzenleyici mimarilerin değerlendirilmesini resmileştiriyor. Microsoft Azure ise [*Your architecture diagram is not your resilience*](https://azure.microsoft.com/en-us/blog/your-architecture-diagram-is-not-your-resilience/) başlıklı yazısında, dayanıklılığın statik bir şema değil, sürekli doğrulanması gereken dinamik bir özellik olduğunu, özellikle de AI hizmetlerine bağımlı işlem zincirlerinde bu durumun önemini vurguluyor.

## 2. 🏗️ Ölçeklenebilir Mimari ve Yazılım Mühendisliği

AI destekli kod üretiminin hızlanması, yazılım mühendisliğindeki darboğazı, mühendislikten çok arbitraj, entegrasyon ve kod inceleme aşamalarına kaydırıyor.

*   **"AI Gateway" Mimari Kalıbı olarak:** InfoQ, [*An Evolutionary Architecture Pattern for Managing AI’s Pace of Change*](https://www.infoq.com/articles/evolutionary-architecture-pattern/) başlıklı makalesinde, LLM bağımlılıklarını AI Gateway'ler (AI Geçitleri) arkasında izole etmeyi öneren evrimsel bir mimari kalıbını öne sürüyor. Bu kalıp, semantik yönlendirmeyi, FinOps kota yönetimini ve denetlenebilirliği merkezi hale getirerek altta yatan iş uygulamalarını yeniden mimarlamaya gerek kalmadan entegre edilebiliyor.
*   **Ajan Protokollerinin Standartlaştırılması:** AWS, Model Context Protocol'ün geçişini [*MCP went stateless*](https://aws.amazon.com/blogs/architecture/mcp-went-stateless-is-your-aws-mcp-server-deployment-well-architected/) başlıklı yazısında belgeliyor ve oturum durumu depolamasını kaldırarak MCP sunucularının yatay ölçeklenebilirliğini kolaylaştırıyor. Cloudflare ise [*Cloudflare Workers Accept Inbound TCP with gRPC*](https://www.infoq.com/news/2026/08/workers-inbound-tcp-grpc/) ile yüksek performanslı bağlam çözümünü sunuyor.

## 3. 🧠 Veri & Ajan Odaklı AI

Basit LLM sarmalayıcılarından özerk ajan mimarilerine geçiş, veri katmanının ve erişim kontrol mekanizmalarının derinlemesine gözden geçirilmesini gerektiriyor.

*   **Orkestratör Vergisi & Kademeli Özerklik:** Martin Fowler, [*The Orchestrator's Tax*](https://martinfowler.com/articles/orchestrator-tax.html) adlı makalesinde, alt ajanların değerinin öncelikle orkestratörün bağlam penceresini korumada yattığını açıklıyor. AWS, [*Closing the AI agent trust gap with graduated autonomy*](https://aws.amazon.com/blogs/architecture/closing-the-ai-agent-trust-gap-with-graduated-autonomy/) adlı çerçevesiyle, ajanlara ölçülen güvenilirlik düzeylerine göre dinamik olarak izinler atayan bir yaklaşım sunuyor.
*   **Bağlamsal Geri Çağırma & GraphRAG:** Geleneksel vektör veritabanları, karmaşık ağ analizlerinde (dolandırıcılık, KYC, AML) sınırlara ulaşıyor. Neo4j (*[What is contextual retrieval?](https://neo4j.com/blog/agentic-ai/contextual-retrieval/)* ) ve AWS (*[Intuitive risk investigation with Amazon Neptune](https://aws.amazon.com/blogs/database/intuitive-risk-investigation-with-amazon-neptune-and-linkurious-enterprise/)* ) bilgi grafikleriyle RAG’ın (GraphRAG) birleştirilmesinin, AI ajanlarının kararlarının izlenebilirliğini nasıl sağladığını gösteriyor.

## 4. 💻 Ajan Geliştirici & Geliştirici Augmentasyonu

AI tarafından kod üretiminin hızlanması, yazılım mühendisliğinin darboğazını kod inceleme ve doğrulama aşamalarına kaydırıyor.

```
[ AI Tarafından Üretilen Kod (Hacim ↗) ] ──> [ Darboğaz: Kod İncelemeleri ]
                                                 │
                                                 ▼
                  [ AI Gateway / Pattern Facade ] ──> [ Denetim & Semantik Koruma Mekanizmaları ]
```

*   **Kod incelemesinin darboğazı:** GitHub Engineering (*[The cost of saying yes has changed](https://github.blog/engineering/the-cost-of-saying-yes-has-changed/)* ve *[Better tools made Copilot code review worse](https://github.blog/ai-and-ml/github-copilot/better-tools-made-copilot-code-review-worse-heres-how-we-actually-improved-it/)* ) ile The Pragmatic Engineer (*[The Pulse: concern about massive increase in code review load](https://blog.pragmaticengineer.com/the-pulse-new-trend-concern-about-massive-increase-in-code-review-load/)* ), AI’nın DevSecOps döngüsüne etkisini analiz ediyor. Kod üretmenin artık bir maliyeti yok; maliyet artık sahiplik, bakım ve uyumlulukta yatıyor. İnsan inceleyicilerinin doygunluğunu önlemek için yönetim, risk profilleme ve katı bağlam bölümlendirmesine dayanmalıdır.

## 5. 🏦 AI & Bankacılık İş Süreçleri

Düzenlemelerin sıkı olduğu sektörümüzde, AI doğrudan finansal hesaplamalar yapamaz; kontrolsüz bırakılamaz.

*   **Melezleştirme: Olasılıksal AI ve Deterministik Hesaplamalar:** Capital One, [*Beyond the hallucination: Why AI needs deterministic math*](https://medium.com/capital-one-tech/beyond-the-hallucination-why-ai-needs-deterministic-math-aa9c448479ab) adlı makalesinde, olasılıksal modelleri mutlak matematiksel kesinlik sağlayan deterministik "sarmalayıcılar" içinde kapsayan melez bir mimari sunuyor.

## 📊 Haftanın Teknik İnfografisi

![Multi-region disaster recovery for Amazon API Gateway WebSocket APIs](https://d2908q01vomqb2.cloudfront.net/fc074d501302eb2b93e2554793fcaf50b3bf7291/2026/10/12/ARCHBLOG-1349-1-2.png)

### Mimari Analizi:
Bu infografik, AWS Architecture tarafından kaleme alınan [*Multi-region disaster recovery for Amazon API Gateway WebSocket APIs*](https://aws.amazon.com/blogs/architecture/multi-region-disaster-recovery-for-amazon-api-gateway-websocket-apis/) adlı makaleden alınmıştır ve **çoklu bölge Felaket Kurtarma Planı (FKP) için durumlu (stateful) WebSocket API’ları**na yönelik bir deseni sunmaktadır.

*   **Çözülen Mimari Zorluk:** REST API’lerin aksine, WebSocket bağlantılarında kalıcı oturum durumu korunur. Bölgesel bir arızada, trafiğin yönlendirilmesinin yanı sıra uygulama durumu da senkronize edilmelidir.
*   **Ana Bileşenler:**
    1. **Yönlendirme & Sağlık Kontrolü:** Amazon Route 53, birincil bölgeyi (`us-east-1`) EventBridge ve CloudWatch aracılığıyla Canary Sağlık Kontrolleri ile izler.
    2. **Serverless Çalıştırma Katmanı:** İş mantığını izole etmek için API Gateway WebSocket, AWS Lambda ile entegre edilir.
    3. **Veri Çoğaltma:** DynamoDB Global Tables, ikincil bölgeye (`us-west-2`) saniyenin altında gecikmeyle asenkron çoklu bölge çoğaltma sağlar.
*   **Bankamız İçin Çıkarım:** Bu desen, gerçek zamanlı bankacılık platformlarımızda (işlem bildirimleri, ticaret, güvenli mesajlaşma) sıfıra yakın RTO/RPO gerektiren senaryolarda doğrudan uygulanabilir ve fiziksel altyapı yönetiminin karmaşıklığını ortadan kaldırır.

## 🗺️ Haftanın Stratejik Haritası (Wardley Map)

![Wardley Map - Stratejik Bileşenlerin Konumlandırılması](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiu57QR02tkbGRD-7d7sxw-sOXmZ6NYJ5jBvbBnzSSUugQx-Asn5OhFI-P3TU0VSd5ldgb4JcnOEvEIe9NzYA99VkgY-hr7MQeSGMX15R82NMdpwou7Jy48E-48MLqnw6IOto2-DQCQ829Ta_XB9igN6KAkyE8TqfPmWYhXBy7S2-nt8ymYxcv83Q/w400-h236/Map02.png)
*Orijinal Kaynak: [Simon Wardley (Gardeviance)](https://blog.gardeviance.org/2024/02/a-good-enough-map.html)*

### Haritanın Stratejik Analizi:

1.  **Dikey Eksen (Değer Zinciri):** Üstte görünür kullanıcı ihtiyaçlarından, altta görünmez altyapı bileşenlerine kadar uzanır.
2.  **Yatay Eksen (Evolüsyon):** Teknolojik konumlandırmanın analizi (*Genesis -> Custom-Built -> Product/Service -> Commodity/Utility*).
3.  **Kurumsal AI İçin Stratejik Çıkarımlar ve Hareketler:**
    *   **LLM’lerin ve Compute’un Emtialaşması:** Çıkarsama altyapısı (GPU, vLLM konteynerleri, ham LLM API’leri) hızla *Commodity/Utility* aşamasına doğru kaymaktadır. Aşırı egemenlik gerektiren durumlar hariç, kendi düşük seviyeli çıkarsama motorunu geliştirmenin rekabet avantajı yoktur.
    *   **AI Gateway’lerin Ürüne Dönüşmesi:** Semantik yönlendirme, bağlam kontrolü ve denetlenebilirlik bileşenleri *Custom-Built* aşamasından çıkıp raf ürünlerine (örn: Microsoft Foundry, Cloudflare AI Gateway) dönüşmektedir.
    *   **Örgütsel Atalet:** Banka için gerçek farklılaştırıcı değer, değer zincirinin üst katmanında yatmaktadır: **iş veri modellerinin kalitesi, ontolojiler (GraphRAG) ve ajan otonomisinin kontrol mantığı**. Alt seviye orkestrasyon katmanını özel olarak kodlamak, ortaya çıkan standartlar karşısında kaynak israfıdır.

## 🚀 3 Ay İçinde Başlatılacak Pilot Projeler

Bu öğretileri teknoloji yol haritamıza entegre etmek amacıyla, bu çeyrekte başlatılabilecek 3 pragmatik pilot proje aşağıda sunulmaktadır.

### Proje 1: AI Gateway & FinOps Kontrol Düzlemi (LLM Modelleri İçin)
*   **Hedef**: Mülkiyet sahibi ve açık kaynak LLM'lere yönelik token akışlarını yakalamak, denetlemek ve düzenlemek üzere merkezi bir AI arayüzü uygulamasının geçerliliğini doğrulamak.
*   **Ekip Kapsamı**: ~10 kişi (1 Baş Mimari Sorumlusu, 2 DevOps/Platform Mühendisi, 3 Backend Mühendisi (Go/Python), 1 FinOps Uzmanı, 1 SecOps Sorumlusu, 1 Ürün Sahibi, 1 Otomasyon QA Mühendisi).
*   **Süre & Kilometre Taşları**:
    *   *Ay 1:* Yönlendirme proxy'sinin (örn: AI Gateway) dağıtımı ve Azure OpenAI / AWS Bedrock ile entegrasyon.
    *   *Ay 2:* Gerçek zamanlı bütçe sınırlama kurallarının (uygulama bazlı rate-limiting) ve PII/DLP maskelemenin uygulanması.
    *   *Ay 3:* Dinamik geçiş testleri (Açık ağırlıklı modellere Smart Model Routing) ve FinOps panosu.
*   **Başarı Kriterleri**: Tüm LLM isteklerinin %100 denetlenmesi ve PII sızıntısının önlenmesi; Akıllı yönlendirme ile token maliyetlerinde %20 azalma.
*   **Riskler**: Proxy tarafından eklenen gecikme (Önlem: Proxy'nin Edge barındırması ve tekrarlayan yanıtların semantik önbelleğe alınması).

---

### Proje 2: KYC Uyumluluk Ajanları İçin Kademeli Özerklik Çerçevesi
*   **Hedef**: "Graduated Autonomy" mimarisini doğrulamak; böylece bir AI ajanının, güven puanına göre dinamik olarak haklarını ayarlayarak KYC düzenleyici kontrollerini yürütmesine olanak sağlamak.
*   **Ekip Kapsamı**: ~10 kişi (1 Çözüm Mimarı, 2 AI/LLM Mühendisi, 2 Backend Mühendisi (Java/Spring), 1 Veri Mühendisi (Graph Veritabanları), 1 Uyumluluk/KYC İş Uzmanı, 1 SecOps, 1 Ürün Sahibi, 1 QA Mühendisi).
*   **Süre & Kilometre Taşları**:
    *   *Ay 1:* Karar kurallarının modellenmesi (örn: Cedar güvenlik politikası motoru) ve yürütme kum havuzu.
    *   *Ay 2:* Finansal hesaplamalar için deterministik wrapper'ların entegrasyonu ve GraphRAG (Amazon Neptune/Neo4j) ile bağlantı.
    *   *Ay 3:* İnsan-döngüye-dahil (HITL) yükseltme döngüsünün dağıtımı ve davranışsal uyum denetimi.
*   **Başarı Kriterleri**: Tam özerklikle yetkisiz hiçbir eylem yürütülmemesi; Basit KYC dosyalarının işlenme süresinde %35 azalma.
*   **Riskler**: Ajanın düzenleyici kriterler hakkında halüsinasyon yaşaması (Önlem: Herhangi bir karardan önce katı deterministik fonksiyonlarla zorunlu doğrulama).

---
### Proje 3: Bağlam Filtresi ve Koruyucularla Desteklenen Kod İnceleme
*   **Hedef**: Pull Request'lerin darboğazını, insan onayından önce gürültüyü ortadan kaldırmak üzere hedeflenmiş bir kod inceleme ajanını (kesin diff üzerinden) entegre ederek çözmek.
*   **Ekip Kapsamı**: ~10 kişi (1 Teknik Lider / Mühendislik Mimarı, 4 Kıdemli Geliştirici (Java / TypeScript), 2 DevOps/CI-CD Mühendisi, 1 DevSecOps Mühendisi, 1 Ürün Sahibi, 1 Agile Koç).
*   **Süre & Kilometre Taşları**:
    *   *Ay 1:* Bağlam bölümlendirme kurallarının tanımlanması (diff üzerinden kapsamlandırma) ve GitHub Copilot kalıplarına göre gereksiz talimatların kaldırılması.
    *   *Ay 2:* CI/CD zincirine (GitHub Actions / GitLab CI) entegrasyon ve PR'ların otomatik risk puanlaması.
    *   *Ay 3:* Geliştirici Deneyimi (DevEx) ölçümü ve üretilen yorumların kabul oranının analizi.
*   **Başarı Kriterleri**: Pull Request'lerin döngü süresinde %25 azalma; Kabul testleri sırasında kalite düşüşünün saptanmaması.
*   **Riskler**: Geliştiriciler tarafından kör onay ("rubber-stamping") (Önlem: Yüksek riskli PR'larda inceleyiciden açık açıklama zorunluluğu).

---
**💬 Tartışmayı Başlatmak İçin Soru:**
AI tarafından üretilen kod miktarındaki büyük artış ve çoklu ajan mimarilerinin karmaşıklığı karşısında, kuruluşunuz kod inceleme darboğazını ve LLM maliyet kontrolünü nasıl yönetiyor?
