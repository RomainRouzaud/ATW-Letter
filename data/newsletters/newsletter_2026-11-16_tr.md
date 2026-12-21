# 🚀 Ajan AI, Hibrit Bulut & Basitleştirme: Kurumsal Mimariyi Yeniden Tanımlayan Hafta

Bu hafta, teknoloji gündemi, ajan AI'nın eşi görülmemiş ivmesi, AI sayesinde yazılım geliştirme maliyetlerinin yeniden değerlendirilmesi ve daha dayanıklı ve yönetilen sistemler lehine legacy mimarilerin derinlemesine sorgulanmasıyla damgasını vurdu. Netflix'in LLM'lerin egemen barındırması üzerindeki deneyim paylaşımlarından, GitHub'un otomatik kod incelemesi alanındaki ilerlemelerine ve MUFG Bankası'nın basitleştirme stratejilerine kadar büyük şirketlerin artık bir seçeneği kalmadı: AI'yı endüstriyelleştirmek ve riskleri yönetmek zorundalar.

## 1. 🔄 BT Sistemi Basitleştirme & Rasyonelleştirme

### Rasyonelleştirmenin AI aracı olarak kullanımı: "vibe coding" yönetişimle buluşuyor
Google Cloud'un MUFG Bankası'nda iş ontolojisine dayalı AI sayesinde akış şeması çalışmalarını %90 oranında azalttığını anlatan makalesi, bir okul örneği niteliğinde. Amazon Neptune (grafikler) ve Amazon Bedrock (LLM) kombinasyonuyla banka, operasyonel süreçlerinin modellenmesini otomatize ederek, her şubenin prosedür geliştirme süresini 11 günden 1 güne indirdi.

- **Operasyonel borç**: Bankacılık süreçleri genellikle parçalanmış durumda, yüzlerce manuel ve standartlaştırılmamış akış şemasıyla dolu.
- **Yönetişim**: Paylaşılan bir iş ontolojisi, kuralları merkezi hale getirerek iş birimleri arasındaki uyumsuzlukları önler.
- **Ölçeklenebilirlik**: Üretken AI, süreçleri gerçek zamanlı olarak oluşturabilir, karşılaştırabilir ve doğrulayabilir, böylece bakım maliyetlerini düşürür.

🔗 [AWS Neptune hakkında tam makaleyi okuyun](https://aws.amazon.com/blogs/database/how-mufg-bank-aims-to-cut-flowchart-work-by-up-to-90-with-ontology-grounded-ai-on-amazon-neptune-and-amazon-bedrock/)

### "Evet" demenin maliyeti değişti: AI, kapsam yönetişimini yeniden tanımlıyor
GitHub Engineering, AI'nın ilk kod sürümünü oluşturma maliyetini büyük ölçüde azalttığını hatırlatıyor. Artık gerçek darboğaz, geliştirme değil, kod incelemesi ve bakım.

- **Shift left**: AI, hızlı diff'ler oluşturarak uygulanabilirliği doğrulamaya olanak tanır, ancak gerçek maliyet yazılım sahipliği (güvenlik, uyumluluk, bakım) olmaya devam eder.
- **Yeni KPI'lar**: Token başına maliyet, otomatik inceleme süresi ve dağıtım sonrası regresyon oranını ölçmek gerekiyor.
- **Risk**: Çok hızlı kod üretimi, savunmasızlıkları veya teknik borcu gizleyebilir.

🔗 [GitHub Engineering makalesini okuyun](https://github.blog/engineering/the-cost-of-saying-yes-has-changed/)

### Hibrit bulut ve egemenlik: Netflix LLM'lerini dahili olarak barındırıyor
Netflix, Triton Inference Server ve vLLM ile LLM'lerin egemen barındırmasına geçişini detaylandırıyor. Bu mimari, model artefaktları ve ön uç sunucuları üzerinde ince kontrol, GPU kaynaklarının daha iyi yönetimi sayesinde maliyetlerin düşürülmesi ve hassas veriler için güçlendirilmiş uyumluluk sağlıyor.

- **GDPR / AB AI Yasası**: Veri kontrolü kritik öneme sahip.
- **Gecikme**: Yerel modeller, harici API'lere olan bağımlılığı azaltır.
- **Maliyetler**: vLLM, çıkarım sürecini optimize ederek bulut faturasını düşürür.

🔗 [Netflix'in deneyim paylaşımını okuyun](https://netflixtechblog.com/in-house-llm-serving-at-netflix-a5a8e799ea2c)

## 2. 🏗️ Ölçeklenebilir Mimari & Yazılım Mühendisliği

### Hizmet topolojisi ölçekte: Netflix, bağımlılıklarını gerçek zamanlı haritalıyor
Netflix, eBPF ve Kafka kullanarak hizmet bağımlılıklarının dinamik bir haritasını oluşturuyor ve olaylar sırasında doygunluğu önlemek için proaktif geribasınç (backpressure) yönetimi uyguluyor.

- **Gözlemlenebilirlik (Observability)**: Bağımlılıkların birleşik görünümü, müşterileri etkilemeden önce darboğazları tespit etmeyi sağlar.
- **Dayanıklılık (Resilience)**: Reaktif geribasınç, arıza kaskadlarını önler.
- **Otomatikleştirme**: Tanı ajanları (ör. Netflix'in Pensive AI) ile entegre edilebilir.

🔗 [Teknik makaleyi okuyun](https://netflixtechblog.com/building-service-topology-at-scale-architecture-challenges-and-lessons-learned-f4b792f3f0d8)

### Gözlemlenebilirlik yeniden düşünülüyor: Robotlar dashboard'ları okuduğunda
Corey Quinn (Last Week in AWS), geleneksel gözlemlenebilirlik araçlarının (loglar, metrikler, izler) modası geçtiğini savunuyor: Ana tüketici artık insan değil, otomatik ajanlar.

- **OpenTelemetry**, makineler için, insanlar için değil, yeniden tasarlanmalı.
- **Yeni kullanım durumları**: Kullanıcı başına maliyet (FinOps), anomali tespiti (izleme ajanları), metrikler ve AI kararları arasındaki korelasyon.

🔗 [Last Week in AWS'teki makaleyi okuyun](https://www.lastweekinaws.com/blog/cloudwatch-omni-infinidash-review/)

### Ajanlar için Zero Trust: AI iş yüklerini nasıl güvence altına alınır
Microsoft Azure, AI ajanları için Zero Trust mimarisi sunuyor: iş yükü kimlikleri (Entra Agent ID), detaylı gözlemlenebilirlik (karar izlenebilirliği) ve dinamik erişim kontrolü (graduated autonomy).

- **DORA / AB AI Yasası Uyumluluğu**: İzlenebilirlik zorunlu.
- **Veri Güvenliği**: Ajanlar, kontrol olmadan hassas verilere erişmemeli.
- **Ölçeklenebilirlik**: Her ajan için bir kimlik, saldırı yüzeyini sınırlar.

🔗 [Microsoft Azure'daki makaleyi okuyun](https://azure.microsoft.com/en-us/blog/designing-agent-first-platforms-what-changes-when-agents-do-the-work/)

### GitHub'da yeni Git depolama mimarisi
GitHub Engineering, büyük ölçekli depoların büyümesini desteklemek için tasarlanan yeni Git depolama mimarisini detaylandırıyor: sorgu akışlarının optimizasyonu ve müşteri büyümesinin daha iyi yönetimi.

🔗 [GitHub'ın yeni Git depolama mimarisi](https://github.blog/engineering/architecture-optimization/inside-githubs-new-git-storage-architecture/)

## 3. 🧠 Veri & Ajan Odaklı Yapay Zeka

### GraphRAG > Geleneksel RAG: Bilgi grafikleri Yapay Zekayı nasıl devrimleştiriyor
Neo4j, GraphRAG'in (Grafik Tabanlı Geri Getirmeyle Artırılmış Üretim) ajanların belleğini üç katmanda yapılandırarak yanıt doğruluğunu nasıl iyileştirdiğini açıklıyor: uzun süreli bellek (gerçekler, politikalar), kısa süreli bellek (oturum geçmişi) ve akıl yürütme belleği (geçmiş kararlar).

- **AML / KYC**: Karmaşık kara para aklama ağlarının tespiti.
- **Finansal araştırma**: Semantik bağlamla rapor sentezi.
- **Müşteri desteği**: Müşteri ve ürünler arasındaki ilişkileri anlayabilen ajanlar.

🔗 [Neo4j makalesini okuyun](https://neo4j.com/blog/agentic-ai/contextual-retrieval/)

### Ontolojiler ve Yapay Zeka: Halüsinasyonları önlemenin anahtarı
IBM watsonx.data Intelligence, ham verileri yönetilen semantik varlıklara dönüştürmeyi sağlar; meta verilerin zenginleştirilmesi (Text-to-SQL), doğal dil sorguları için LLM entegrasyonu ve uyumluluk (GDPR, denetlenebilirlik) sunar.

- **Data Mesh**: Paylaşılan bir ontoloji, iş birimleri arasında veri standardizasyonunu sağlar.
- **Maliyet azaltma**: Daha az tekrarlama, daha fazla yeniden kullanım.
- **Uyumluluk**: Yapay Zeka tabanlı kararların izlenebilirliği.

🔗 [IBM Data & watsonx hakkında makaleyi okuyun](https://medium.com/ibm-data-ai/ibm-watsonx-data-intelligence-metadata-enrichment-text-to-sql-bf03eef1451b)

### LLM-as-a-Judge: Netflix otomatik değerlendirmeyi endüstriyelleştiriyor
Netflix, birinci bir LLM'in çıktılarını değerlendirmek için ikinci bir LLM kullanıyor; insan denetimi (Human-in-the-loop), sürekli izleme ile sapmaları önleme ve büyük ölçekli otomatik değerlendirmeyle ölçeklenebilirlik sağlıyor.

- **Kalite kontrolü**: Uyumsuz yanıtların (GDPR, düzenlemeler) önlenmesi.
- **Maliyet azaltma**: Daha az manuel inceleme.
- **Açıklanabilirlik**: Yapay Zeka kararlarının izlenebilirliği.

🔗 [Netflix'in deneyim paylaşımını okuyun](https://netflixtechblog.medium.com/the-lifecycle-of-llm-as-a-judge-building-aligning-and-monitoring-at-scale-c95bd8283508)

### Büyük ölçekte gerçek kontrol: Netflix'in gerçeklik sistemi
Netflix, üretilen içeriklerin doğruluğunu otomatik olarak değerlendiren bir özet gerçeklik sistemi sunuyor; halüsinasyonları tespit etmek ve bilgi doğruluğunu sağlamak için birden fazla modeli birleştiriyor.

🔗 [Büyük Ölçekte Gerçek Kontrol (Netflix Tech Blog)](https://netflixtechblog.com/fact-checking-at-scale-building-a-more-accurate-and-efficient-synopsis-factuality-system-d7d85859d808?source=rss-c3aeaf49d8a4------2)

### Güvenilir arıza teşhisi: Pensive AI ile
Netflix, üretimdeki arızaların otomatik ve güvenilir teşhisi için Pensive AI sistemini detaylandırıyor; kritik olayların çözüm süresini kısaltıyor.

🔗 [Pensive AI ile Güvenilir Arıza Teşhisi (Netflix Tech Blog)](https://netflixtechblog.com/making-failure-diagnosis-reliable-with-pensive-ai-6b0811a1c015?source=rss-c3aeaf49d8a4------2)

### Yapay Zeka ile hasta eşleştirme: Thermo Fisher Scientific AWS üzerinde
Thermo Fisher Scientific, AWS üzerinde Yapay Zeka destekli hasta eşleştirme sistemi inşa etti; bulut mimarilerinin sağlık alanındaki kritik kullanım durumlarını nasıl destekleyebileceğini gösteriyor.

🔗 [Thermo Fisher Scientific'in AWS üzerinde Yapay Zeka destekli hasta eşleştirme sistemi nasıl inşa ettiği](https://aws.amazon.com/blogs/architecture/how-thermo-fisher-scientific-built-ai-powered-patient-matching-on-aws/)

### Gemini Decisions API: Evet/Hayır yönlendirmesi için LLM kullanmayı bırakın
Google, ikili kararlar için özel olarak tasarlanmış yeni Gemini Decisions API'sini tanıtıyor; genel amaçlı LLM'lerin yönlendirme için kullanımına göre daha etkili ve maliyet açısından daha avantajlı bir alternatif sunuyor.

🔗 [Evet/Hayır Yönlendirmesi için LLM Kullanmayı Bırakın (Google Cloud)](https://medium.com/google-cloud/stop-using-llms-for-yes-no-routing-meet-googles-new-gemini-decisions-api-8764901b9169?source=rss----e52cf94d98af---4)

### Ajanlar kullanıcı olduğunda: Çoklu ajan sistemleri için veritabanı içi zeka ve sınırsız mimariler
Google Cloud, çoklu ajan sistemlerinin büyük ölçekte etkili çalışması için veritabanı içi zekaya ve sınırsız mimarilere ihtiyaç duyduğunu açıklıyor.

🔗 [Ajanlar Kullanıcı Olduğunda (Google Cloud)](https://medium.com/google-cloud/when-agents-become-the-users-why-multi-agent-systems-need-in-database-intelligence-and-borderless-aeb14a3eaa6c?source=rss----e52cf94d98af---4)

## 4. 💻 Ajan Geliştirici & Geliştirici Augmentasyonu

### GitHub Copilot üretimde: Capital One, 10.000 geliştiricisini ajan yapay zekâsına nasıl eğitiyor?
Capital One, 60.000 çalışanına yönelik kapsamlı bir Yapay Zekâ kültürlendirme programı başlattı; dinamik öğrenme merkezi (Tech College), 10.000 geliştirici için gerçek teknik zorluklar ve tekrarlayan görevlerin otomasyonu ile mimariye daha fazla zaman ayırma imkânı sunuyor.

- **Eğitim**: Üretken Yapay Zekâ becerilerinin geliştirilmesi gerekliliği.
- **Verimlilik**: Manuel görevler için harcanan sürenin azaltılması.
- **Yönetişim**: Maliyet kontrolü (token başına maliyet, inceleme süresi).

🔗 [Capital One Tech'te makaleyi okuyun](https://medium.com/capital-one-tech/advancing-ai-fluency-at-capital-one-2388f75e0139)

### Otomatik kod incelemesi: GitHub Copilot vs. insan incelemeleri
GitHub Engineering, daha geniş keşif araçlarının eklenmesinin kod inceleme ajanlarının ilgisiz hale gelmesine neden olduğunu açıklıyor; bağlamın aşırı yüklenmesiyle. Önerilen çözümler: insan inceleyicisini taklit etmek için talimatları yeniden yönlendirme, gürültüyü azaltma (prompt sıkıştırma) ve etki ölçümü (maliyetleri %20 azaltırken kaliteyi artırma).

🔗 [GitHub Engineering'de makaleyi okuyun](https://github.blog/ai-and-ml/github-copilot/better-tools-made-copilot-code-review-worse-heres-how-we-actually-improved-it/)

### Üretimde otonom ajanlar: Anthropic (Claude Code) dersleri
Claude Code ekibi, ajanlar tarafından üretilen hacim karşısında insan kod incelemesini optimize etme, bilişsel yükü azaltırken sıfır olay oranını koruma ve tekrarlayan görevleri otomatize etme yöntemlerini paylaşıyor.

- **Güvenlik**: Ajanların savunmasızlık oluşturmaması gerekiyor.
- **Uyumluluk**: Yapay Zekâ tarafından üretilen değişikliklerin izlenebilirliği.
- **Verimlilik**: İnceleme süresinin %50 azaltılması.

🔗 [Claude Developer Blog'da makaleyi okuyun](https://claude.dev/blog/solving-code-review-at-anthropic/)

### Ajan tabanlı IDE'ler: Cursor, Windsurf, Continue… ve yönetişim
Yeni IDE'ler (Cursor, Windsurf, Continue), gerçek zamanlı kod üretimi, otonom ajanlarla entegrasyon ve oturum ile bağlam yönetimi sunuyor.

- **Verimlilik kazancı**: +%400 commit (ancak kalite garanti değil).
- **Teknik borç**: Belgelendirilmemiş, test edilmemiş üretilen kod.
- **Gerekli yönetişim**: Otomatik incelemeler (GitHub Copilot Review), sistematik testler (üretken test ajanları), maliyet kontrolü.

🔗 [GitHub Copilot'te makaleyi okuyun](https://github.blog/ai-and-ml/github-copilot/how-we-make-ai-coding-more-cost-efficient-without-sacrificing-task-quality/)

### Tests as data: Yapay Zekâ tarafından üretilen kodun isteneni yaptığından emin olmak
Martin Fowler, Yapay Zekâ tarafından üretilen kodun işlevsel özelliklere uygunluğunu otomatik olarak doğrulamak için testleri veri olarak ele almanın yollarını inceliyor.

🔗 [Tests as data (Martin Fowler)](https://martinfowler.com/articles/tests-as-data.html)

### AWS üzerinde büyük ölçekli sistemler için modüler regresyon test çerçevesi
AWS, karmaşık dağıtık sistemler için tasarlanmış modüler bir regresyon test çerçevesi sunuyor; büyük ölçekte otomatik doğrulama imkânı sağlıyor.

🔗 [AWS üzerinde inşa edilmiş modüler regresyon test çerçevesi](https://aws.amazon.com/blogs/architecture/modular-regression-testing-framework-built-on-aws-for-large-scale-systems/)

## 5. 🏦 Yapay Zekâ & Bankacılık Meslekleri

### Perakende Bankacılık (Retail Banking)

#### Bankacılık sohbet ajanları: Klarna örneği
Klarna, müşteri sorularına 24/7 yanıt vermek, destek sürecini (şikayetler, uyuşmazlıklar) otomatikleştirmek ve gerçek zamanlı kişiselleştirilmiş teklifler sunmak için otonom YZ ajanları kullanıyor.

- **Maliyet azaltma**: Destek biletlerinde %30 düşüş.
- **Müşteri deneyimi iyileştirmesi**: Anında yanıtlar.
- **Uyumluluk**: Etkileşimlerin izlenebilirliği (KVKK).

🔗 [Klarna kullanım örneği (kaynak: The Pragmatic Engineer)](https://newsletter.pragmaticengineer.com/p/how-software-engineering-is-changing)

#### Gerçek zamanlı işlem dolandırıcılığı tespiti
Cloudflare, Page Shield ML’yi (Graph Neural Networks tabanlı) kullanarak geleneksel tarayıcıların kaçırdığı kötü amaçlı komut dosyalarını tespit ediyor ve Magecart saldırılarını engelliyor.

- **Güçlendirilmiş güvenlik**: Hassas işlemlerin korunması.
- **PCI DSS uyumluluğu**: Veri sızıntısı risklerinin azaltılması.

🔗 [Cloudflare makalesini okuyun](https://blog.cloudflare.com/client-side-security-finds-4-malicious-campaigns/)

### Varlık Yönetimi (Asset Management)

#### Portföy tahsisi yardımcı pilotu: Morgan Stanley Wealth Management
Morgan Stanley, yapısal olmayan verilerden yatırım tezleri üretmek, raporları otomatik olarak özetlemek ve müşteri hedeflerine göre tahsisleri optimize etmek için bir YZ yardımcı pilotu kullanıyor.

- **Zaman tasarrufu**: Araştırmada harcanan sürenin %50 azalması.
- **Doğruluk**: Bilişsel önyargıların azaltılması.
- **Uyumluluk**: Kararların izlenebilirliği (MiFID II).

🔗 [Morgan Stanley kullanım örneği (kaynak: Capital One Tech)](https://medium.com/capital-one-tech/capital-one-at-emnlp-2026-in-budapest-4f5b6a450ebc)

### Kurumsal & Yatırım Bankacılığı (CIB)

#### JPMorgan COiN: CIB sözleşme analizi için YZ
JPMorgan, COiN (Contract Intelligence) ile binlerce sözleşmeden otomatik olarak veri çıkarmak, riskli maddeleri tespit etmek ve uyumluluğu (Dodd-Frank, EMIR) otomatikleştirmek için kullanıyor.

- **Maliyet azaltma**: Manuel analizde harcanan sürenin %90 azalması.
- **Doğruluk**: Giriş hatalarının azaltılması.
- **Uyumluluk**: Kararların izlenebilirliği (DORA, AB YZ Yasası).

🔗 [JPMorgan COiN makalesini okuyun (kaynak: The Morning Paper)](https://blog.acolyer.org/2020/12/14/entity-resolution/)

### Dijital Varlıklar & Kripto

#### Gerçek varlıkların tokenleştirilmesi (RWA): MUFG Bank ve Hyperledger
MUFG Bank, Hyperledger Fabric’i kullanarak gayrimenkul ve sanat gibi gerçek varlıkları tokenleştiriyor, akıllı sözleşmeleri (ödeme, temettüler) otomatikleştiriyor ve uyumluluğu (MiCA, Travel Rule) sağlıyor.

- **Yeni gelirler**: DeFi ve tokenleştirme gibi yeni pazarlara erişim.
- **Güvenlik**: Kurumsal saklama altyapısı.
- **Uyumluluk**: Otomatik raporlama (MiCA, FATF Travel Rule).

🔗 [MUFG Bank makalesini okuyun (kaynak: AWS)](https://aws.amazon.com/blogs/database/how-mufg-bank-aims-to-cut-flowchart-work-by-up-to-90-with-ontology-grounded-ai-on-amazon-neptune-and-amazon-bedrock/)

## 📊 Haftanın Teknik İnfografisi

![Thermo Fisher AI Hasta Eşleştirme Mimari](https://d2908q01vomqb2.cloudfront.net/fc074d501302eb2b93e2554793fcaf50b3bf7291/2026/11/10/ARCHBLOG-1669-1.png)

![AWS Modüler Gerileme Testi Çerçevesi](https://d2908q01vomqb2.cloudfront.net/fc074d501302eb2b93e2554793fcaf50b3bf7291/2026/11/11/ARCHBLOG-1397-1.png)

![Yeni Git Depolama Mimarisi](https://github.blog/wp-content/uploads/2026/11/request-flow.png?resize=1024%2C584)

## 🚀 3 Ay İçinde Başlatılacak Pilot Projeler

### Proje 1: İş Ontolojisi & Akış Şeması Otomatik Üretimi
- **Hedef**: Paylaşılan bir iş ontolojisine dayalı AI dağıtarak operasyonel prosedür oluşturma süresini %90 azaltmak (MUFG Bank'tan esinlenilmiştir).
- **Ekibin Kapsamı**: 1 veri mimarı, 2 AI geliştiricisi, 1 pilot iş birimi (Uyumluluk veya Operasyonlar).
- **Süre & Kilometre Taşları**: 3 ay — A1: ontoloji haritalama; A2: Neptune/Bedrock entegrasyonu; A3: 5 prosedür üzerinde pilot uygulama.
- **Başarı Kriterleri**: Prosedür başına süre 11 günden 1 güne indirgenmeli, hata oranı < %5.
- **Riskler**: Başlangıç ontolojisinin kalitesi, iş birimlerinin değişime direnci.

---

### Proje 2: Geliştirilmiş Kod İncelemesi & AI Yönetişimi
- **Hedef**: Kod inceleme aracı (GitHub Copilot veya eşdeğeri) dağıtarak yönetişim metrikleri (token başına maliyet, regresyon oranı) ile izlemek.
- **Ekibin Kapsamı**: 1 baş geliştirici, 3 gönüllü geliştirici, 1 BGYS (Bilgi Güvenliği ve Siber Güvenlik) sorumlusu.
- **Süre & Kilometre Taşları**: 3 ay — A1: yapılandırma ve eğitim; A2: 2 ekip üzerinde pilot; A3: ROI ve güvenlik değerlendirmesi.
- **Başarı Kriterleri**: İnceleme süresinde %20 azalma, AI koduna bağlı 0 güvenlik olayı, geliştirici memnuniyeti > 7/10.
- **Riskler**: Gizli teknik borç, bilişsel aşırı yük, kontrolsüz bulut maliyetleri.

---
### Proje 3: LLM-as-a-Judge ile İş Aracılarının Kalite Kontrolü
- **Hedef**: AI ajanlarının (sohbet botları, yardımcılar) yanıtlarını ikinci bir denetleyici LLM (Netflix'ten esinlenilmiştir) aracılığıyla otomatik olarak değerlendirmek.
- **Ekibin Kapsamı**: 1 veri bilimci, 1 uyumluluk sorumlusu, 1 pilot müşteri destek ekibi.
- **Süre & Kilometre Taşları**: 3 ay — A1: değerlendirme kriterlerinin tanımlanması; A2: LLM-hakem boru hattının kurulumu; A3: destek iş akışına entegrasyon.
- **Başarı Kriterleri**: Halüsinasyon tespit oranı > %95, manuel incelemelerde %30 azalma.
- **Riskler**: LLM-hakemin önyargısı, artan gecikme, API çağrı maliyetleri.

---

## 🏢 Ölçeklenmiş Gerçek Projeler

- **MUFG Bank**: Amazon Neptune ve Bedrock üzerindeki ontolojik AI ile akış şeması çalışmalarında %90 azalma (şube başına 11 günden 1 güne).
- **Netflix**: Triton/vLLM ile egemen LLM barındırma, eBPF/Kafka ile hizmet haritalama ve büyük ölçekli değerlendirme için LLM-as-a-Judge sistemi.
- **GitHub**: Kitle büyümesini destekleyen yeni Git depolama mimarisi ve kod inceleme aracı Copilot'ın optimizasyonu (maliyetlerde %20 azalma).
- **Capital One**: 60.000 çalışanın AI kültürlenmesi programı, 10.000 geliştiricinin ajan tabanlı AI konusunda eğitimi.
- **Thermo Fisher Scientific**: AWS üzerinde sağlık alanında hasta eşleştirme için AI sistemi.
- **Cloudflare**: Graph Neural Networks (Page Shield ML) ile dolandırıcılık tespiti ve AI tabanlı penetrasyon testleri orkestratörleri.

---
**💬 Tartışmayı Başlatmak İçin Soru:**
Ajan tabanlı AI'nın hızlanması karşısında, teknik borcun kontrol edilemez hale gelmesini önlemek için (token başına maliyet, regresyon oranı, inceleme süresi) hangi yönetişim metriğini şimdiden önceliklendirmeliyiz?
