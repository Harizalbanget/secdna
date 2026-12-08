# Panduan Penggunaan Aplikasi Desktop SECDNA

Panduan lengkap langkah demi langkah penggunaan **SECDNA** (`SECDNA.app`) untuk menguji keamanan aplikasi web menggunakan metode **White-Box**, **Black-Box**, dan **Grey-Box**, termasuk pemeriksaan QA fungsional, pembacaan *Security DNA Drift*, dan ekspor laporan.

> **Bahasa & Tampilan Antarmuka:** Anda dapat mengganti bahasa aplikasi antara **Bahasa Indonesia (`ID`)** dan **English (`EN`)**, serta memilih tema **Otomatis / Gelap / Terang** (*Smart WCAG Contrast* untuk teks & tombol) langsung dari sidebar.

---

## Ringkasan 3 Metode Pengujian di SECDNA

| Mode di Menu **Audit Baru** | Bahan yang Dibutuhkan | Apa yang Diuji |
|---|---|---|
| **Audit Kode White-Box** | Folder proyek lokal | AST SAST (`tree-sitter`), kebocoran rahasia / `.env` (otomatis ter-redact), aturan Supabase RLS & Firestore, celah konfigurasi framework, serta *AI Supply-Chain & Slopsquatting Shield*. |
| **Audit Pasif / Runtime Black-Box** | URL target (`http://` / `https://`) | Inspeksi non-destruktif TLS/HTTPS, header keamanan, cookie flags, F12 Chrome DevTools (Network PII, `localStorage`, Console error, CSP, *benign XSS canary*), plus QA fungsional opsional. |
| **Audit Staging Grey-Box** | Folder proyek lokal + URL target + Cookie/Token sesi sementara | Menggabungkan White-Box + F12 terautentikasi **di memori saja** (*ephemeral*) + korelasi lintas lapisan **`Code-to-F12`** untuk mengonfirmasi temuan secara runtime (`Runtime Confirmed`). |

---

## Langkah 1 — Daftarkan Target ke **Allowlist Target**

SECDNA menerapkan **Allowlist Gate** agar pemindaian tidak pernah menyentuh aset tanpa izin.

1. Buka tab **Allowlist Target** (`Allowlist`).
2. Daftarkan target sesuai jenisnya:
   - **Folder Lokal (White-Box):**
     - **Tipe Target:** `Folder Lokal (White-Box)`
     - **Path Folder atau URL:** `/Users/nama_user/Projects/proyek-web`
   - **URL Target (Black/Grey-Box):**
     - **Tipe Target:** `URL Target (Black/Grey-Box)`
     - **Path Folder atau URL:** `https://staging.example.com` *(URL dengan path seperti `https://staging.example.com/login` otomatis dinormalisasi ke origin `https://staging.example.com`)*
3. Isi **Nama Tampilan**, **Diotorisasi Oleh**, dan **Referensi Ruang Lingkup / Tiket**.
4. Centang **Saya mengonfirmasi kepemilikan sah atau izin tertulis untuk pengujian defensif.**
5. Klik **Daftarkan ke Allowlist**.

> **Catatan:** Anda juga bisa langsung mengisi path/URL di tab **Audit Baru**; selama kotak konfirmasi kepemilikan dicentang, SECDNA otomatis mendaftarkan target tersebut ke Allowlist.

---

## Langkah 2 — Menjalankan **Audit Kode White-Box**

Lakukan pengujian kode sumber terlebih dahulu sebelum menyentuh server live.

1. Buka tab **Audit Baru** (`New Audit`).
2. Pilih kartu **Audit Kode White-Box**.
3. Pada **Folder Proyek Lokal**, klik **Pilih Folder** atau pilih dari dropdown **Pilih dari Allowlist...**.
4. Pada **Cakupan Pemetaan Kepatuhan**, pilih standar yang relevan (mis. `OWASP Top 10:2025`, `OWASP ASVS 5.0`, `CWE Top 25`, `ISO/IEC 27001`, `UU PDP (27/2022)`, `BSSN & SPBE`, `SNI ISO/IEC 27001`).
5. Centang kotak konfirmasi kepemilikan/izin tertulis.
6. Klik **Jalankan Audit Terotorisasi**.
7. Pantau progres pada panel **Telemetri Audit Langsung** hingga status menjadi **Selesai** dan muncul **Hash Security DNA**.
   - *Catatan Folder Cloud (OneDrive / iCloud Drive):* Jika ada file berstatus *online-only* (*dataless*), SECDNA otomatis melewatinya agar scan tidak macet dan melaporkannya pada temuan `SECDNA-CLOUD-001`. Aktifkan **Always Keep on This Device** di Finder jika ingin mencakup 100% file.

---

## Langkah 3 — Menjalankan **Audit Pasif / Runtime Black-Box**

Pengujian dari sisi luar (seperti pengunjung/browser tanpa membaca kode atau login).

1. Buka tab **Audit Baru** dan pilih kartu **Audit Pasif / Runtime Black-Box**.
2. Pada **URL Target Terotorisasi**, masukkan URL lengkap halaman yang ingin diperiksa (contoh: `https://staging.example.com/login`).
3. Atur **Engine Browser Hybrid**:
   - **Otomatis (Playwright -> Fallback Native CDP)** *(direkomendasikan)*: otomatis memakai Playwright jika terpasang, atau fallback ke Google Chrome/Chromium lokal via Rust CDP.
4. Atur **Profil Pembatas Kecepatan Adaptif**:
   - Gunakan **Ultra-Aman (2 RPS, Konkurensi 2)** untuk domain live/staging publik agar tidak memicu WAF/rate-limit atau membebani server.
   - Gunakan **Staging Normal (5 RPS, Konkurensi 4)** untuk server staging internal.
   - Gunakan **Localhost Cepat (20 RPS, Konkurensi 8)** untuk server lokal di komputer Anda.
5. *(Opsional)* Untuk memeriksa form/CSRF dan tautan rusak:
   - Centang **Jalankan QA Fungsional Otomatis (Form/CSRF, Download, Tautan Rusak)**.
   - Pastikan **Dry-Run Form Saja (tanpa mengirim request POST)** tetap **tercentang** saat menguji server produksi/live agar tidak mengirim data form sungguhan.
6. Centang konfirmasi kepemilikan, lalu klik **Jalankan Audit Terotorisasi**.

---

## Langkah 4 — Menjalankan **Audit Staging Grey-Box**

Mode paling menyeluruh: menguji halaman di balik login dan membuktikan temuan kode secara runtime (`Code-to-F12`).

### A. Mengambil Cookie Sesi / Token Sementara (Aman)
1. Login ke aplikasi web target memakai **akun uji khusus (*non-admin* / *staging tester*)** di Google Chrome pribadi Anda.
2. Tekan `Option + Cmd + I` (DevTools) → buka tab **Network** → klik salah satu request ke domain target → salin nilai header **`Cookie`** (contoh format: `session_id=abc123; XSRF-TOKEN=xyz789`) atau header **`Authorization: Bearer ...`**.
   - **Jangan** login menggunakan akun produksi sensitif bila belum ada jendela uji khusus.
   - SECDNA menyimpan kredensial ini **hanya di RAM** selama scan berjalan—**tidak pernah ditulis** ke SQLite, file log, maupun laporan ekspor.

### B. Menjalankan Scan Grey-Box
1. Buka tab **Audit Baru** dan pilih kartu **Audit Staging Grey-Box**.
2. Isi **Folder Proyek Lokal** (untuk korelasi kode sumber).
3. Isi **URL Target Terotorisasi** (misalnya halaman dashboard atau endpoint yang butuh login).
4. Pilih **Engine Browser Hybrid** (`Otomatis`) dan **Profil Pembatas Kecepatan Adaptif** (`Ultra-Aman` untuk server publik/live, `Staging Normal` untuk staging).
5. Pada kotak **Autentikasi Grey-Box Ephemeral (Hanya di Memori)**:
   - **Label Peran:** isi nama peran uji (mis. `member_staging`).
   - **Header Cookie Sesi:** tempel string cookie `nama=nilai; ...` **atau** isi **Token Bearer** jika aplikasi memakai JWT/API token.
6. Centang konfirmasi kepemilikan dan klik **Jalankan Audit Terotorisasi**.
7. Periksa metrik **Terkonfirmasi Code-to-F12** pada **Telemetri Audit Langsung** setelah scan selesai.

---

## Langkah 5 — Meninjau Temuan, Kepatuhan & Security DNA

1. **Tab Temuan (`Findings`):**
   - Gunakan dropdown **Semua Scan Audit** (`All Audit Scans`) untuk menyaring temuan berdasarkan nama scan audit tertentu—baik yang dijalankan manual dari **Desktop**, maupun lewat **MCP (`secdna-mcp`)** atau **CLI (`secdna-cli`)**, lengkap dengan tombol **Muat Ulang**.
   - Saring juga berdasarkan keparahan (`Critical`, `High`, `Medium`, `Low`), kategori, standar kepatuhan, atau status verifikasi (**`Terkonfirmasi Runtime`** vs **`Terdeteksi Statis`**).
   - Klik salah satu temuan untuk membuka panel **Panduan Perbaikan Terarah** yang menampilkan lokasi file/URL, **Bukti Ter-redact**, **Digest Anti-Manipulasi (SHA-256)**, **Referensi Standar Kepatuhan**, serta **Contoh Kode Aman** beserta tombol **Salin Perbaikan**.
   - Anda dapat mengubah **Status Temuan & Baseline** (misalnya `false_positive` atau `acknowledged` dengan alasan tertulis).
2. **Tab Kepatuhan & DNA (`Compliance & DNA`):**
   - Lihat cakupan pemetaan ke standar internasional (**OWASP Top 10:2025**, **OWASP API Security Top 10**, **OWASP WSTG v4.2/v5.0**) serta regulasi Indonesia (**UU PDP 27/2022**, **BSSN & SPBE**, **SNI ISO/IEC 27001**), lengkap dengan **Daftar Periksa Metodologi Pentest Defensif 6-Tahap** (*Kali-aligned*, **PTES**, **NIST SP 800-115**).
   - Pantau **Riwayat Snapshot Security DNA**: jika perbaikan kode justru melemahkan proteksi sebelumnya (misalnya menghapus header keamanan, aturan RLS, atau kontrol IDOR/BOLA), SECDNA menampilkan peringatan **DNA Drift Terdeteksi**.
3. **Tab Pemeriksaan QA (`QA Checks`) & Developer:**
   - Tinjau hasil pemeriksaan validasi form, keberadaan token CSRF, integritas file unduhan, dan tautan rusak (HTTP 404/5xx).
   - Di tab **Developer**, Anda dapat menjalankan **Perbarui Standar & Intel Patch** (termasuk toggle **Preview WSTG v5.0** serta tombol **Kembalikan Standar Sebelumnya**) dan mengatur **Pembaruan Otomatis Installer Desktop (GitHub Releases)**.

---

## Langkah 6 — Ekspor Laporan & Bukti Anti-Manipulasi

1. Buka tab **Ekspor Laporan** (`Reports`).
2. Pilih **Cakupan Scan Audit** (scan tertentu atau **Semua Temuan Tersimpan**).
3. Pilih **Format Ekspor**:
   - **HTML Eksekutif + Teknis (Siap Cetak ke PDF)** — cocok untuk presentasi ke manajemen dan tim developer.
   - **Laporan Markdown (`.md`)** — ringkas untuk dokumentasi repositori atau tiket.
   - **JSON Terstruktur (`.json`)** — untuk integrasi otomasi internal.
   - **SARIF 2.1.0** — untuk tab Security di GitHub / GitLab.
   - **Bundel Bukti Anti-Manipulasi** — menghasilkan seluruh format sekaligus ditambah file manifes checksum **SHA-256** untuk kebutuhan audit formal.
4. Pilih **Bahasa Laporan** (`id-ID` atau `en-US`) lalu klik **Pilih Lokasi & Ekspor**.
