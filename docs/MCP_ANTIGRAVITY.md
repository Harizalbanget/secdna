# Integrasi SECDNA MCP dengan Gemini Antigravity

Binary **`secdna-mcp`** memungkinkan agen AI di **Gemini Antigravity** menjalankan audit source code, inspeksi F12 browser nyata, analisis artefak Android, dan QA otomatis secara *closed-loop* di macOS (`Apple Silicon` & `Intel`) maupun **Windows 11 (`x64`)**—di dalam sandbox pengujian lokal yang aman.

---

## 1. Pemasangan Otomatis 1-Klik (`v0.8.0-beta.1+`) — Direkomendasikan

Mulai `v0.8.0-beta.1`, binary `secdna-mcp` dan `secdna-cli` sudah **dibundel langsung di dalam installer Desktop** (`SECDNA.app/Contents/MacOS/` di macOS; folder instalasi di Windows):

1. Buka aplikasi Desktop **SECDNA** -> tab **Developer**.
2. Klik **Pasang CLI/MCP ke PATH & Daftarkan Antigravity**.
   - **macOS:** Menautkan ke `~/.local/bin` dan menambahkan `mcpServers.secdna` di `~/.gemini/antigravity/mcp_config.json` (dengan file lock & backup `.bak`; tidak mengubah `/usr/local/bin` atau meminta `sudo`).
   - **Windows 11:** Menautkan ke `%LOCALAPPDATA%\SECDNA\bin` serta User `Path`, lalu mendaftarkan `mcpServers.secdna` di `%USERPROFILE%\.gemini\antigravity\mcp_config.json`.
3. Buka jendela terminal baru (jika memakai CLI) dan muat ulang (*reload*) koneksi MCP di Gemini Antigravity.
4. Untuk mencabut integrasi kapan saja tanpa menghapus database atau laporan PDF, klik **Hapus Integrasi CLI/MCP** di tab Developer atau jalankan `secdna-cli uninstall-mcp --yes`.

### Opsi Manual (Jika Mengonfigurasi Sendiri)

Jika Anda menyiapkan konfigurasi manual (lihat `mcp-config.example.json`), arahkan `command` ke path binary `secdna-mcp` di lokasi permanen (pada macOS tanpa menonaktifkan Gatekeeper atau memakai `xattr -cr`; gunakan alur izin resmi **Privacy & Security** apabila diminta sistem):

```json
{
  "mcpServers": {
    "secdna": {
      "command": "/Users/NAMA_USER/bin/secdna-mcp",
      "env": {
        "SECDNA_WORKSPACE_ROOT": "/Users/NAMA_USER/Projects/nama-proyek-web"
      }
    }
  }
}
```

> **Catatan:** Ganti `NAMA_USER` dan path `SECDNA_WORKSPACE_ROOT` sesuai direktori proyek web yang sedang Anda kerjakan. Anda juga dapat menyertakan `"SECDNA_DB_PATH": "/Users/NAMA_USER/Library/Application Support/app.secdna.desktop/secdna_audit.db"` (seperti di template tab **Developer**) agar hasil scan MCP otomatis tersimpan dan dapat disaring langsung di tab **Temuan** aplikasi Desktop SECDNA. Setelah disimpan, muat ulang (*reload*) koneksi MCP di Antigravity.

---

## 3. Daftar MCP Tools yang Tersedia

| Nama Tool | Fungsi Utama |
|---|---|
| `secdna_session_info` | Memeriksa diagnostik preflight dalam 1 panggilan: `active_workspace_root`, *dynamic MCP roots*, daftar *allowlist*, status Playwright sidecar, `recent_scan_ids`, serta versi intel & WSTG. |
| `secdna_scan_workspace` | Menjalankan White-Box SAST (`tree-sitter`), Android/Kotlin + **OWASP MASVS v2**, AI/LLM retention (`store=false`, `NonCancellable`), pemindaian rahasia (*redacted*), audit Supabase/Room, dan *Slopsquatting Shield* (serta melaporkan daftar `skipped_cloud_paths` pada folder OneDrive/iCloud). |
| `secdna_scan_android_artifact` | Memindai file `.apk` atau `.aab` hasil build secara lokal untuk verifikasi flag manifes (`debuggable`, `allowBackup`, `usesCleartextTraffic`), komponen `exported` tanpa izin, mapping R8/ProGuard, serta deteksi rahasia di `classes*.dex`/resource. |
| `secdna_inspect_runtime` | Membuka browser headless terisolasi (Native CDP / Playwright) untuk memeriksa F12 (PII Network, token `localStorage`/URL, CSP pihak ketiga, cookie, XSS canary, rute SPA `#hash`) — **atau** mode **`android_adb`** (`android_package`) untuk inspeksi `adb dumpsys` & redaksi `logcat` perangkat Android. |
| `secdna_run_qa_flow` | Menguji form, validasi, token CSRF, integritas file *download*, rute SPA `#hash` (`routes`), serta tautan rusak (404/5xx) pada target lokal/berizin. |
| `secdna_test_authz_matrix` | Menjalankan pengujian **Safe IDOR / BOLA & BFLA Multi-Identity Replay** khusus *read-only* (`GET`/`HEAD`) dengan dukungan kontrak `is_public`, `expected_unauthenticated_status`, dan `spoof_headers` + audit pasif JWT/OpenAPI/GraphQL/BOPLA. |
| `secdna_intel_status` | Memeriksa status database intel keamanan lokal (*OSV.dev + CISA KEV + endoflife.date*), `active_workspace_root`, dan kesiapan Playwright secara offline penuh. |
| `secdna_get_findings` | Mengambil temuan ringkas dengan filter `scan_id`, `workspace_path`, `target_origin`, `severity`, `limit`/`offset`, serta mode `summary_only` agar bebas kontaminasi antar proyek. |

---

## 4. Pagar Pengaman Sandbox (Safe Real-Testing Guardrails)

- **Loopback-First & Dynamic Workspace Roots:** Secara default, `secdna-mcp` mengizinkan inspeksi jaringan ke `localhost`, `127.0.0.1`, `::1`, dan `*.local`. Untuk akses file, `secdna-mcp` mendukung protokol MCP **`roots/list`** dinamis serta direktori proyek (dan subdirektorinya) yang sudah dikonfirmasi manual di **Allowlist** SECDNA Desktop UI—sehingga berpindah proyek di IDE tidak memblokir scan.
- **Human Approval Gate:** Jika agen AI mencoba memindai URL staging/eksternal, SECDNA menolak otomatis kecuali domain tersebut sudah didaftarkan dan dikonfirmasi manual oleh Anda di menu **Allowlist** aplikasi Desktop SECDNA.
- **Profil Browser Terisolasi:** Setiap sesi CDP menggunakan profil sementara di `/tmp/secdna-cdp-*` yang otomatis terhapus saat selesai—tidak pernah menyentuh profil, cookie, atau password Google Chrome pribadi Anda.
- **Hemat RAM MacBook M1:** Dibatasi maksimal 2 halaman browser aktif bersamaan.

---

## 5. Contoh Prompt Alur Closed-Loop di Antigravity

Setelah server lokal aplikasi web Anda berjalan (misalnya di `http://localhost:3000`), gunakan prompt seperti:

```text
Gunakan SECDNA MCP untuk menjalankan secdna_scan_workspace pada proyek ini, lalu jalankan secdna_inspect_runtime dan secdna_run_qa_flow ke http://localhost:3000. Perbaiki semua temuan Critical, High, dan RuntimeConfirmed, lalu verifikasi ulang hingga bersih tanpa Security DNA Drift.
```
