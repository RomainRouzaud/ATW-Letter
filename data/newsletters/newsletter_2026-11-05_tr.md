# 🚀 Teknoloji İzleme #124: Ajan Mimarisi ve Artırılmış Mühendislik Çağı

Bu hafta, teknoloji izleme çalışması, uygulamalarımızda büyük bir dönüşümün altını çiziyor: deneysel "sohbet tabanlı" yaklaşımlardan **endüstriyel ajan mühendisliğine** geçiyoruz. Odak noktası artık sadece kod üretimi değil, yönetişim, birim maliyeti (FinOps) ve karmaşık sistemlerdeki bağımlılık zincirlerinin kontrolü.

## 1. 🔄 BT Sisteminin Rasyonelleştirilmesi ve Basitleştirilmesi

Netflix ve Cloudflare'ın deneyimlerinden çıkarılan temel ders açık: performans, basitliğin bir fonksiyonudur. Cloudflare, algoritmik optimizasyonlar (Rust'taki *consistent hashing*) sayesinde 100 TB RAM tasarrufu sağlarken, Netflix, topluluk tabanlı açık kaynak standartlarına geçmek üzere Flink otomasyon sistemlerini yeniden değerlendiriyor. Büyük bir banka grubu için bu, özel bileşenlerin çoğalmasından kaçınmanın ("build vs adopt") ve sağlam, standartlaştırılmış temeller üzerine odaklanmanın önemini vurguluyor.

- [Cloudflare'da Bellek Optimizasyonu](https://blog.cloudflare.com/saving-100-tb-of-ram-with-math/)
- [Netflix'te Apache Flink Otomasyonu](https://netflixtechblog.com/a-tale-of-two-flink-autoscalers-e9f6a1b1492b)

## 2. 🏗️ Ölçeklenebilir Mimari ve Yazılım Mühendisliği

**AI Gateways** ve **Model Context Protocol (MCP)** konuları, mimarimiz için temel önem taşıyor. Bu desenler, AI modellerini uygulamalarımızdan ayırarak, denetim, uyumluluk ve güvenlik için tek bir kontrol noktası sunuyor. MCP protokolü için *stateless* mimarilere geçiş, serverless dağıtımlarımız (AWS Lambda, Bedrock) için karmaşık oturum yönetimi olmadan yatay ölçeklenebilirlik sağlayan kilit bir fırsat.

- [AI Gateway ve Ölçeklenebilir Mimari](https://www.infoq.com/articles/evolutionary-architecture-pattern/)
- [MCP ve Stateless Mimari](https://aws.amazon.com/blogs/architecture/mcp-went-stateless-is-your-aws-mcp-server-deployment-well-architected/)

## 3. 🧠 Veri ve Ajan Tabanlı AI

Veri hala yakıt olmaya devam ediyor, ancak artık yapısı ajanların ihtiyaçları tarafından belirleniyor. **GraphRAG** (Amazon Neptune gibi grafik tabanlı veritabanlarının LLM'ler ile birleştirilmesi) üzerine geri bildirimler, iş modelleme çabalarında %90'a varan azalmalar gösteriyor. LLM'leri katı ontolojilere dayandırarak, halüsinasyon riskini ortadan kaldırıyor ve KYC/AML süreçlerimizde gereken düzenleyici uyumluluğu garantiliyoruz.

- [MUFG Bank: Modellemede %90 Kazanç](https://aws.amazon.com/blogs/database/how-mufg-bank-aims-to-cut-flowchart-work-by-up-to-90-with-ontology-grounded-ai-on-amazon-neptune-and-amazon-bedrock/)
- [Bağlamsal Geri Çağırma ve GraphRAG](https://neo4j.com/blog/agentic-ai/contextual-retrieval/)

## 4. 💻 Geliştirici Ajan ve Artırılmış Geliştirici

**Artırılmış yazılım mühendisliği** çağına giriyoruz. Ajanlar artık sadece giriş yardımcıları değil, orchestratörler (örn: Claude Code, Qodo).

- **Verimlilik Paradoksu**: GitHub Copilot (Java SDK'sı aracılığıyla) veya Cursor gibi araçlar, çalışmanın doğasını değiştiriyor. Darboğaz, kodlamadan kod incelemesine kaydı.
- **Yönetişim ve Güvenlik**: Ajanlar tarafından otomatikleştirilen incelemeler ve testler (örn: Google Mantis) artık zorunlu hale geldi. Bununla birlikte, *Becerilerde Gerileme* (*Skill Decay*) konusunda uyanık olmalıyız: insan, mimari yapıyı onaylayan "pilot" olmaya devam etmelidir.
- **Altyapı**: GitHub ve Anthropic, ajanların "sürekli kod ürettiği" senaryoları desteklemek üzere sürüm kontrolünü yeniden tanımlıyor, depoları kilitlemeden.

- [GitHub Copilot Java SDK](https://github.blog/engineering/using-the-github-copilot-sdk-for-java/)
- [JetBrains ile Geliştirici Ajan Yönetişimi](https://blog.jetbrains.com/ai/2026/11/livestream-scaling-agentic-development-with-air-governance/)

## 5. 🏦 AI & Bankacılık Meslekleri

Düzenleyici bir sektör olan bankacılıkta, **agentik AI** benimsenmesi, uyumluluk ve yönetişim konularında özel zorluklar ortaya çıkarmaktadır. MUFG Bank örneği, LLM'lerin katı ontolojilere dayandırılmasının, KYC/AML süreçlerinde gerekli düzenleyici uyumluluğu nasıl sağladığını ve iş modelleme çabalarını radikale indirdiğini göstermektedir. Büyük bir banka grubu için bu, özel bileşenlerin çoğalmasından kaçınmanın ve sağlam, standartlaştırılmış temellere odaklanmanın önemini vurgulamaktadır.

---

## 📊 Haftanın Teknik İnfografisi

![AI Modellerinin Deterministik Testlerle Doğrulanmasının Analizi (Google Cloud/Vertex AI)](https://cdn-images-1.medium.com/max/1024/1*L-sfIHDoKW1COd8Dyq7Pkg.png)

*Kaynak: [Google Cloud Community - A New Model Is Not an Upgrade Until Your Evals Say So](https://medium.com/google-cloud/a-new-model-is-not-an-upgrade-until-your-evals-say-so-3bdd72d1d97e)*

**Analiz**: Bu şema, yeni LLM'lerin entegrasyonunda **deterministik testlerin** (Pydantic şemaları ve uyumluluk testlerine dayalı) kritik önemini göstermektedir. Şemanın düzeltilmesinden önce iş beklentilerine uyum oranı düşüktü; düzeltilmesinden sonra performans keskin bir şekilde arttı.
**Operasyonel Ders**: Üretime **herhangi bir agent** dağıtmadan önce yapısal test bataryası (canary testler, şema kontrolü) uygulanmalıdır. Bir bankada, bir agentin işlem dosyası formatını yanlış ürettiği durum, kritik bir risktir.

---

## 🗺️ Haftanın Stratejik Haritası (Wardley Map)

![Wardley Haritası - Uygulama Yığınının ve Serverless'in Evrimi](https://cdn-images-1.medium.com/max/1024/1*-oZD4wPJkqOPQbuLPSCF0Q.jpeg)

*Kaynak: [Simon Wardley — On playing chess (Wardley Maps Publication)](https://medium.com/wardleymaps/on-playing-chess-2634b825dbac)*

**Analiz**: Bu harita, yazılım mühendisliğinin **yerçekiminin tersine çevrilmesini** ortaya koymaktadır: hesaplama ve çalışma zamanı, **Serverless** ve yönetilen platformlar aracılığıyla kamu faydası (*Commodity/Utility*) haline geldikçe, altyapı geliştiriciler için tamamen görünmez hale gelmektedir. Tarihsel olarak *Yak Shaving* (sunucu yapılandırması, OS yamaları, kapasite planlaması) için harcanan zaman, doğrudan iş mantığına odaklanmaya dönüşmektedir.
**Stratejik Hareket**: Geliştirici agentlerin ortaya çıkışıyla, kod üretimi kendisi de endüstriyel bir **commodity** haline gelmeye başlamaktadır. Mühendisin katma değeri artık kod satırları yazmakta değil, değer zincirinin zirvesine yükselmektedir: **agent akışlarının orkestrasyonu**, bağlamsal güvenlik ve BT sisteminin genel dayanıklılığı.

---
---
## 🚀 3 Ay İçinde Başlatılacak Pilot Projeler

### Proje 1: Yönetilen Geliştirici Agent Pilotu
- **Hedef**: Air Governance kullanarak maliyetleri izlemek üzere bir **agentik IDE** (Cursor/Continue tipi) kullanımını eski bir depoda doğrulamak.
- **Ekibin Kapsamı**: 10 kişilik 1 ekip.
- **Süre & Kilometre Taşları**: A1 (Kurulum/Politika), A2 (Basit bakım görevleri), A3 (Verimlilik ölçümü).
- **Başarı Kriterleri**: Hata ayıklama süresinde %20 azalma, token bütçesine uyum.
- **Riskler**: Becerilerin gerilemesi, token maliyetlerinde kontrolsüz sapma.

### Proje 2: Uyumluluk için GraphRAG Pilotu
- **Hedef**: Amazon Neptune üzerinden KYC belgelerinden **UBO (Nihai Yararlanıcı)** çıkarma işlemlerini otomatikleştirmek.
- **Ekibin Kapsamı**: Veri Mühendisi, Veri Bilimcisi, Uyumluluk Uzmanı.
- **Süre & Kilometre Taşları**: 3 ay (ontoloji tasarımı, Neptune entegrasyonu, uyumluluk testleri).
- **Başarı Kriterleri**: Manuel analize göre %95+ doğruluk.
- **Riskler**: Kaynak veri kalitesi, GDPR düzenleyici uyumluluğu.

### Proje 3: AI Gateway Pilotu
- **Hedef**: Tüm LLM çağrılarını maliyetleri ve içeriği izlemek üzere merkezi bir **Gateway** üzerinden yönlendirmek.
- **Ekibin Kapsamı**: Mimari Uzman, Operasyonlar.
- **Süre & Kilometre Taşları**: A1 (Çözüm seçimi), A2 (Dağıtım), A3 (Uygulama entegrasyonu).
- **Başarı Kriterleri**: Tüm isteklerin %100 görünürlüğü, token başına maliyetin kontrol altında tutulması.
- **Riskler**: Ek gecikme, gateway sağlayıcısına bağımlılık.

## 🏢 Gerçek Dünya Projeleri Ölçekleniyor

1. **MUFG Bank (Rasyonalizasyon)** :
   - **Proje**: Küresel operasyonel akışların standartlaştırılması için Ontology-grounded AI (Amazon Neptune/Bedrock).
   - **Sonuç**: Süreç belgelendirme süresinde %90 azalma (11 günden 1 güne). [Referans: AWS Database Blog](https://aws.amazon.com/blogs/database/how-mufg-bank-aims-to-cut-flowchart-work-by-up-to-90-with-ontology-grounded-ai-on-amazon-neptune-and-amazon-bedrock/)

2. **Netflix (Ölçeklenebilir Mimari)** :
   - **Proje**: Stratum Resource Tuner (Otomatik Right-Sizing).
   - **Sonuç**: Konteyner kaynaklarının otomatik optimize edilmesiyle çalıştırma maliyetlerinde keskin düşüş. [Referans: Netflix Tech Blog](https://netflixtechblog.medium.com/netflix-stratum-media-processing-automated-container-right-sizing-ddf9aa68a801)

3. **Capital One (Veri & Agentic AI)** :
   - **Proje**: Kod üzerinde güvenilir akıl yürütme için ajan sistemlerinin dağıtımı.
   - **Sonuç**: FinRT gibi araçlarla yazılım yaşam döngüsünde güvenliğin endüstriyelleştirilmesi. [Referans: Capital One Tech](https://medium.com/capital-one-tech/advancing-safe-agentic-ai-asks-symposium-highlights-bbba40b19784)

4. **Dynata (Geliştirici Augmentasyonu)** :
   - **Proje**: Kiro IDE ile birleştirilmiş AI-DLC metodolojisi.
   - **Sonuç**: Jira/Confluence belgelendirmesi ile kod arasındaki sıkı entegrasyon sayesinde karmaşık özelliklerin 1 sprintte teslimi (önceden 4 sprint). [Referans: AWS Architecture Blog](https://aws.amazon.com/blogs/architecture/how-dynata-scaled-ai-across-the-development-lifecycle-with-ai-dlc-and-kiro-ide/)

---

**💬 Tartışmayı başlatmak için soru:** Yarının katma değerimizin, kodu yazan ve doğrulanmasını sağlayan ajanları koordine etme yeteneğinde olup olmadığını kabul etmeye hazır mıyız?
