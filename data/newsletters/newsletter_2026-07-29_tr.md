# 🚀 Yapay Zeka Acenteleri Ekonomisi: Sahiplik Maliyetini Yönetmek için Bağlamı Yönetme

Bu 29 Temmuz 2026 tarihli baskı, Bankacılık, Savunma, Enerji, Havacılık, Yapay Zeka ve Grafikler alanlarından 45 uzman kaynağı bir araya getirerek önemli bir ders sunuyor: Yapay zeka destekli mühendislikte bağlam ve yönetişimin önemi. Kod yazım maliyeti düşerken, sahiplik maliyeti — bakım, uyumluluk, güvenlik — Kurumsal Mimarlara stratejik karar olmaya devam ediyor.

## 1. 🔄 BT Altyapısını Rasyonelleştirme ve Basitleştirme

### 🌐 [Building multi-Region resiliency for AWS CloudFormation](https://aws.amazon.com/blogs/architecture/building-multi-Region-resiliency-for-AWS-CloudFormation-custom-resource-deployment/) — *AWS Architecture Blog*
* **Özet:** DynamoDB Global Tables aracılığıyla dağıtık kilitler kullanarak Altyapıyı Kod olarak (IaC) dağıtımını güvence altına almak ve dağıtım çatışmalarını önlemek için çok bölgeli aktif-aktif mimari modeli.
* **Anahtar Kelimeler:** `Multi-Region Resilience`, `Active-Active`, `Distributed Locking`

## 2. 🏗️ Ölçeklenebilir Mimari ve Yazılım Mühendisliği

### 🚀 [In-House LLM Serving at Netflix](https://netflixtechblog.com/in-house-llm-serving-at-netflix-a5a8e799ea2c) — *Netflix Tech Blog*
* **Özet:** NVIDIA Triton ve vLLM kullanarak dahili LLM çıkarım barındırmanın deneyim paylaşımı. Çıkarım altyapısını ön uç uygulamalarının evriminden ayırmak için yapılan tercihlerin açıklaması.
* **Anahtar Kelimeler:** `Self-Hosted LLM`, `vLLM`, `Triton Inference Server`

### 🔒 [We’re open-sourcing our privacy proxy CLI (pvcli)](https://blog.cloudflare.com/open-sourcing-our-privacy-proxy-cli/) — *Cloudflare Blog*
* **Özet:** Cloudflare, Oblivious HTTP (OHTTP) gibi istek anonimleştirme protokollerinin çok büyük ölçekte denetlenmesini ve hata ayıklanmasını basitleştirmek için `pvcli`yi açık kaynaklı hale getiriyor.
* **Anahtar Kelimeler:** `Oblivious HTTP`, `OHTTP`, `Zero Trust`

## 3. 🧠 Veri ve Acentelik Yapay Zeka

### 🤖 [The Orchestrator's Tax](https://martinfowler.com/articles/orchestrator-tax.html) — *Martin Fowler*
* **Özet:** Alt acentelerin gerçek değeri sadece paralel yürütme değil, ana modelin bağlam penceresini (`context window`) korumaktır. Orkesratörün dikkatini korumak için net yetki devri kuralları oluşturmak zorunludur.
* **Anahtar Kelimeler:** `Agentic AI`, `Context Window Management`, `Subagent Architecture`

### ⚖️ [The cost of saying yes has changed](https://github.blog/engineering/the-cost-of-saying-yes-has-changed/) — *GitHub Engineering*
* **Özet:** Yapay zeka, kodun ilk taslağının maliyetini düşürdü. Kapsam yönetişimi uyum sağlamalı: Yapay zeka tarafından üretilen hızlı bir diff, kavram kanıtı olarak hizmet ederken, 6 aylık taahhüt ve bakım maliyeti insan için stratejik karardır.
* **Anahtar Kelimeler:** `AI Governance`, `Scope Discipline`, `Software Ownership Cost`

### ⚡ [Building a serverless AI assistant at Pelago](https://aws.amazon.com/blogs/architecture/building-a-serverless-ai-assistant-at-pelago-concept-to-care-in-two-weeks/) — *AWS Architecture Blog*
* **Özet:** AWS (Bedrock, Lambda, DynamoDB) üzerinde olay tabanlı bir Yapay Zeka asistanının dağıtımı, veri gizliliği (PHI) kısıtlarına uyum ve zorunlu insan kontrolü (*Human-in-the-Loop*) ile.
* **Anahtar Kelimeler:** `Serverless AI`, `Amazon Bedrock`, `Human-in-the-Loop`

## 4. 💻 Geliştirici Acentesi ve Geliştirici Artırımı

### 🛠️ [Better tools made Copilot code review worse. Here’s how we actually improved it](https://github.blog/ai-and-ml/github-copilot/better-tools-made-copilot-code-review-worse-heres-how-we-actually-improved-it/) — *GitHub Engineering*
* **Özet:** GitHub, kod inceleme acentesine çok geniş kod arama araçları vererek "tarama döngüsü" (`browsing loop`) nedeniyle performans düşüşü gözlemledi. Hedef diff'e odaklanan talimatlarla maliyet %20 azaltılırken ilgili sonuçlar iyileştirildi.
* **Anahtar Kelimeler:** `Code Review AI`, `Context Window Overloading`, `Agentic Workflows`

## 🚀 3 Ay İçinde Başlatılacak Pilot Projeler

### Proje 1: Yapay Zeka Ajanlarının Bağlam Pencerelerinin Denetimi ve Rasyonelleştirilmesi
- **Hedef**: Mevcut yapay zeka ajanlarını haritalamak ve bağlam tüketimini ölçerek bilişsel yükü azaltmak ve çıkarım maliyetlerini düşürmek.
- **Ekip Kapsamı**: 2 Kurumsal Mimari Uzmanı + 1 Kıdemli DevOps Sorumlusu + 1 Veri Mühendisi.
- **Süre & Kilometre Taşları**: 3 ay — Ay 1: Ajan envanteri ve bağlam metrikleri; Ay 2: Yetki kurallarının uygulanması (Orchestrator's Tax); Ay 3: Optimizasyon ve kazançların ölçülmesi.
- **Başarı Kriterleri**: Ajanların çıkarım maliyetinde %30 azalma ve yanıtların ilgili olma oranında iyileşme.
- **Riskler**: Geniş bağlamlara alışmış ekiplerin değişime direnci; bağlam penceresinin kesin ölçümündeki karmaşıklık.

### Proje 2: Yapay Zeka Kod İncelemesinde Hedefli Diff Odaklı Yaklaşım
- **Hedef**: Kod inceleme ajanını (Copilot veya eşdeğeri) yapılandırarak yalnızca değiştirilen diff'e odaklanmasını sağlamak, böylece depodaki tüm dosyalara yönelik gezinme döngülerinden kaçınmak.
- **Ekip Kapsamı**: 3 Kıdemli Geliştirici + 1 Yazılım Mimarı.
- **Süre & Kilometre Taşları**: 2 ay — Hafta 1-2: Sistem talimatlarının yapılandırılması; Hafta 3-6: 50 PR üzerinde testler; Hafta 7-8: Geniş çaplı dağıtım ve ölçüm.
- **Başarı Kriterleri**: Kod inceleme maliyetinde %20 düşüş ve inceleme döngüsü süresinde azalma.
- **Riskler**: Bazı mimari incelemeler için genel bağlamın gerekli olması durumunda inceleme kalitesinde düşüş.

### Proje 3: Hassas Yapay Zeka Akışları için OHTTP Gizlilik Proxy'si POC
- **Hedef**: Hassas verilerin (İK, hukuki) işlenmesi sırasında harici LLM'lere yapılan istekleri anonimleştirmek üzere Cloudflare'in `pvcli` aracını dağıtmak.
- **Ekip Kapsamı**: 1 Güvenlik Mimarı + 1 DevOps + 1 BGYS Sorumlusu (RSSI).
- **Süre & Kilometre Taşları**: 3 ay — Ay 1: Proxy kurulumu ve birim testleri; Ay 2: Pilot iş kullanım durumu (ör: sözleşme analizi) ile entegrasyon; Ay 3: Uyumluluk denetimi ve dokümantasyon.
- **Başarı Kriterleri**: Hassas isteklerin %100'ü OHTTP proxy'si üzerinden geçerek meta veri sızıntısı olmadan iletilmesi.
- **Riskler**: LLM çağrılarında gecikme artışı; mevcut araçlarla entegrasyon karmaşıklığı.

---
**💬 Tartışmayı Başlatmak İçin Soru:** Yapay zekanın kod üretim maliyetini düşürmesiyle, karar verme sürecinizi nasıl yeniden organize edersiniz ki insan odaklı kararlar, teslimat hızı yerine uzun vadeli sahiplik maliyetine yoğunlaşsın?
