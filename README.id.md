**🌐 Bahasa:** [English](README.md) · [简体中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · [Español](README.es.md) · [العربية](README.ar.md) · [Français](README.fr.md) · [বাংলা](README.bn.md) · [Português](README.pt.md) · **Bahasa Indonesia** · [اردو](README.ur.md)

# all_license_na

**Kumpulan terpelihara berisi 13 templat lisensi khusus NA-1.3 bagi proyek yang ingin menetapkan batas NO ANTHROPIC / NO CLAUDE khusus untuk suatu karya, tanpa dipaksa memakai satu jalur lisensi bergaya MIT.**

[Lisensi repositori: GPL-3.0-only](LICENSE) · [Templat contoh: MITNA-1.3](MITna.md) · **Versi: 1.3.1** · [Catatan perubahan](CHANGELOG.md)

> Repositori ini berisi teks lisensi dan dokumentasi penerapan; bukan alat runtime atau sistem kontrol akses teknis. Templat NA merupakan ketentuan khusus bertipe source-available, bukan lisensi open-source standar yang disetujui OSI. Sebelum menerapkannya, baca lisensi lengkap yang dipilih dan [batasan hukumnya](LEGAL.md).

---

## 1. Apa itu proyek ini?

all_license_na memperluas gagasan proyek upstream [the-shop/mitnc](https://github.com/the-shop/mitnc) ke beberapa lisensi dasar. Setiap templat dasar saat ini mempertahankan seluruh teks lisensi asli yang sesuai, lalu menambahkan adendum NA-1.3 yang seragam.

Tiga belas templat mencakup keluarga lisensi MIT, Apache-2.0, BSD-2-Clause, BSD-3-Clause, GPL-2.0, GPL-3.0, AGPL-3.0, LGPL-2.1, MPL-2.0, EPL-2.0, BSL-1.0, CC0-1.0, dan Unlicense.

Pembedaan kebijakan utamanya **khusus untuk karya terkait**: siapa pun yang dengan sadar mengirimkan Work yang tercakup atau Protected Material ke produk Claude / Anthropic untuk diproses akan dikecualikan sehubungan dengan Work tersebut. Penggunaan Claude untuk pekerjaan yang tidak terkait tidak dengan sendirinya menciptakan larangan permanen berdasarkan identitas seseorang. Cakupan, definisi, pengecualian, dan kewajiban penerusan ketentuan secara tepat tercantum dalam berkas lisensi lengkap yang dipilih.

### Jalur cepat

1. Bandingkan proyek ini, upstream, dan fork komunitas representatif pada bagian 2.
2. Pilih lisensi dasar dari [matriks lisensi](#3-matriks-lisensi).
3. Ikuti [panduan instalasi](INSTALLATION.md), ganti placeholder hak cipta yang relevan, dan pertahankan seluruh teks lisensi.
4. Cantumkan nama lisensi lengkap dan pengenal khusus LicenseRef dalam dokumentasi proyek serta metadata paket.

---

## 2. Mengapa memilih all_license_na dibandingkan MITNC upstream atau fork lain?

Tujuannya bukan menyatakan bahwa semua proyek turunan lebih buruk atau satu kebijakan cocok untuk semua. Perbedaan praktisnya adalah gabungan **pilihan berbagai lisensi dasar, kebijakan NA-1.3 yang khusus untuk suatu karya, serta alur penerapan dan validasi bersama**.

| Dimensi | upstream the-shop/mitnc | Turunan komunitas representatif | all_license_na |
|---|---|---|---|
| Pilihan lisensi dasar | MITNC-1.0 bergaya MIT sebagai jalur utama | Umumnya berfokus pada kebijakan atau perubahan dokumentasi tertentu | 13 keluarga lisensi dasar, masing-masing dengan templat NA-1.3 |
| Entitas yang dikecualikan | Mendefinisikan Anthropic, afiliasi tertentu, perwakilan, dan sistem yang dioperasikan Anthropic | Sebagian fork mengusulkan pengecualian entitas, penggunaan, atau penyerahan hasil yang lebih luas | NA-1.3 mendefinisikan Anthropic Group, hubungan kepemilikan/kendali, dan aktivitas terarah tertentu |
| Pemrosesan Claude | MITNC-1.0 terutama mengecualikan Anthropic dan sistemnya; teksnya tetap mengizinkan pengguna independen memakai alat pilihan sendiri untuk tujuan non-Anthropic mereka | Contohnya, proposal MITNC-1.1 dari CipherLaw memperluas bahasa pengecualian dan penyerahan hasil | Pengiriman Work secara sadar ke produk Claude / Anthropic dibatasi untuk Work tersebut; penggunaan Claude pada pekerjaan yang tidak terkait tidak menimbulkan larangan pribadi permanen |
| Kewajiban berbagi kode sumber tambahan | Bukan ketentuan inti MITNC-1.0 | Beberapa proposal menguji kewajiban opt-in yang lebih ketat | Varian lama CS-1.0 dengan nama tersendiri tetap tersedia; tidak ditambahkan diam-diam ke 13 templat NA-1.3 saat ini |
| Materi penerapan | Menyediakan panduan instalasi, metadata paket, dan badge | Sebagian fork menambahkan catatan akses opsional, badge, atau metrik adopsi | Panduan instalasi bersama, contoh metadata, konvensi provenance, validator, dan GitHub Actions |
| Pemeliharaan dan keterlacakan | Dipelihara proyek upstream | Bervariasi menurut fork | Templat berversi, alur kontribusi, pemeriksaan CI, dan catatan tinjauan upstream terpisah |

**Branch representatif yang diperiksa:** [CipherLaw / expand-anthropic-exclusion](https://github.com/CipherLaw/mitnc/tree/expand-anthropic-exclusion), [try-works / add-optional-tracking](https://github.com/try-works/mitnc/tree/add-optional-tracking), [delip / add_declauded_badge](https://github.com/delip/mitnc/tree/add_declauded_badge), [nagisanzenin / docs/adoption-metrics](https://github.com/nagisanzenin/mitnc/tree/docs/adoption-metrics), [Priestru / extend-exclusion-to-anthropic-model-users](https://github.com/Priestru/mitnc/tree/extend-exclusion-to-anthropic-model-users), dan [welcome-to-the-sunny-side / only-claude](https://github.com/welcome-to-the-sunny-side/mitnc/tree/only-claude). Ini adalah contoh representatif, bukan klaim bahwa semua fork upstream telah diaudit. Cakupan dan temuannya didokumentasikan di [UPSTREAM.en.md](UPSTREAM.en.md).

### Kapan memilih masing-masing alternatif?

- **Pilih MITNC upstream** jika lisensi sederhana bergaya MIT sudah cukup dan batas kebijakannya sesuai kebutuhan Anda.
- **Pilih all_license_na** jika ingin mempertahankan keluarga lisensi dasar lain, memerlukan pembatasan pemrosesan NA-1.3 khusus untuk suatu karya, atau membutuhkan materi instalasi, metadata, dan validasi yang terpadu.
- **Gunakan juga kontrol akses tingkat alat** jika tujuan Anda mencegah program atau agent lokal membaca berkas. Lisensi bukan penghalang teknis dan tidak dapat sendirian mencegah unduhan, scraping, atau pemrosesan model.

Proyek independen [jiwangyihao/no-anthropic-licenses](https://github.com/jiwangyihao/no-anthropic-licenses) menyediakan 22 profil lisensi dan analisis kompatibilitas. [d2e2f2/vnac-license](https://github.com/d2e2f2/vnac-license) menyediakan FAQ penerapan, contoh metadata, dan otomasi. Cakupan serta kompromi desainnya berbeda; proyek ini tidak mengklaim memiliki katalog terbesar.

---

## 3. Matriks lisensi

Ketiga belas templat dasar saat ini menggunakan NA-1.3. Pengenal khusus di bawah diawali LicenseRef karena merupakan teks lisensi khusus, bukan pengenal lisensi standar SPDX.

| Berkas | Lisensi asli | ID SPDX asli | Pengenal khusus |
|---|---|---|---|
| [Apache-2.0na.md](Apache-2.0na.md) | Apache License 2.0 | Apache-2.0 | LicenseRef-Apache-2.0NA-1.3 |
| [GPL-3.0na.md](GPL-3.0na.md) | GNU General Public License v3.0 | GPL-3.0-only | LicenseRef-GPL-3.0NA-1.3 |
| [MITna.md](MITna.md) | MIT License | MIT | LicenseRef-MITNA-1.3 |
| [BSD-2-Clause-na.md](BSD-2-Clause-na.md) | BSD 2-Clause | BSD-2-Clause | LicenseRef-BSD-2-Clause-NA-1.3 |
| [BSD-3-Clause-na.md](BSD-3-Clause-na.md) | BSD 3-Clause | BSD-3-Clause | LicenseRef-BSD-3-Clause-NA-1.3 |
| [BSL-1.0na.md](BSL-1.0na.md) | Boost Software License 1.0 | BSL-1.0 | LicenseRef-BSL-1.0NA-1.3 |
| [CC0-1.0na.md](CC0-1.0na.md) | Creative Commons Zero 1.0 | CC0-1.0 | LicenseRef-CC0-1.0NA-1.3 |
| [EPL-2.0na.md](EPL-2.0na.md) | Eclipse Public License 2.0 | EPL-2.0 | LicenseRef-EPL-2.0NA-1.3 |
| [AGPL-3.0na.md](AGPL-3.0na.md) | GNU Affero General Public License v3.0 | AGPL-3.0-only | LicenseRef-AGPL-3.0NA-1.3 |
| [GPL-2.0na.md](GPL-2.0na.md) | GNU General Public License v2.0 | GPL-2.0-only | LicenseRef-GPL-2.0NA-1.3 |
| [LGPL-2.1na.md](LGPL-2.1na.md) | GNU Lesser General Public License v2.1 | LGPL-2.1-only | LicenseRef-LGPL-2.1NA-1.3 |
| [MPL-2.0na.md](MPL-2.0na.md) | Mozilla Public License 2.0 | MPL-2.0 | LicenseRef-MPL-2.0NA-1.3 |
| [Unlicense-na.md](Unlicense-na.md) | The Unlicense | Unlicense | LicenseRef-Unlicense-NA-1.3 |

### Materi lama yang terpisah

[MITna-cs.md](MITna-cs.md) dan [NA-CS-1.0-addendum.md](NA-CS-1.0-addendum.md) merupakan materi lama NA-1.2 + CS-1.0. Keduanya bukan bagian dari 13 templat dasar NA-1.3 saat ini. Jangan tambahkan addendum lama ke templat NA-1.3 saat ini.

---

## 4. Instalasi dan penerapan

Mulailah dari [panduan instalasi dan migrasi](INSTALLATION.md). Panduan tersebut mencakup:

- pemilihan dan pengunduhan berkas lisensi;
- mempertahankan teks asli dan seluruh addendum NA;
- mengganti placeholder hak cipta;
- instalasi aman tanpa diam-diam menimpa LICENSE yang sudah ada;
- metadata paket npm, Rust, Python, dan Maven;
- badge dan referensi sumber yang dapat direproduksi.

Untuk pengujian cepat, berkas raw dapat diunduh dari branch main saat ini. main dapat berubah dan bukan rilis yang dipatok. Tag v1.3.0 bersifat historis dan menunjuk generasi NA-1.2 sebelumnya; jangan gunakan sebagai referensi tetap untuk templat NA-1.3 saat ini. Untuk penerapan yang dapat direproduksi, tinjau commit yang tepat dan patok SHA commit lengkapnya.

---

## 5. Validasi, pemeliharaan, dan kontribusi

Repositori ini menyertakan skrip validasi dan workflow GitHub Actions untuk memeriksa penanda lisensi, integritas teks asli, dan atribusi wajib. Untuk berkontribusi, ikuti [CONTRIBUTING.md](CONTRIBUTING.md).

- Fork repositori dan kerjakan branch Anda sendiri.
- Pertahankan teks lisensi asli secara verbatim, provenance, dan pengenal LicenseRef khusus.
- Saat menambahkan templat, perbarui README serta pemetaan validator.
- Jalankan skrip validasi sebelum membuka Pull Request.
- Branch main adalah baseline yang dipelihara; perubahan langsung ditinjau oleh penulis.

Repositori ini sendiri menggunakan lisensi standar **GPL-3.0-only**. Templat khusus GPL-3.0NA adalah pilihan lisensi terpisah untuk karya yang dilisensikan secara terpisah; bukan lapisan kumulatif kedua yang diterapkan pada salinan repositori yang sama. Lihat [LEGAL.md](LEGAL.md).

---

## 6. Dokumentasi dan riset

| Dokumen | Cakupan |
|---|---|
| [INSTALLATION.md](INSTALLATION.md) | Instalasi, migrasi, placeholder, metadata, badge, dan pematokan versi |
| [ADOPTION.md](ADOPTION.md) | Pemberitahuan TDM opt-out, kontrol self-hosted, catatan verifikasi opsional, dan batas watermark |
| [LEGAL.md](LEGAL.md) | Status source-available, pemisahan GPL-3.0 / GPL-3.0NA, cakupan NA-1.3, dan batas CS-1.0 lama |
| [UPSTREAM.en.md](UPSTREAM.en.md) | Issue dan PR upstream, perbandingan fork representatif, keunggulan dan kekurangan yang tersisa |
| [CONTRIBUTING.md](CONTRIBUTING.md) | Aturan kontribusi, provenance, dan validasi |
| [CHANGELOG.md](CHANGELOG.md) | Riwayat versi proyek |

---

## 7. Batasan penting

- NA-1.3 adalah teks lisensi khusus bertipe source-available, bukan lisensi open-source yang disetujui OSI. Jangan memberi label templat NA hanya dengan MIT, GPL, Apache, atau ID SPDX asli lainnya.
- Gunakan templat hanya untuk karya yang haknya Anda miliki atau yang penggunaannya kembali Anda izinkan. Jangan menghapus pemberitahuan dependensi pihak ketiga.
- LICENSE root adalah GPL-3.0-only standar. GPL-3.0NA adalah templat LicenseRef khusus yang terpisah. Jangan menggambarkan keduanya sebagai lisensi ganda kumulatif yang bebas konflik untuk karya yang sama.
- Ketiga belas templat saat ini adalah NA-1.3. Materi CS-1.0 lama berbasis NA-1.2 dan harus tetap terpisah.
- Ketentuan lisensi tidak secara teknis mencegah akses, crawling, pengunduhan, atau pelatihan. Untuk pembatasan teknis, gunakan izin repositori, autentikasi, dan kontrol akses deployment.
- Keterlaksanaan, proporsionalitas, dan kompatibilitas dapat berbeda menurut yurisdiksi. Ini bukan nasihat hukum; minta peninjauan pengacara yang kompeten untuk penggunaan penting.

**Penulis:** Qxw. Hak cipta atas teks lisensi asli tetap dimiliki oleh pemegang hak masing-masing.
