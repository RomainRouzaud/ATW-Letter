# 🚀 Yapay Zeka Kod Patlamasını Yönetmek, LLM Egemenliği ve Operasyonel Dayanıklılık

Avrupa'nın önde gelen bir bankacılık grubunda mimar olarak, bu hafta çifte bir zorlukla karşı karşıyayız. Bir yandan, yakında yürürlüğe girecek **DORA** düzenlemesi, operasyonel dayanıklılık ve akışlarımızın mutlak kontrolünü zorunlu kılıyor. Diğer yandan, generatif Yapay Zeka dalgası, mühendislik ve yönetişim modelimizi altüst ediyor. Bu hafta, odak noktam üretimdeki Yapay Zeka dinamikleri, kod teslimat döngülerimizin büyüme krizleri ve egemenliğimizi ve dayanıklılığımızı garanti altına almak için yeni altyapı yaklaşımları üzerinde.

## 1. 🔄 BT Sistemi Rasyonelleştirme & Basitleştirme

Mali bir kurum olarak, temellerimizin sağlamlığı tartışılmaz önceliğimiz olmaya devam ediyor.

*   **Gözlemlenebilirlik ve Dinamik Topolojiler:** Netflix, **eBPF** ve Kafka akışlarını birleştirerek büyük ölçekteki hizmet bağımlılıklarını gerçek zamanlı olarak haritalandırma yöntemlerini detaylandırıyor ([Büyük Ölçekte Hizmet Topolojisi Oluşturma](https://netflixtechblog.com/building-service-topology-at-scale-architecture-challenges-and-lessons-learned-f4b792f3f0d8?source=rss----2615bd06b42e---4)). Ana dersleri, büyük olaylar sırasında gözlemlenebilirlik sistemlerinin çökmesini önlemek için reaktif geri basınç (*reactive backpressure*) yönetimi üzerinde yoğunlaşıyor.
*   **Gizlilik Odaklı Tasarım (Zero Trust):** Cloudflare, `pvcli` aracını açık kaynaklı olarak sunuyor ([Gizlilik Proxy CLI'mizi Açık Kaynaklı Hale Getiriyoruz](https://blog.cloudflare.com/open-sourcing-our-privacy-proxy-cli/)). Bu araç, **Oblivious HTTP (OHTTP)** protokolünü benimsemeyi kolaylaştırıyor. Bu protokol, kullanıcı kimliğinin (IP) uygulama isteğinden, güvenilir üçüncü taraf bir röle aracılığıyla ayrılmasını sağlıyor. Anonim işlem mimarilerimiz veya yüksek gizlilik gerektiren telemetri için geleceğin teknolojisi.
*   **Çok Bölgeli Dayanıklılık:** AWS, altyapı dağıtımlarımızın aktif-aktif yüksek kullanılabilirliği için kapsamlı bir rehber sunuyor ([AWS CloudFormation Özel Kaynak Dağıtımı için Çok Bölgeli Dayanıklılık Oluşturma](https://aws.amazon.com/blogs/architecture/building-multi-Region-resiliency-for-AWS-CloudFormation-custom-resource-deployment/)). DynamoDB Global Tables aracılığıyla dağıtık kilitler kullanarak, çok bölgeli altyapı dağıtımlarını yıkıcı eşzamanlı yürütmelerin riskinden koruyorlar.

## 2. 🏗️ Ölçeklenebilir Mimari & Yazılım Mühendisliği

Yapay Zeka modellerinin ve API'lerinin değişkenliği karşısında, InfoQ, kaçınılmaz bir ölçeklenebilir mimari modeli sunuyor: **AI Gateway** ([Yapay Zekanın Değişim Hızını Yönetmek İçin Evrimsel Bir Mimari Modeli](https://www.infoq.com/articles/evolutionary-architecture-pattern/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=Architecture)). Bu bileşen, soyutlama ve bağımsızlaştırma katmanı olarak hareket ediyor. Güvenlik önlemlerini (guardrails), semantik yönlendirmeyi, istek denetlenebilirliğini ve ajan kimlik yönetimini merkezileştirerek iş uygulamalarını etkilemeden çalışıyor.

## 3. 🧠 Veri & Ajan Odaklı AI

Artık üçüncü taraf API'leri üzerinde POC'ler (Proof of Concepts) yapmanın zamanı değil. Büyük bir finans grubu için veri egemenliği, düzenleyici uyumluluk ve maliyet kontrolü zorunlulukları, uçtan uca kontrol edilen mimarilere geçişi gerektiriyor.

*   **Ölçeklenebilir egemen barındırma:** Netflix'in LLM'lerini dahili olarak barındırma deneyimi ([In-House LLM Serving at Netflix](https://netflixtechblog.com/in-house-llm-serving-at-netflix-a5a8e799ea2c?source=rss----2615bd06b42e---4)) altın değerinde bir kaynak. vLLM mimarisi ve Triton Inference Server'a dayanarak, model artefact'larını hizmet altyapısından ince bir şekilde ayırmanın mümkün olduğunu kanıtlıyorlar. Bankalarımız için, açık veya özel modellerimizi kendi özel bulutlarımızda veya hibrit ortamlarda barındırmanın sadece bir güvenlik gereksinimi değil, teknik ve ekonomik olarak uygulanabilir bir seçenek olduğunu gösteriyor.
*   **Orkestrasyon vergisi ve "Human-in-the-Loop":** Karmaşık ajan sistemleri tasarlarken Martin Fowler önemli bir kavram ortaya atıyor: "The Orchestrator's Tax" ([The Orchestrator's Tax](https://martinfowler.com/articles/orchestrator-tax.html)). Alt ajanların kullanımı, sadece görevleri paralelleştirmekle kalmıyor, aynı zamanda ana orkestratörün bağlam penceresini (*context window*) korumaya da hizmet ediyor. Yanlış bir delegasyon, merkezi modeli aşırı yükleyerek, ilgili sonuçları bozabilir ve işlem maliyetlerini (token'lar) patlatabilir. Bu ajanları düzenlenmiş süreçlerimize entegre etmek için AWS tarafından sunulan event-driven ve serverless mimari ([Building a serverless AI assistant at Pelago](https://aws.amazon.com/blogs/architecture/building-a-serverless-ai-assistant-at-pelago-concept-to-care-in-two-weeks/)), kullanıcı deneyimini engellemeden uyumluluğu garanti eden asenkron bir zorunlu insan kontrolü (*Human-in-the-Loop*) nasıl yerleştirileceğini gösteriyor.

## 4. 💻 AI Geliştirici Aracı & Geliştirici Augmentasyonu

Generative AI, yazılım geliştiricilerimizin verimliliğini katlayarak artırma vaadinde bulunurken, Yazılım Yaşam Döngüsü (SDLC) içerisindeki darboğazları kritik şekilde yeniden konumlandırıyor.

```
[AI Öncesi]  Geliştirme (Yavaş) ──> Kod İncelemesi (Hızlı) ──> Dağıtım
[AI İle]    Geliştirme (Aşırı Hızlı) ──> KOD İNCELEMESİ (DARBOĞAZ) ──> Dağıtım
```

*   **"Evet" demenin gerçek maliyeti değişti:** GitHub mühendisliğinin de vurguladığı gibi ([The cost of saying yes has changed](https://github.blog/engineering/the-cost-of-saying-yes-has-changed/)), kodun ilk versiyonunu üretmenin artık hiçbir maliyeti yok. Gerçek maliyet artık uzun vadeli bakım, uyumluluk, güvenlik ve teknik borçtan (Toplam Sahip Olma Maliyeti / *Total Cost of Ownership*) oluşuyor. Proje kapsamının yönetimi evrilmeli: teknik uygulanabilirliği tartışmak yerine, insanların bu AI üretilen kodu sürdürebilme sorumluluğunu ve kapasitesini değerlendirmeliyiz.
*   **Pull Request darboğazı:** Gergely Orosz alarm zillerini çalıyor ([The Pulse: concern about massive increase in code review load](https://blog.pragmaticengineer.com/the-pulse-new-trend-concern-about-massive-increase-in-code-review-load/)): kod yardımcılarının kitlesel benimsenmesi, incelenmesi gereken kod hacminde patlamaya yol açıyor. Kıdemli geliştiriciler, devasa PR'ları incelemekle günlerini geçiriyor, bilişsel yorgunluk ve otomatik onay (*rubber-stamping*) riskiyle karşı karşıya kalıyor. Uber veya Cloudflare gibi şirketler, PR risklerini önceden analiz etmek için AI araçlarını aktif olarak dağıtıyor. Ancak dikkat: kötü AI araçlarının ters etkisine. GitHub, kendi kod inceleme aracını iyileştirme sürecindeki derslerini paylaşıyor ([Better tools made Copilot code review worse](https://github.blog/ai-and-ml/github-copilot/better-tools-made-copilot-code-review-worse-heres-how-we-actually-improved-it/)). Araç, repo genelinde geniş arama yaparak çok fazla bağlam sağladığında, sonsuz analiz döngülerine (*browsing loops*) girerek performansı düştü. AI'yi insan inceleyicisinin hedeflenmiş davranışına (sıkı *diff* analizi) odaklayarak, maliyetleri %20 azaltırken yorumların ilgiliğini önemli ölçüde artırdılar.
*   **Legacy mimarilerin modernizasyonu:** AI, sadece yeni özellikler üretmek için bir fabrika değil, aynı zamanda modernizasyonun da bir kaldıracı. Bun runtime'ının Zig'den Rust'a yeniden yazılmasının vaka çalışması ([The Pulse: What can we learn from Bun’s rapid Rust rewrite with AI?](https://blog.pragmaticengineer.com/the-pulse-what-can-we-learn-from-buns-rapid-rust-rewrite-with-ai/)), AI'nın karmaşık sistemlerin tamamen yeniden yazılmasının ekonomik denklemini kökten değiştirdiğini gösteriyor. Böylece, bellek güvenliği (*memory safety*) sağlayan dillerin benimsenmesi, daha önce yasaklayıcı olan maliyetlerle mümkün hale geliyor.

## 5. 🏦 AI & Bankacılık İş Kolları

**DORA** düzenlemelerinin yakında yürürlüğe girmesi, operasyonel dayanıklılık ve iş akışlarının mutlak kontrolünü zorunlu kılıyor. Bu düzenlenmiş bağlamda, LLM egemenliği ve ajan sistemlerinin uyumluluğu, stratejik öneme sahip konular haline geliyor. Bu, uçtan uca kontrollü mimariler ve tasarım aşamasından itibaren entegre edilmiş insan kontrol mekanizmaları gerektiriyor.

## 🏢 Ölçeklenmiş Gerçek Projeler

*   **Netflix**: vLLM ve Triton Inference Server aracılığıyla büyük ölçekli LLM barındırma, eBPF ve Kafka ile hizmet topolojilerinin dinamik haritalandırması.
*   **GitHub**: Copilot kod inceleme aracının optimizasyonu, AI'ya sağlanan bağlamı azaltarak maliyetleri %20 düşürürken ilgililiği artırdı.
*   **Cloudflare**: PR risklerini önceden analiz etmek için AI araçlarının dağıtımı ve gizlilik koruma teknolojileri (OHTTP) için `pvcli`nin açık kaynak kodlu hale getirilmesi.
*   **AWS**: Pelago'da asenkron Human-in-the-Loop ile serverless AI asistan mimarisi ve CloudFormation dağıtımları için çok bölgeli dayanıklılık.
*   **Uber**: Üretilen kod hacmindeki patlamaya karşı PR risklerini önceden analiz etmek için AI araçlarının kullanımı.

## 🚀 3 Ay İçinde Başlatılacak Pilot Projeler

Bu bilgileri bankacılık grubumuz için somut değere dönüştürmek amacıyla hızlıca uygulanabilir 4 pilot proje önerisi:

### Proje 1: Egemen Kurumsal AI Gateway
- **Hedef**: Harici ve dahili LLM'lerin tüketiminin tek bir geçit üzerinden merkezileştirilmesini, denetlenmesini ve güvenli hale getirilmesini, kritik gecikme (>50ms) eklemeden doğrulamak.
- **Ekip Kapsamı**: ~10 kişi (1 Kurumsal Mimari Uzmanı, 1 SecOps Uzmanı, 2 DevOps Mühendisi, 3 Backend Geliştirici, 1 Veri Mühendisi, 1 Ürün Sorumlusu, 1 Kalite Güvence).
- **Süre & Kilometre Taşları**: Ay 1: Teknik seçim ve temel semantik yönlendirme; Ay 2: Duyarlı verilerin maskelemesi ve denetim izi; Ay 3: 2 pilot uygulama üzerindeki entegrasyon ve yük testleri.
- **Başarı Kriterleri**: Kişisel tanımlayıcı bilgilerin (PII) %100’ünün önceden engellenmesi; Ek gecikme <40ms.
- **Riskler**: Semantik işleme nedeniyle gecikme aşırı yükü. *Azaltma:* Geçitte yerel olarak ultra hafif filtreleme modelleri.

### Proje 2: AI-Assisted Code Guard – Kod İncelemelerinin Otomasyonu
- **Hedef**: Bankacılık güvenlik standartlarına ve *diff* üzerindeki Clean Code uyumuna odaklanan bir AI ajanını entegre ederek kod inceleme yükünü azaltmak.
- **Ekip Kapsamı**: ~10 kişi (1 Kıdemli Geliştirici, 1 Yazılım Mimarı, 4 Kıdemli Geliştirici, 1 AppSec Mühendisi, 1 DevOps Mühendisi, 1 PO, 1 Kalite Güvence).
- **Süre & Kilometre Taşları**: Ay 1: Kritik kodlama kurallarının tanımlanması ve ajan yapılandırması; Ay 2: Git platformuna otomatik yorumlar için entegrasyon; Ay 3: 3 pilot ekipte dağıtım ve prompt ayarlamaları.
- **Başarı Kriterleri**: PR onay süresinin %30 oranında azaltılması; AI yorumlarının ilgili olma oranı >%80.
- **Riskler**: Geliştiricilerin yanlış pozitiflere karşı direnci. *Azaltma:* Başlangıçta sadece gerçekçi kural seti ile sınırlı kapsam.

### Proje 3: eBPF ile Dinamik Zero-Trust Haritalama
- **Hedef**: Mikroservis topolojilerini gerçek zamanlı olarak görüntülemek ve uygulama kodunu değiştirmeden yetkisiz akışları tespit etmek.
- **Ekip Kapsamı**: ~10 kişi (1 Altyapı/Ağ Mimarı, 3 Platform/Kubernetes Mühendisi, 2 SecOps Uzmanı, 2 SRE, 1 Backend Geliştirici, 1 PO).
- **Süre & Kilometre Taşları**: Ay 1: Üretim dışı kümede eBPF ajanlarının dağıtımı; Ay 2: Akışların toplanması ve dinamik topoloji oluşturma; Ay 3: Olay simülasyonları ve otomatik karşı basınç doğrulaması.
- **Başarı Kriterleri**: Servisler arası iletişimin %100’ünün otomatik tespiti; CPU yükü <%1.5.
- **Riskler**: Güvenlik ekiplerinin kernel araçlarına karşı direnci. *Azaltma:* eBPF’nin salt okunur garantileri ve güvenlik ekiplerinin erken dahil edilmesi.

### Proje 4: Legacy Mikroservisin Güvenli Sürüme Modernizasyonu
- **Hedef**: Kritik bir legacy bileşenin modern bir dile (Rust/Java 21) AI yardımıyla taşınmasının hızını değerlendirmek ve bellek güvenliğini artırmak.
- **Ekip Kapsamı**: ~10 kişi (1 Uygulama Mimarı, 4 Geliştirici, 2 Kalite Güvence Mühendisi, 1 DevOps, 1 Güvenlik Uzmanı, 1 PO).
- **Süre & Kilometre Taşları**: Ay 1: Bileşenin izole edilmesi ve otomatik test altyapısı; Ay 2: AI destekli yeniden yazım; Ay 3: Fark testleri ve "Shadow" modunda dağıtım.
- **Başarı Kriterleri**: Geriye dönük uyumluluk test kapsamı %100; CPU/Bellek kaynaklarının en az %40 oranında azaltılması; Taşıma süresinin yarıya indirilmesi.
- **Riskler**: AI tarafından eklenen ince mantık hataları. *Azaltma:* Eski ve yeni sistemde paralel olarak uçtan uca testlerin yürütülmesi.

---
**💬 Tartışmayı Başlatmak İçin Soru:** Kuruluşunuz, AI tarafından üretilen Pull Request hacmindeki artışla nasıl başa çıkıyor? AI destekli inceleme veya AI Gateway dağıtımı gibi adımlar attınız mı?
