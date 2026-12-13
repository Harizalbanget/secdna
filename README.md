# SECDNA — Security Engine for Code, Database, Network & Application

> **Deep Security DNA Audit & Safe Real-World Testing for Modern Web & Vibe Coders**

![Platform](https://img.shields.io/badge/macOS-Apple%20Silicon%20(M1%2B)-000000?style=flat-square&logo=apple)
![Engine](https://img.shields.io/badge/Core-Rust%20%2B%20Tauri%20v2-10B981?style=flat-square&logo=rust)
![Compliance](https://img.shields.io/badge/Standards-OWASP%202025%20%7C%20UU%20PDP%20%7C%20BSSN-06B6D4?style=flat-square)
![MCP](https://img.shields.io/badge/MCP-Gemini%20Antigravity%20Ready-3B82F6?style=flat-square)
![Languages](https://img.shields.io/badge/UI-English%20(US)%20%7C%20Bahasa%20Indonesia-64748B?style=flat-square)

**SECDNA** adalah aplikasi desktop *local-first* berbasis **Rust** yang dirancang khusus untuk **macOS Apple Silicon (M1 / M2 / M3 / M4)**. SECDNA menguji keamanan, kepatuhan regulasi, dan kualitas fungsional aplikasi web dari berbagai framework (Next.js, React, Vue, Laravel, Django, FastAPI, Express, Supabase, Firebase, dsb.)—baik yang dibangun dengan pendekatan **vibecoding** maupun oleh tim engineering profesional.

> **Cakupan Repositori Publik:** Repositori ini menyediakan **installer resmi (`.dmg`), binary `secdna-mcp` & `secdna-cli`, checksum SHA-256, dan dokumentasi teknis penggunaan**. Kode sumber (*source code*) bersifat proprietary dan tidak dipublikasikan di repositori ini.

---

## Mengapa SECDNA?

| Pilar Keunggulan | Penjelasan Teknis |
|---|---|
| **Tri-Surface Single Rust Engine** | Satu engine lokal menggerakkan **Aplikasi Desktop macOS**, **MCP Server (`secdna-mcp`)** untuk Gemini Antigravity, dan **Headless CLI (`secdna-cli`)** untuk CI/CD. |
| **Cross-Layer `Code-to-F12` Proof** | Mengorelasikan temuan statis di kode sumber dengan bukti nyata di browser Chromium CDP (`RuntimeConfirmed`) untuk menekan *false positive*. |
| **Security DNA & Drift Guard** | Merekam sidik jari postur keamanan (header, CSP, RLS, aturan DB, middleware) dan memberi peringatan otomatis jika revisi kode/AI melemahkan proteksi sebelumnya. |
| **Dual Compliance & Open Pentest Methodology** | Pemetaan otomatis ke **OWASP Top 10:2025**, **OWASP WSTG v4.2/v5.0**, **OWASP MASVS v2 (Android)**, **OWASP API Security Top 10**, **OWASP ASVS 5.0**, **CWE Top 25**, **PTES**, **NIST SP 800-115**, **ISO/IEC 27001**, **SNI ISO/IEC 27001**, **UU PDP No. 27/2022**, dan **BSSN/SPBE**. |
| **Safe & Anti-Block by Design** | Wajib konfirmasi *Allowlist*, *rate-limiter* adaptif, *automatic backoff* pada HTTP 429/503, serta verifikasi XSS berbasis *benign canary* (tanpa *exploit payload* destruktif). |
| **100% Local-First** | Source code, file `.env`, dan sesi autentikasi Grey-Box tidak pernah diunggah ke server cloud pihak ketiga. |

---

## Fitur Utama

1. **Tiga Mode Audit:** **White-Box** (audit repositori lokal), **Grey-Box** (kode + kredensial *staging* sementara di memori), dan **Black-Box Passive/Runtime**.
2. **Source Code SAST & Anti-Pattern Vibecoding:** Analisis AST (`tree-sitter`) untuk mendeteksi variabel rahasia di klien (`NEXT_PUBLIC_*`, `VITE_*`), *hardcoded secrets* (dengan *redaction* wajib), *debug mode*, CORS permisif, dan celah otorisasi API.
3. **Database & BaaS Auditor:** Audit migrasi SQL Supabase (Row Level Security / RLS), aturan `firestore.rules`, serta potensi SQL *injection* pada raw query & ORM (dengan filter akurat untuk parameter binding `?`).
4. **AI Supply-Chain & Daily Security Intel Feed (OSV.dev + CISA KEV + EOL):** Deteksi paket *typosquatting/slopsquatting* (Damerau-Levenshtein), versi tidak terkunci (`*`/`latest`), kerentanan CVE dari lockfile (`package-lock.json`, `composer.lock`, `requirements.txt`, `Cargo.lock`, `go.mod`), status **CISA KEV (Actively Exploited)**, serta runtime/framework **End-of-Life** (**OWASP A03:2025**) — semuanya dicocokkan 100% lokal via `secdna_intel.db` yang disinkronkan manual/terjadwal dari GitHub Release `intel-latest` (`secdna-cli update-db`).
5. **Inspeksi F12 / Browser DevTools Otomatis (Hybrid Engine):** Menggunakan **Native Rust CDP** (Google Chrome/Brave/Edge) dengan dukungan opsional **Playwright Sidecar** untuk memeriksa kebocoran PII/NIK di tab Network, token OAuth/JWT di `localStorage` & parameter query URL, flag cookie, error Console, pelanggaran CSP pihak ketiga, navigasi rute SPA (`#hash`), dan *output encoding* XSS.
6. **Automated Functional QA:** Pengujian otomatis validasi form, keberadaan token CSRF, integritas tombol/tautan *download* (HTTP 200, `Content-Disposition`, MIME, ukuran file), rute SPA, dan deteksi *broken links* (404/5xx).
7. **Safe IDOR / BOLA, Vibecoding Mutation & Modern 2025/2026 Web/API Suite:** Pengujian **Multi-Identity Differential Replay** khusus `GET`/`HEAD` (dengan kontrak `is_public`, `expected_unauthenticated_status`, dan `spoof_headers`) + SAST/AST untuk *mutation IDOR* (`POST`/`PATCH`/`PUT`/`DELETE`), header bypass, `user_metadata` role trust, BOPLA, JWT `alg: none`, GraphQL/OpenAPI/Debug surface, SSRF hygiene, OWASP A10:2025 *fail-open*, dan OWASP LLM 2025—dengan **Security DNA Baseline terisolasi per jenis pengujian** agar bebas false-positive lintas tool.
8. **Workspace Terpadu (Desktop + MCP + CLI), Live Standards Sync & Auto-Updater:** Filter temuan berdasarkan nama scan audit dari Desktop, `secdna-mcp`, maupun `secdna-cli`; sinkronisasi standar **OWASP WSTG** (v4.2 -> v5.0) + patch intel harian dengan *rollback* 1 klik; pemeriksaan & pengunduhan otomatis installer `.dmg` terbaru terverifikasi `SHA256SUMS.txt`; dwibahasa (**`id-ID` & `en-US`**); serta mode **Otomatis / Gelap / Terang** dengan *Smart WCAG Contrast*.
9. **Bilingual Vulnerability Assessment Report Generator (A4 PDF + AES-256 + SHA-256):** Generator laporan **PDF A4 15-bagian** (*Bahasa Indonesia*, *English*, atau *Kedua Bahasa — 2 file terpisah*) secara 100% lokal dengan redaksi kredensial/PII wajib, kalkulator **FIRST CVSS v4.0** akurat + pelestarian CVSS v3.1, pemetaan ke **Peraturan BSSN No. 4/2021**, **BSSN No. 8/2024**, **Permenkomdigi No. 6/2025**, **UU PDP 27/2022**, **OWASP ASVS 5.0.0**, **WSTG v4.2**, **MASVS v2.1.0**, **NIST SP 800-115**, dan **ISO/IEC 27001:2022**, enkripsi opsional **AES-256**, sidecar `.sha256`, serta ekspor mesin (**SARIF 2.1.0**, **JSON**, **HTML**, **Markdown**, **Evidence Bundle**).
10. **Android / Kotlin MASVS v2 & AI/LLM Data Privacy Analyzer:** Pemindai statis Kotlin/XML (`OkHttp` redirect isolation, penyimpanan `noBackupFilesDir`, `AndroidManifest` & `backup_rules`, retensi API AI `store: false`), analyzer paket `.apk`/`.aab` (`scan-android` & `secdna_scan_android_artifact`), serta inspeksi perangkat `adb` non-destruktif.

---

## Unduh & Dokumentasi

Unduh aset rilis terbaru melalui halaman [**GitHub Releases**](https://github.com/Harizalbanget/secdna/releases):

- `SECDNA_x.x.x_aarch64.dmg` — Installer Aplikasi Desktop macOS (Apple Silicon M1+)
- `secdna-mcp` — Binary MCP Server untuk integrasi Gemini Antigravity
- `secdna-cli` — Binary CLI dengan *Policy-as-Code Quality Gate*
- `SHA256SUMS.txt` — Checksum SHA-256 resmi untuk verifikasi integritas file

### Panduan Teknis Lengkap
- **[Panduan Penggunaan Aplikasi Desktop (White-Box, Black-Box & Grey-Box)](docs/PANDUAN_PENGGUNAAN.md)** — Langkah-langkah lengkap memakai SECDNA.app dari pendaftaran Allowlist hingga ekspor laporan.
- **[Panduan Ekspor Laporan Kerentanan PDF (Bahasa Indonesia)](docs/reporting/USER_GUIDE_ID.md)** & **[English Guide](docs/reporting/USER_GUIDE_EN.md)** — Pembuatan Laporan PDF A4 dwibahasa terverifikasi `.sha256`.
- **[Panduan Instalasi macOS & Melewati Gatekeeper](docs/INSTALL_MACOS.md)** — Langkah pemasangan `.dmg`, verifikasi SHA-256, dan solusi peringatan aplikasi non-resmi macOS.
- **[Panduan Integrasi MCP dengan Gemini Antigravity](docs/MCP_ANTIGRAVITY.md)** — Cara menghubungkan `secdna-mcp` ke ruang pengujian nyata yang aman.
- **[Panduan CLI & Policy-as-Code CI/CD](docs/CLI_CICD.md)** — Penggunaan `secdna-cli`, exit code, dan integrasi GitHub Actions / GitLab CI.
- **[Kebijakan Keamanan & Penggunaan Etis](SECURITY.md)** — Prinsip privasi lokal dan pelaporan kerentanan.
- **[Ketentuan Penggunaan Binary](LICENSE_NOTICE.md)** — Hak cipta dan batas distribusi rilis.

---

## Pengembang & Dukungan

- **Pengembang:** Harizal *(Certified Cyber Security Analyst)*
- **Email:** [harizal@official.id](mailto:harizal@official.id)
- **Tujuan Pengembangan:** Meningkatkan kualitas produk digital nasional yang aman dan berkualitas.

Jika SECDNA membantu meningkatkan keamanan produk digital Anda, dukung pengembangan berkelanjutan melalui Trakteer:

<a href="https://trakteer.id/officialid" target="_blank"><img src="https://edge-cdn.trakteer.id/images/embed/trbtn-red-1.png?v=14-05-2025" height="40" alt="Trakteer Saya" /></a>
