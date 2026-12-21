# 🚀 Endüstriyel Ajan Odaklı AI ve Banka BT Sisteminin Rasyonelleştirilmesi

Bu hafta, teknoloji izleme çalışmaları önemli bir dönüşümün altını çiziyor: "sohbet" deneyimlerinden "ajan odaklı" mühendisliğe geçiyoruz. Büyük bir banka grubu için bu, kod veya içerik üretmenin ötesinde, yürütme güvenliğinin sağlanması, token tüketiminin kontrolü (AI FinOps) ve bu ajanların sağlam bir veri mimarisine entegre edilmesinin öncelik haline geldiği anlamına geliyor. Stratejimizi yönlendirmek için akılda tutulması gereken temel noktalar şunlardır.

## 1. 🔄 BT Sisteminin Rasyonelleştirilmesi & Basitleştirilmesi

Netflix ve Cloudflare'ın dersleri açık: teknik borç artık bir seçenek değil. Martin Fowler'ın *[The Orchestrator's Tax](https://martinfowler.com/articles/orchestrator-tax.html)* makalesi, değeri alt ajanlara devretmenin, bağlam penceresini korumak için önemini hatırlatıyor. Aynı zamanda Netflix, [bellek optimizasyonları (100 TB tasarruf)](https://blog.cloudflare.com/cache-transcoding/) aracılığıyla, algoritmik verimliliğin ve Rust diline geçişin FinOps için anında kaldıraçlar olduğunu gösteriyor.

- **Bizim için sorun**: Her şeyi monolitik LLM'ler ile yapmaya çalışmayın. Paracelsus ilkesini uygulayın ("zehir ve ilaç arasındaki fark dozdur"): her görev, mümkün olan en tutumlu ve deterministik bileşeni kullanmalıdır (bkz. *[Sensible Default](https://martinfowler.com/bliki/SensibleDefault.html)*).

## 2. 🏗️ Ölçeklenebilir Mimari & Yazılım Mühendisliği

AI'nın yazılım yaşam döngüsüne (SDLC) entegrasyonu, yöntemlerimizi dönüştürüyor. "AI Gateway" mimarisi, yönetişimimizin merkezine oturuyor. Bu, koruma duvarlarını (Guardrails), ajan kimliklerini ve semantik denetlenebilirliği merkezi hale getirmemize olanak tanıyor, tıpkı [Evolutionary Architecture](https://www.infoq.com/articles/evolutionary-architecture-pattern/) makalesinde detaylandırıldığı gibi.

## 3. 🧠 Veri & Ajan Odaklı AI

Çoklu ajan sistemlerine (A2A) geçiş, "LLM-as-a-Judge"ın ustalaşılmasını gerektiriyor. Netflix, [AI değerlendiricilerinin yaşam döngüsü](https://netflixtechblog.medium.com/the-lifecycle-of-llm-as-a-judge-building-aligning-and-monitoring-at-scale-c95bd8283508) konusundaki yaklaşımıyla bize yol gösteriyor: üretime geçmeden önce, sürekli izleme boru hattına gömülü insan doğrulaması (HITL) olmadan AI kullanmayın.

## 4. 💻 Ajan Geliştirici & Geliştirici Augmentasyonu

Geliştirilmiş yazılım mühendisliği araçları standart haline geliyor. [GitHub Copilot SDK for Java](https://github.blog/engineering/using-the-github-copilot-sdk-for-java/) ve MCP sunucularının ([Model Context Protocol](https://refactoring.fm/p/how-to-design-a-good-mcp-server)) kullanımı, iç yeteneklerimizi ajanlara güvenli ve standartlaştırılmış bir şekilde sunmamıza olanak tanıyor.

## 5. 🏦 AI & Bankacılık İş Süreçleri

Düzenleyici bir bağlamda, kritik iş süreçlerinin (KYC, nihai faydalanıcı tespiti, kredi analizi) otomasyonu katı bir yönetişim gerektiriyor. Nihai faydalanıcı tespiti için bilgi grafiklerinin kullanımı ve sıkı değerlendirme boru hatlarının kurulması, üretime geçmeden önce gerekli ön koşullardır.

## 📊 Haftanın Teknik İnfografisi

![Google Cloud Platform'da deterministik testler ile modellerin geçerliliğinin analizi](https://cdn-images-1.medium.com/max/1024/1*IdnKHO6yHV-y0VRXNn88YQ.png)
*(Kaynak: [Google Cloud Community & Architecture](https://medium.com/google-cloud/a-new-model-is-not-an-upgrade-until-your-evals-say-so-3bdd72d1d97e?source=rss----e52cf94d98af---4))*

**Analiz:** Bu tablo, bankacılık ortamında yeni bir modele körü körüne inanmanın tehlikelerini gösteriyor. Yapısal "düzeltme" (Pydantic şemalarının doğrulanması) öncesinde, modeller karmaşık görevlerde %100 başarımsız oluyordu.
**Ders:** GCP/Vertex AI üzerindeki AI projelerimizde başarı, modelin büyüklüğünden değil, **değerlendirme çerçevesinin titizliğinden** gelir. Gözlemlenebilirlik sadece ağ izlemesiyle sınırlı kalmamalı, semantik testleri de içermelidir. Çıkış şeması garanti edilmiyorsa, sistem üretime hazır değildir.

## 🗺️ Stratejik Harita (Wardley Map) Bu Hafta

![Wardley Map - Değer zincirinin ve bileşenlerin evriminin görselleştirilmesi](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgdDK7_kvC0fkbYJNouIDIUHo0yfvBugq5bKMmUxavEs3YKYzMNHZok1ibhTtU4jGlaRGeElExA0dVfmajAKTQHNdZJFaQbzx3RgYnMX3z2I0q9KX5ITL5ViB6f6LoXYv2aCslodOxxKJXmZdq0EeL6TBFMWUO-frYqS-M3UDfMe5JgLiodljA1Rg/w400-h145/map04.png)
*(Kaynak: [Simon Wardley - Gardeviance](https://blog.gardeviance.org/2024/02/a-good-enough-map.html))*

**Stratejik Analiz:** Bu harita, bileşenlerin gerekli evrimini göstermektedir.
- **Hareket:** AI akıl yürütme yetenekleri hızla "Genesis" (özel) aşamasından "Product" (AWS/GCP tarafından yönetilen API'ler) aşamasına geçmektedir.
- **Fırsat:** Çıkarım sürecini gateway'ler aracılığıyla otomatikleştirerek bu katmanı standartlaştırır ve "Kullanıcı Değeri"ne (zincirin en üstünde) odaklanırız. Organizasyonel atalet, değerin daha çevik otonom ajanlara kayması karşısında monolitik sistemlerin sürdürülmesinde yatmaktadır.

## 🏢 Ölçeklenmiş Gerçek Projeler

- **Netflix:** "LLM-as-a-Judge" değerlendiricileri için tam yaşam döngüsü kurulumu, büyük ölçekli hizalama ve izleme ile HITL'in üretimdeki önemini kanıtladı.
- **Cloudflare:** Rust diline geçiş ve algoritmik verimlilik sayesinde büyük bellek optimizasyonu (100 TB tasarruf), teknik rasyonelleştirmenin FinOps kazançlarını gösterdi.

## 🚀 3 Ay İçinde Başlatılacak Pilot Projeler

### Proje 1: "GenAI-first" Gözlemlenebilirlik
- **Hedef:** Mevcut bir LLM uygulaması üzerinde token ve maliyet takibi aracı (IBM Instana veya OpenTelemetry wrapper tipi) dağıtmak.
- **Ekip Kapsamı:** FinOps Ekibi + DevOps Ekibi + 1 pilot uygulama ekibi.
- **Süre & Kilometre Taşları:** A1 (Enstrümantasyon) / A2 (Maliyet Benchmarking'i) / A3 (Optimizasyon).
- **Başarı Kriterleri:** Token tüketiminin %100 görünürlüğü ve potansiyel %20 tasarruf fırsatlarının belirlenmesi.
- **Riskler:** Ekiplerin değişime direnci, mevcut araçlarla entegrasyon karmaşıklığı.

### Proje 2: Grup AI Gateway'i
- **Hedef:** LLM erişimlerini GCP Vertex AI gibi bir platform üzerinden Guardrails entegrasyonuyla merkezileştirmek.
- **Ekip Kapsamı:** Kurumsal Mimari + Güvenlik + AI Proje Ekipleri.
- **Süre & Kilometre Taşları:** A1 (Mevcut erişimlerin denetimi) / A2 (Endpoint'lerin taşınması) / A3 (Finansal raporlama).
- **Başarı Kriterleri:** Tüm LLM çağrılarının gateway üzerinden geçmesi ve tam denetlenebilirlik.
- **Riskler:** Ek gecikme, tek bir bulut sağlayıcısına bağımlılık.

### Proje 3: Kod İçin Human-in-the-Loop
- **Hedef:** AI ajanlarıyla kod incelemesini otomatikleştirmek, kritik dallar için sıkı insan onay iş akışı uygulamak.
- **Ekip Kapsamı:** Geliştirme Ekipleri (3 pilot ekip) + CISO.
- **Süre & Kilometre Taşları:** A1 (Model seçimi) / A2 (Kuralların yapılandırılması) / A3 (3 ekip üzerinde test).
- **Başarı Kriterleri:** Kod inceleme süresinin %30 azaltılması, savunmasızlık tespit oranının aynı seviyede tutulması.
- **Riskler:** AI önerilerine yanlış güven, HITL sürecinin atlanması.

### Proje 4: KYC İçin Bilgi Grafiği
- **Hedef:** Bilgi grafiği (Amazon Neptune/Neo4j) kullanarak KYC belgelerinde Nihai Yararlanıcı Sahiplerini (UBO) tespit etmek.
- **Ekip Kapsamı:** Uyum Ekibi + Veri Mühendisleri + LLM Ekibi.
- **Süre & Kilometre Taşları:** A1 (Ontoloji modellemesi) / A2 (LLM çıkarma POC) / A3 (Uyum doğrulaması).
- **Başarı Kriterleri:** UBO'ların %95'ini tespit etmek, yanlış pozitif oranını %5'in altında tutmak.
- **Riskler:** Kaynak veri kalitesi, doğrulamanın düzenleyici karmaşıklığı.

---

**💬 Tartışmayı başlatmak için soru:** Yarın AI ajanlarınız bir kredi hattını onaylamak için otonom hale gelirse, değerlendirme pipeline'ınızda *tek* pazarlık edilemez kriter ne olurdu?
