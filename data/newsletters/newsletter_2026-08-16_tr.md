# 🚀 Yapay Zeka Kodu Yönetişimi ve Teknik Egemenlik: Üretken Patlamayı Yönetmek

Bu hafta, teknoloji izleme çalışmaları, bankacılık kuruluşlarımız için büyük bir paradoks ortaya koyuyor: Yapay zekâ tarafından kod üretiminin olağanüstü hızlanması, mühendislik darboğazlarını doğrulama, güvenlik ve uzun vadeli bakım yönlerine kaydırıyor. Acenteli mimariler, kontrol geçitleri ve bulut altyapılarının dayanıklılığı arasında, yenilik ile düzenleyici uyumluluğu uzlaştırmak için kilit dersler burada.

## 1. 🔄 BT Sisteminin Rasyonelleştirilmesi ve Basitleştirilmesi

Teknolojik temellerimiz, özellikle düzenlemelerin kusursuz bir dayanıklılık talep ettiği göz önüne alındığında, sağlam ve gözlemlenebilir kalmalıdır.

* **eBPF ile Dinamik Hizmet Topolojisi:** [Netflix Tech Blog](https://netflixtechblog.com/building-service-topology-at-scale-architecture-challenges-and-lessons-learned-f4b792f3f0d8), eBPF ve Kafka aracılığıyla büyük ölçekte hizmet bağımlılıklarını haritalandırma yöntemini paylaşıyor ve büyük olaylar sırasında gözlemlenebilirlik araçlarının çökmesini önlemek için reaktif karşı basınç yönetiminin önemini vurguluyor.
* **Sıfır Güven Güvenliği & Gizlilik:** [Cloudflare, pvcli'yi açık kaynaklıyor](https://blog.cloudflare.com/open-sourcing-our-privacy-proxy-cli/), Oblivious HTTP (OHTTP) protokolünü hata ayıklamak için bir CLI aracı; bu, çağrıyı yapanın kimliğinin istek doğasıyla ilişkilendirilememesini garanti eden, geleceğin standartlarından biri ve harici entegrasyonlarımız için ideal.
* **Çok Bölgeli Aktif-Aktif Dayanıklılık:** [AWS, mimari rehberi sunuyor](https://aws.amazon.com/blogs/architecture/building-multi-Region-resiliency-for-AWS-CloudFormation-custom-resource-deployment/) CloudFormation özel kaynakları için, DynamoDB Global Tables aracılığıyla dağıtık kilitler kullanarak devralma sırasında çift yürütmeleri önlemek amacıyla.

## 2. 🏗️ Ölçeklenebilir Mimari & Yazılım Mühendisliği

Yüksek derecede düzenlenmiş sistemlerimizi istikrarsızlaştırmadan Yapay Zekâyı entegre etmek için yeni tasarım kalıpları ortaya çıkıyor.

* **Yapay Zeka Geçidinin Yükselişi:** InfoQ, ["AI Gateway" tasarım kalıbını](https://www.infoq.com/articles/evolutionary-architecture-pattern/) sunuyor; bu, güvenlik (DLP), semantik yönlendirme, uyumluluk denetimi ve sağlayıcı ayrıştırma gibi işlevleri merkezileştirerek evrimsel mimaride vazgeçilmez bir dikiş olarak öne çıkıyor.
* **Büyük Ölçekte Egemen Barındırma:** [Netflix Tech Blog](https://netflixtechblog.com/in-house-llm-serving-at-netflix-a5a8e799ea2c), vLLM ve Triton Inference Server tabanlı dahili çıkarım mimarisini detaylandırıyor ve model artifact'leri ile çıkarım sunucuları arasında sıkı bir ayrıştırmanın önemini vurguluyor.
* **Hibrit Serverless Yaklaşımı:** [AWS Architecture Blog](https://aws.amazon.com/blogs/architecture/building-a-serverless-ai-assistant-at-pelago-concept-to-care-in-two-weeks/), Pelago'nun AWS Bedrock ve Lambda kullanarak iki hafta içinde düzenlenmiş bir asistan dağıttığını gösteriyor.

## 3. 🧠 Veri & Acenteli Yapay Zeka

* **Orkestratör Vergisi:** Martin Fowler, [çok acenteli sistemlerin mimarisi](https://martinfowler.com/articles/orchestrator-tax.html) üzerinde önemli bir analiz yayınladı; bu analizde, bir alt acentenin değeri, ana orkestratörün bağlam penceresini koruma yeteneğinde yatıyor, böylece bilişsel yük ve çıkarım maliyetleri azaltılıyor.

## 4. 💻 AI Geliştirici Ajanı & Geliştirici Augmentasyonu

Kod yardımcılarının kitlesel benimsenimi, yazılım ekonomisinde bir kırılma yaratmaktadır.

* **"Evet"in maliyeti değişti:** [GitHub Engineering](https://github.blog/engineering/the-cost-of-saying-yes-has-changed/) AI'nın ilk sürümün üretim maliyetini neredeyse sıfıra indirdiğini, insan kararını toplam sahip olma maliyetine (güvenlik, uyumluluk, bakım) kaydırdığını açıklıyor.
* **Kod inceleme duvarı:** Gergely Orosz, [The Pulse](https://blog.pragmaticengineer.com/the-pulse-new-trend-concern-about-massive-increase-in-code-review-load/) makalesinde, kitlesel üretimin inceleme hatlarını tıkadığını ve Uber veya AWS'in riskleri sınıflandırmak için AI destekli inceleme araçları devreye aldığını vurguluyor.
* **Bağlam birikimi tuzağı:** [GitHub Engineering](https://github.blog/ai-and-ml/github-copilot/better-tools-made-copilot-code-review-worse-heres-how-we-actually-improved-it/), deneyimlerini paylaşarak: ajanı yalnızca kod farkına sınırlamanın maliyetleri %20 azaltırken ilgili sonuçları artırdığını belirtiyor.
* **Tam yeniden yazımların uygulanabilirliği:** Gergely Orosz, [Bun runtime'ının Rust'a AI destekli hızlı yeniden yazımını](https://blog.pragmaticengineer.com/the-pulse-what-can-we-learn-from-buns-rapid-rust-rewrite-with-ai/) analiz ederek, bellek güvenliği (Memory Safety) dillerine geçiş yolunu açarak legacy sistemlerin modernizasyonunu DORA uyumluluğu için kritik hale getiriyor.

## 5. 🏦 AI & Bankacılık İş Süreçleri

Düzenlenmiş sektörümüzde, Pelago tarafından kanıtlandığı üzere, herhangi bir kritik eylemden önce zorunlu insan onay devresi (Human-in-the-Loop) entegrasyonu, bankacılık üretim ortamında AI dağıtımının vazgeçilmez bir ön koşuludur.

## 🏢 Ölçeklenmiş Gerçek Projeler

* **Bun'un Rust'a yeniden yazılması:** Anthropic'in AI'sı sayesinde Zig'den Rust'a tam bir JavaScript runtime geçişi birkaç hafta içinde gerçekleştirildi ([kaynak](https://blog.pragmaticengineer.com/the-pulse-what-can-we-learn-from-buns-rapid-rust-rewrite-with-ai/)).
* **Netflix'in dahili LLM çıkarımı:** Gizli kullanım durumları için vLLM ve Triton'un GPU altyapısında ölçeklenmiş dağıtımı ([kaynak](https://netflixtechblog.com/in-house-llm-serving-at-netflix-a5a8e799ea2c)).
* **Uber ve AWS'de AI destekli kod incelemesi:** Üretilen kod hacmindeki kitlesel artış karşısında kıdemli mühendisleri rahatlatmak için risk sınıflandırma araçlarının devreye alınması ([kaynak](https://blog.pragmaticengineer.com/the-pulse-new-trend-concern-about-massive-increase-in-code-review-load/)).
* **Pelago'nun düzenlenmiş asistanı:** Zorunlu insan onay devresi ile serverless dağıtım, iki hafta içinde ([kaynak](https://aws.amazon.com/blogs/architecture/building-a-serverless-ai-assistant-at-pelago-concept-to-care-in-two-weeks/)).

## 🚀 3 Ay İçinde Başlatılacak Pilot Projeler

### Proje 1: Egemen Banka AI Gateway
- **Hedef**: Merkezi bir AI API gateway'inin, LLM'lere yönelik akışları yakalaması, denetlemesi ve PII Redaction (kişisel verileri gizlemesi) yeteneğini minimum gecikme cezasıyla doğrulamak.
- **Ekibin Kapsamı**: ~9 kişi (1 Kurumsal Mimari Uzmanı, 2 Güvenlik/IAM Mühendisi, 2 Backend Geliştirici, 1 Ağ/Bulut Mühendisi, 1 Veri Mühendisi, 1 Ürün Sahibi, 1 Kalite Güvence Uzmanı).
- **Süre & Kilometre Taşları**: 3 ay — A1: Gateway dağıtımı ve 2 LLM'ye yönlendirme; A2: PII tespiti/gizleme ve loglama entegrasyonu; A3: Pilot uygulama bağlantısı ve yük testleri.
- **Başarı Kriterleri**: Ek gecikme < 40ms; Harici gönderim öncesi hassas verilerin %100'ünün engellenmesi veya gizlenmesi.
- **Riskler**: Performans darboğazı. *Azaltma:* WebAssembly (Wasm) filtreleme eklentisi.

---

### Proje 2: "Zero-Cognitive-Overload" Hedefli Kod İnceleme Aracı
- **Hedef**: Yalnızca pull request farklarına dayanan bir inceleme aracı uygulayarak, yanlış pozitifler olmadan inceleme süresini kısaltmak.
- **Ekibin Kapsamı**: ~8 kişi (1 Teknik Lider, 3 Kıdemli Geliştirici, 1 LLM Uzmanı, 1 DevOps, 1 Ürün Sahibi, 1 Kalite Güvence Uzmanı).
- **Süre & Kilometre Taşları**: 3 ay — A1: CI pipeline'ında diff çıkarma ve AI Gateway üzerinden LLM entegrasyonu; A2: Talimatların ince ayarı (ODASAP ve gizli veri sızıntıları odaklı); A3: 3 pilot ekipte dağıtım.
- **Başarı Kriterleri**: Time-to-Merge'de %25 azalma; Öneri kabul oranı > %70.
- **Riskler**: Uyarı yorgunluğu ve kör onay. *Azaltma:* PR başına maksimum 3 yorum, yalnızca engelleyici seviyeler.

---
### Proje 3: AI Destekli Legacy Göç
- **Hedef**: Kritik bileşenlerin (faiz hesaplama, parsing) modern Java/Rust'a AI destekli yeniden yazımının ekonomik kazancını değerlendirmek.
- **Ekibin Kapsamı**: ~10 kişi (1 Modernizasyon Mimarı, 2 Legacy Geliştirici, 2 Java/Rust Geliştirici, 2 Kalite Güvence Uzmanı, 1 Prompt Mühendisi, 1 Ürün Sahibi, 1 DevSecOps).
- **Süre & Kilometre Taşları**: 3 ay — A1: Batch bileşeninin izolasyonu ve regresyon testleri oluşturma; A2: AI destekli çeviri ve derleme düzeltmeleri; A3: Karşılaştırmalı performans testleri (Shadowing).
- **Başarı Kriterleri**: Manuel yönteme göre %50 zaman tasarrufu; %100 test kapsamı ve kuruş hassasiyetiyle sonuç eşitliği.
- **Riskler**: Belirsiz iş kuralları üzerinde halüsinasyon. *Azaltma:* Tarihsel işlemler üzerinde otomatik diferansiyel testler.

---
### Proje 4: eBPF ile Ödem Akışlarının Dinamik Haritalandırması
- **Hedef**: Ödem platformunun bağımlılıklarını gerçek zamanlı olarak haritalamak için non-intrusive ağ gözlemlenebilirliği dağıtmak.
- **Ekibin Kapsamı**: ~8 kişi (1 Altyapı Mimarı, 2 SRE, 2 Kubernetes Platform Mühendisi, 1 Veri Mühendisi, 1 Ürün Sahibi, 1 Ağ Güvenliği Uzmanı).
- **Süre & Kilometre Taşları**: 3 ay — A1: Test kümesinde eBPF ajanları; A2: Kafka metrikleri toplama ve topolojik görünüm; A3: Arıza simülasyonu ve backpressure uyarılarının doğrulanması.
- **Başarı Kriterleri**: Bağımlılıkların %100'ünün otomatik keşfi; CPU/Bellek etkisi < %1.
- **Riskler**: eBPF sondalarının güvenlik tarafından reddedilmesi. *Azaltma:* SecOps’un ilk günden dahil edilmesi ve salt-okuma eBPF filtrelerinin denetlenmesi.

---
**💬 Tartışmayı başlatmak için soru:** Sizce AI, teknik borcumuzu (Bun yeniden yazımı gibi) kalıcı olarak çözmemize yardımcı olacak mı, yoksa milyonlarca satır otomatik üretilen kodun bakımından kaynaklanan, daha sinsice yeni bir teknik borç mu yaratacak?
