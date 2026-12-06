# Kebijakan Keamanan & Penggunaan Etis SECDNA

## 1. Batasan Penggunaan yang Diizinkan (Authorized Use Only)

**SECDNA** dirancang semata-mata untuk:
- Audit keamanan defensif aplikasi web yang Anda miliki sendiri,
- Pengujian kualitas fungsional (QA) dan verifikasi kepatuhan internal, serta
- Pengujian sistem pihak ketiga yang telah memiliki **izin tertulis resmi** dari pemilik sistem.

SECDNA menerapkan pagar pengaman teknis (*Allowlist Gate*, *adaptive rate-limiting*, *HTTP 429/503 backoff*, dan pemeriksaan refleksi XSS berbasis *benign canary*) untuk mencegah pengujian destruktif atau gangguan layanan. Dilarang keras menggunakan SECDNA terhadap sistem tanpa otorisasi.

## 2. Arsitektur Privasi & Local-First

- **Zero Cloud Code Upload:** Seluruh pemindaian source code, analisis AST, audit database, dan penyimpanan SQLite berjalan 100% lokal di MacBook pengguna.
- **Redaction Otomatis:** Rahasia aplikasi (API key, token, private key) serta PII (seperti NIK dan hash password) disamarkan otomatis (*redacted*) sebelum disimpan ke database lokal, diekspor ke laporan, atau dikirim melalui MCP.
- **Kredensial Grey-Box Ephemeral:** Cookie atau header autentikasi uji untuk mode Grey-Box hanya disimpan di memori sementara selama scan berlangsung dan tidak pernah ditulis ke disk.
- **Koneksi Eksternal Minimal:** Aplikasi desktop tidak mengirimkan telemetri pengguna. Satu-satunya permintaan aset eksternal opsional di antarmuka adalah gambar tombol dukungan Trakteer pada tab Developer (dengan *fallback* otomatis saat offline).

## 3. Pelaporan Kerentanan pada SECDNA

Jika Anda menemukan celah keamanan, bug serius pada *sandbox* MCP, atau masalah integritas pada rilis resmi SECDNA:

- **Jangan** membuka *public issue* untuk kerentanan yang belum ditambal.
- Kirim laporan terperinci ke: **[harizal@official.id](mailto:harizal@official.id)** dengan subjek `[SECDNA Security Report]`.
- Sertakan versi rilis, langkah reproduksi, dan dampaknya agar dapat ditangani secara bertanggung jawab.
