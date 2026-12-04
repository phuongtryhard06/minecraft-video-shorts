<div align="center">

[🇺🇸 EN](README.en.md) · [🇨🇳 简中](README.zh-CN.md) · [🇯🇵 日本語](README.ja.md) · [🇰🇷 한국어](README.ko.md) · [🇫🇷 FR](README.fr.md) · [🇧🇷 PT-BR](README.pt-BR.md) · [**🇹🇷 TR**](README.tr.md) · [🇮🇩 ID](README.id.md)

# 🎬 3D Minecraft Video Director

**Herhangi bir hikayeyi, makaleyi veya oyun fikrini viral 3D Minecraft animasyon Shorts ve sinematik videolara dönüştürün.**

[![GitHub Yıldızları](https://img.shields.io/github/stars/kaomei/minecraft-video-director?style=flat-square)](https://github.com/kaomei/minecraft-video-director/stargazers)
![MIT Lisansı](https://img.shields.io/badge/License-MIT-16a34a?style=flat-square)

Bir konu, makale veya senaryo ile başlayın. 3D voksel dünyalarını, karakter donanımını, kamera açılarını, sesli diyalogları, orijinal ses efektlerini ve dinamik altyazıları otomatik olarak prodüksiyona hazır istemlere dönüştürün.

**⚡ %100 Ücretsiz ve Açık Kaynak. Pahalı 3D animasyon programlarına veya manuel anahtar kare ayarlarına gerek yok, dakikalar içinde hazır.**

**YouTube Shorts (9:16 dikey)**, **TikTok**, **Instagram Reels** ve **Sinematik Geniş Ekran (16:9)** için modern yapay zeka video difüzyon modellerinde (Gemini Omni Flash, Sora, Runway Gen-3, Kling, Hailuo ve Veo) optimize edilmiştir.

</div>

---

<table width="100%">
<tr>
<td width="33%" align="center">
<strong>Style M1 · Klasik Voksel Macerası</strong><br>
<em>Kanonik Steve & Creeper / Rustik Overworld kulübesi / Omuz üstü (OTS) yüzleşme / Parlak gün ışığı</em>
</td>
<td width="33%" align="center">
<strong>Style M2 · İfadeli Karakter Komedisi</strong><br>
<em>JJ & Smokin Kedi / Esnek bükülebilir uzuvlar / 3D kabartmalı saç / Hızlı vuruş yakınlaştırma / Kinetik pop altyazılar</em>
</td>
<td width="33%" align="center">
<strong>Style M3 · Siberpunk Aksiyon Meseli</strong><br>
<em>BatPunkGirl / Parlayan camgöbeği gözler / Enerji keskin nişancı tüfeği / Hollanda açılı kahraman çekimi / Neon yağmur</em>
</td>
</tr>
</table>

<div align="center">

[Hızlı Başlangıç](#hızlı-başlangıç--kurulum) · [3D Görsel Stil Matrisi](#3d-görsel-stil-matrisi) · [Yönetmenlik Mimarisi](#yönetmenlik-mimarisi--temel-yetenekler) · [İki Aşamalı İş Akışı Sözleşmesi](#i̇ki-aşamalı-yönetmenlik-i̇ş-akışı-sözleşmesi) · [Küçük Resim & Yayınlama Kiti](#yüksek-ctrli-3d-minecraft-küçük-resim--yayınlama-kiti) · [SSS](#sıkça-sorulan-sorular-sss)

</div>

---

## 🌟 Genel Bakış: 3D Minecraft Video Director Nedir?

**3D Minecraft Video Director**, içerik üreticileri, animatörler ve yüzü görünmeyen (faceless) YouTube kanalları için tasarlanmış otonom bir yapay zeka yönetmenlik becerisidir. Blender'da karmaşık modelleme veya elle animasyon kareleri hazırlamak yerine sanal film ekibiniz gibi çalışır.

Tüm içerikler titiz bir **İki Aşamalı Yönetmenlik İş Akışı Sözleşmesi** üzerinden üretilir:
1. **Aşama A (Yönetmen Taslak Önerisi)**: 5 Aşamalı Kalp Atışı (Heartbeat) Motoru ile hikaye akışını kurgular, karakter DNA'sını sabitler, ses tonu sürekliliğini korur ve 9 sütunlu çekim tablosunda kamera açılarını belirler.
2. **Açık Kullanıcı Onay Kapısı**: Siz öneriyi inceleyip onaylayana kadar üretim tamamen durur.
3. **Aşama B (Bağımsız 5 Katmanlı Prodüksiyon İstemleri)**: Video difüzyon modelleri için bağımsız, eksiksiz istemler (mikro zaman dilimleri `[0–3s]`, `[3–7s]`, `[7–10s]`, sesli diyalog kilitleri ve hata önleyici negatif istemler) üretir.

---

<a id="3d-görsel-stil-matrisi"></a>
## 🎨 3D Görsel Stil Matrisi

| Boyut | Style M1 · Klasik Voksel Macerası | Style M2 · İfadeli Karakter Komedisi | Style M3 · Siberpunk Aksiyon |
|---|---|---|---|
| **Anlatım Tonu** | Hayatta kalma mücadelesi, yaratık yüzleşmeleri, üs savunması. | Eğlenceli durum komedisi, oyuncu ikilemleri, evcil hayvan yaramazlıkları (Maizen / Aphmau tarzı). | Yüksek tempolu bilimkurgu, taktik sızma, kızıltaş komploları. |
| **Baş Karakterler** | Kanonik Steve & Creeper yaratığı. | JJ (çizgili kazaklı çocuk) & smokin kedi. | BatPunkGirl (çift renkli saç, siyah ceket, ekoseli gömlek). |
| **Donanım (Rig)** | 90 derece sert eklemler, özgün 8×8×8 piksel küp geometri. | Pürüzsüz bükülebilir eklemler, 3D kabartmalı saç (0,5–1,0 voksel). | Taktik hareketli donanım, parlayan gözler, 3D enerji tüfeği. |
| **Voksel Dünyası** | 1 metrelik katı ızgara, soyulmuş meşe kütüğü, yosunlu taş. | Sıcak iç mekan, cilalı meşe zemin, pasta blokları. | Siberpunk ara sokak, kırmızı tuğla, ıslak zemin yansımaları. |
| **Aydınlatma** | Shaders estetiği, parlak güneş ışığı veya meşale aydınlatması. | Yumuşak stüdyo ortam ışığı, sıcak yönlü ışık, hafif alan derinliği. | Yüksek kontrastlı neon noir, ıslak bloklarda yansıyan ışıklar. |
| **Ana Kamera** | Omuz Üstü (OTS) (35mm lens, 20°–25° aşağı eğim). | İfadeli Komedi Orta Plan (50mm) + 4 karelik hızlı darbe yakınlaştırma (85mm). | Alçak Açı Hollanda Planı (24mm geniş açı, 25°–35° yukarı eğim). |

---

<a id="yönetmenlik-mimarisi--temel-yetenekler"></a>
## 📐 Yönetmenlik Mimarisi & Temel Yetenekler

### 1. Yüksek İzlenme Süreli 5 Aşamalı Kalp Atışı Motoru
- **Aşama 1 · Altın Kanca (0–3s)**: Ani kriz veya sesli tetikleyici (Creeper fitil sesi `ssssss...`). Yavaş girişler tamamen elenir.
- **Aşama 2 · Varsayımların Yıkılması (3–10s)**: Standart hayatta kalma mantığı beklenmedik şekilde çöker.
- **Aşama 3 · Tırmanan Kaos (10–20s)**: Baskı artar, yaratık sürüleri gelir veya kızıltaş tuzakları tetiklenir.
- **Aşama 4 · Doruk Noktası (20–25s)**: Hikayenin zirvesi ve en yüksek etki anı.
- **Aşama 5 · Kapanış & Etkileşim Sorusu (25–30s)**: Yorum bölümünü canlandıracak kışkırtıcı bir soru.

### 2. Dikey 9:16 Formatı & Kinetik Altyazılar
- YouTube Shorts / TikTok / Reels için 1,5 ila 2,5 saniyede bir kamera açısı değişimi.
- Mobil arayüz butonlarının altında kalmaması için altyazı güvenli alanı üst üçte birlik bölüme (`y = %18–%30`) yerleştirilir.
- Kalın yazı tipleri (**Lilita One** / **Montserrat Black**) ile siyah kenarlıklı, zıplayan dinamik pop animasyonları.
- Sesli anlatım her 10 saniyelik klip için tam olarak **18–25 kelime** ile sınırlandırılır.

---

<a id="hızlı-başlangıç--kurulum"></a>
## 🚀 Hızlı Başlangıç & Kurulum

Yapay zeka kodlama asistanınıza (Codex, Claude Code, Cursor, Antigravity) şu talimatı verin:

```text
Bu Beceriyi benim için kur:
https://github.com/kaomei/minecraft-video-director

Kurulduktan sonra hemen SKILL.md dosyasını oku.
3D Minecraft görsel stillerini (M1, M2, M3), iki aşamalı iş akışını ve Kalp Atışı Motorunu açıkla.
Başlamak için konum, ekran oranım, sürem ve hedef stilim hakkında sorular sor.
```

---

<a id="yüksek-ctrli-3d-minecraft-küçük-resim--yayınlama-kiti"></a>
## 🖼️ Yüksek CTR'li 3D Minecraft Küçük Resim & Yayınlama Kiti

Aşama B sonrasında eksiksiz bir yayın paketi oluşturulur:
1. **3D Küçük Resim İstemi**: Yüksek kontrast, zengin yüz ifadeleri ve hacimsel aydınlatma.
2. **5 Yüksek Tıklanma Oranlı Başlık Önerisi**: Kanıtlanmış viral şablonlara dayalı başlıklar.
3. **SEO Açıklaması ve Etiket Bankası**: Zaman damgalı bölümler ve anahtar kelimeler.
4. **Sabitlenmiş Yorum Kancası**: Yorumlarda tartışma başlatacak sorular.
5. **Yayın Öncesi Kalite Kontrol Listesi**: Mobil güvenli alanlar, 100px okunabilirlik ve voksel uyumu kontrolleri.

---

<a id="sıkça-sorulan-sorular-sss"></a>
## ❓ Sıkça Sorulan Sorular (SSS)

### Q1: 3D Minecraft Video Director gerçekten tamamen ücretsiz mi?
**Evet.** MIT Lisansı ile yayınlanmıştır; gizli ücret veya abonelik yoktur.

### Q2: Karakter görünümünün sahneler arasında bozulması nasıl önlenir?
Her istemde karakterin blok oranlarını, kıyafet dokularını ve ayırt edici görsel unsurlarını yeniden tanımlayan **Karakter Rig DNA Kilidi** kullanılır.

### Q3: Blender bilmeme veya pahalı bir bilgisayara ihtiyacım var mı?
**Hayır.** Tüm yönetmenlik bulut tabanlı modeller üzerinde çalışan yapılandırılmış istemlerle yürütülür.

---

## 📄 Lisans

**MIT Lisansı** altında dağıtılmaktadır. Detaylar için `LICENSE` dosyasına göz atın.
Dünyanın dört bir yanındaki 3D Minecraft üreticileri için tutkuyla geliştirildi.
