<div align="center">

[🇺🇸 EN](README.en.md) · [🇨🇳 简中](README.zh-CN.md) · [🇯🇵 日本語](README.ja.md) · [🇰🇷 한국어](README.ko.md) · [🇫🇷 FR](README.fr.md) · [🇧🇷 PT-BR](README.pt-BR.md) · [🇹🇷 TR](README.tr.md) · [**🇮🇩 ID**](README.id.md)

# 🎬 3D Minecraft Video Director

**Ubah cerita, artikel, atau ide gameplay apa pun menjadi video pendek animasi dan sinematik 3D Minecraft yang viral.**

[![Bintang GitHub](https://img.shields.io/github/stars/kaomei/minecraft-video-director?style=flat-square)](https://github.com/kaomei/minecraft-video-director/stargazers)
![Lisensi MIT](https://img.shields.io/badge/License-MIT-16a34a?style=flat-square)

Mulai dari topik, artikel, atau naskah. Secara otomatis susun dunia voxel 3D, rigging karakter, koreografi kamera, dialog lisan, efek suara asli, dan teks kinetik menjadi prompt siap produksi.

**⚡ 100% Gratis & Sumber Terbuka. Tanpa software animasi 3D mahal, tanpa keyframing manual, siap dalam hitungan menit.**

Dioptimalkan untuk **YouTube Shorts (9:16 vertikal)**, **TikTok**, **Instagram Reels**, dan **Layar Lebar Sinematik (16:9)** pada model difusi video AI modern (Gemini Omni Flash, Sora, Runway Gen-3, Kling, Hailuo, dan Veo).

</div>

---

<table width="100%">
<tr>
<td width="33%" align="center">
<strong>Style M1 · Petualangan Voxel Klasik</strong><br>
<em>Steve & Creeper kanonik / Kabin Overworld pedesaan / Konfrontasi OTS / Cahaya matahari terik</em>
</td>
<td width="33%" align="center">
<strong>Style M2 · Komedi Karakter Ekspresif</strong><br>
<em>JJ & Kucing Tuksedo / Anggota badan lentur / Rambut ekstrusi 3D / Zoom benturan cepat / Subtitle pop kinetik</em>
</td>
<td width="33%" align="center">
<strong>Style M3 · Aksi Perumpamaan Cyberpunk</strong><br>
<em>BatPunkGirl / Iris mata sian berpendar / Senapan runduk energi / Sudut kamera Dutch hero / Hujan neon</em>
</td>
</tr>
</table>

<div align="center">

[Mulai Cepat](#mulai-cepat--instalasi) · [Matriks Gaya Visual 3D](#matriks-gaya-visual-3d) · [Arsitektur Penyutradaraan](#arsitektur-penyutradaraan--kemampuan-utama) · [Kontrak Alur Kerja Dua Fase](#kontrak-alur-kerja-penyutradaraan-dua-fase) · [Kit Thumbnail & Publikasi](#kit-thumbnail-3d-minecraft--publikasi-ctr-tinggi) · [FAQ](#pertanyaan-umum-faq)

</div>

---

## 🌟 Gambaran Umum: Apa itu 3D Minecraft Video Director?

**3D Minecraft Video Director** adalah skill AI penyutradaraan otonom yang dirancang untuk kreator konten, animator, dan saluran YouTube tanpa wajah (faceless). Tanpa perlu repot membuat model Blender yang rumit atau mengatur keyframe manual, sutradara virtual ini bertindak sebagai kru film lengkap Anda.

Sistem ini memproses setiap ide cerita melalui **Kontrak Penyutradaraan Dua Fase**:
1. **Fase A (Proposal Storyboard Sutradara)**: Merancang alur cerita menggunakan Heartbeat Engine 5 Tahap, mengunci DNA karakter, menjaga konsistensi suara latar, dan mengatur sudut kamera dalam tabel 9 kolom.
2. **Gerbang Persetujuan Pengguna Eksplisit**: Eksekusi dijeda sepenuhnya sampai Anda meninjau dan menyetujui proposal.
3. **Fase B (Prompt Produksi Mandiri 5 Tingkat)**: Menghasilkan prompt mandiri terperinci untuk model difusi video (Gemini Omni Flash, Runway Gen-3, Sora, Kling, Hailuo), lengkap dengan pembagian ketukan waktu (`[0–3s]`, `[3–7s]`, `[7–10s]`), dialog audio terkunci, dan batasan negatif anti-artefak.

---

<a id="matriks-gaya-visual-3d"></a>
## 🎨 Matriks Gaya Visual 3D

| Dimensi | Style M1 · Petualangan Voxel Klasik | Style M2 · Komedi Karakter Ekspresif | Style M3 · Aksi Perumpamaan Cyberpunk |
|---|---|---|---|
| **Nada Cerita** | Bertahan hidup, konfrontasi monster, pertahanan markas. | Lelucon slapstick, dilema gamer sehari-hari, kejahilan hewan peliharaan (estetika Maizen / Aphmau). | Fiksi ilmiah tempo cepat, infiltrasi taktis, konspirasi redstone. |
| **Karakter Utama** | Steve kanonik & monster Creeper. | JJ / anak laki-laki ekspresif & kucing tuksedo. | BatPunkGirl (rambut pirang/magenta, blazer hitam, kemeja flanel terikat). |
| **Rigging Karakter** | Sendi kotak kaku 90°, geometri kubus piksel asli 8×8×8. | Sendi lentur halus, rambut terangkat 3D (0,5–1,0 voxel). | Rig taktis artikulasi penuh, mata sian bersinar, senapan energi 3D. |
| **Dunia Voxel** | Grid kubus 1 meter presisi, kayu ek terkupas, batu berlumut. | Interior nyaman, lantai kayu ek mengkilap, balok kue dan dekorasi. | Gang kota cyberpunk, bata merah tua, pantulan aspal basah. |
| **Pencahayaan** | Estetika Shaders, matahari terik atau obor hangat dengan bayangan tajam. | Ambient occlusion studio lembut, lampu sorot hangat. | Kontras tinggi neon noir, cahaya pendar sian di atas voxel basah. |
| **Kamera Utama** | Over-The-Shoulder (OTS) (lensa 35mm, sudut 20°–25° ke bawah). | Medium shot komedi (50mm) + Zoom benturan cepat 4 frame (85mm). | Sudut rendah dramatis Dutch Hero (lensa 24mm, sudut 25°–35° ke atas). |

---

<a id="arsitektur-penyutradaraan--kemampuan-utama"></a>
## 📐 Arsitektur Penyutradaraan & Kemampuan Utama

### 1. Engine Heartbeat Retensi Tinggi 5 Tahap
- **Tahap 1 · Kait Emas (0–3s)**: Krisis mendadak atau pemicu suara langsung (desisan Creeper `ssssss...`, suara ramuan jatuh). Tanpa intro lambat.
- **Tahap 2 · Mematahkan Asumsi (3–10s)**: Logika bertahan hidup Minecraft gagal secara mengejutkan.
- **Tahap 3 · Kekacauan Meningkat (10–20s)**: Tekanan berlipat ganda, bala bantuan monster berdatangan, atau jebakan redstone runtuh.
- **Tahap 4 · Klimaks Slapstick atau Taktis (20–25s)**: Puncak ledakan cerita atau kemenangan taktis penuh kejutan.
- **Tahap 5 · Penutup Diskusi Interaktif (25–30s)**: Pertanyaan menarik untuk memicu perdebatan penonton di kolom komentar.

### 2. Format Vertikal 9:16 & Subtitle Kinetik
- Dirancang untuk YouTube Shorts / TikTok / Reels dengan pergantian sudut pandang tiap 1,5 hingga 2,5 detik.
- Zona aman subtitle di sepertiga atas (`y = 18%–30%`) agar tidak terhalang oleh tombol antarmuka aplikasi seluler.
- Huruf ultra-tebal (**Lilita One** / **Montserrat Black**) dengan garis luar hitam tegas dan animasi pop dinamis.
- Dialog suara latar dibatasi tepat pada **18–25 kata per klip 10 detik**.

---

<a id="mulai-cepat--instalasi"></a>
## 🚀 Mulai Cepat & Instalasi

Cukup berikan instruksi ini kepada asisten AI koding Anda (Codex, Claude Code, Cursor, Antigravity):

```text
Instal Skill ini untuk saya:
https://github.com/kaomei/minecraft-video-director

Setelah terinstal, langsung baca file SKILL.md.
Jelaskan gaya visual 3D Minecraft (M1, M2, M3), alur kerja dua fase, dan engine Heartbeat.
Tanyakan topik saya, rasio aspek, durasi, dan gaya visual yang diinginkan untuk memulai.
```

---

<a id="kit-thumbnail-3d-minecraft--publikasi-ctr-tinggi"></a>
## 🖼️ Kit Thumbnail 3D Minecraft & Publikasi CTR Tinggi

Setelah Fase B selesai, sistem menyediakan paket metadata publikasi lengkap:
1. **Prompt Thumbnail 3D** dengan kontras tinggi, ekspresi wajah 3D, dan pencahayaan volumetrik.
2. **5 Variasi Judul Ber-CTR Tinggi** berdasarkan pola viral terbukti.
3. **Deskripsi & Tag SEO** lengkap dengan bab bertanda waktu.
4. **Komentar Sematan Interaktif** untuk mendongkrak algoritma engagement.
5. **Daftar Periksa Kualitas Pra-Publikasi** (zona aman ponsel, keterbacaan ukuran 100px, kualitas voxel).

---

<a id="pertanyaan-umum-faq"></a>
## ❓ Pertanyaan Umum (FAQ)

### Q1: Apakah 3D Minecraft Video Director benar-benar 100% gratis dan open source?
**Ya.** Lisensi MIT memungkinkan penggunaan bebas tanpa biaya langganan apa pun.

### Q2: Bagaimana menjaga konsistensi karakter antarklip video AI?
Menggunakan **Kunci DNA Rig Karakter** yang menyatakan ulang proporsi kubus, tekstur pakaian, dan ciri khas visual di setiap prompt.

### Q3: Apakah saya perlu menguasai Blender?
**Tidak.** Seluruh penyutradaraan diarahkan melalui prompt AI terstruktur. Tidak diperlukan software 3D atau komputer ber-GPU mahal.

---

## 📄 Lisensi

Didistribusikan di bawah **Lisensi MIT**. Lihat file `LICENSE` untuk informasi lebih lengkap.
Dibuat dengan dedikasi untuk komunitas kreator 3D Minecraft di seluruh dunia.
