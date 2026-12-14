# SECDNA — Security Assessment & Vulnerability Documentation Tool

> **Discover Vulnerabilities. Document Findings. Empower Professionals.**
> **Free to Use. Local-First. Privacy by Design.**

![Platforms](https://img.shields.io/badge/Platforms-macOS%20(ARM64%20%7C%20Intel)%20%7C%20Windows%2011%20x64-000000?style=flat-square)
![Engine](https://img.shields.io/badge/Core-Rust%20%2B%20Tauri%20v2-10B981?style=flat-square&logo=rust)
![Compliance](https://img.shields.io/badge/Standards-OWASP%202025%20%7C%20UU%20PDP%20%7C%20BSSN-06B6D4?style=flat-square)
![MCP](https://img.shields.io/badge/MCP-Gemini%20Antigravity%20Ready-3B82F6?style=flat-square)
![Languages](https://img.shields.io/badge/Reports-Indonesian%20%7C%20English-64748B?style=flat-square)

**SECDNA** is a local-first security assessment workbench (Desktop App, `secdna-cli`, and `secdna-mcp`) built in **Rust + Tauri v2 + React** for developers, software companies, organizations, and cybersecurity practitioners. All source scanning, intelligence matching, SQLite database persistence, and bilingual A4 PDF reporting execute **100% locally** on your workstation without transmitting source code or vulnerability findings to external cloud servers.

> **Product Scope & Positioning Notice:** SECDNA identifies and documents potential vulnerabilities and maps findings to **OWASP Top 10:2025**, **OWASP API Security Top 10**, **OWASP ASVS 5.0.0**, **OWASP WSTG v4.2/v5.0**, **OWASP MASVS v2.1.0**, **MITRE CWE**, **CVE**, **FIRST CVSS v4.0**, **NIST SP 800-115**, **ISO/IEC 27001:2022 / SNI ISO/IEC 27001**, **Peraturan BSSN No. 4/2021 & No. 8/2024**, **Permenkomdigi No. 6/2025**, and **UU PDP No. 27/2022**.
>
> SECDNA does **not** perform automatic vulnerability remediation, modify assessed source code, issue security or compliance certifications, or replace professional penetration testing by qualified cybersecurity practitioners.
>
> **Public Repository Scope:** This repository distributes **compiled installers, checksums (`SHA256SUMS.txt`), CycloneDX SBOM (`SBOM.cdx.json`), third-party license attributions (`THIRD_PARTY_NOTICES.txt`), and technical user guides** under proprietary freeware terms ([`LICENSE_NOTICE.md`](./LICENSE_NOTICE.md)). Proprietary engineering source code is not published in this repository.

---

## Core Capabilities / Kapabilitas Utama

1. **Tri-Surface Local Engine (Desktop + MCP + CLI):** One shared Rust engine powers the Desktop workbench, `secdna-mcp` (Gemini Antigravity integration), and `secdna-cli` (headless CI/CD Quality Gate with `SARIF 2.1.0`, `JSON`, `Markdown`, `HTML`, and `PDF`).
2. **White-Box SAST, Secrets & Supply-Chain Shield:** Tree-sitter AST analysis, automatic secret/PII evidence redaction, database/RLS & Android/Kotlin `MASVS v2` checks, AI/LLM data retention rules (`store: false`), and offline `OSV.dev` + `CISA KEV` + `endoflife.date` enrichment.
3. **Authorized Passive, Browser F12 CDP & Safe Multi-Identity Checks:** Non-destructive TLS/header audits, adaptive rate-limited same-origin inspection, isolated Chromium CDP QA (`Native CDP` / optional Playwright sidecar), and read-only (`GET`/`HEAD`) multi-identity IDOR/BOLA/BFLA matrix testing.
4. **Security DNA & Drift Guard:** Stores isolated security posture baselines per audit scope and flags regressions across code or release iterations.
5. **Professional Bilingual Vulnerability Reports (A4 PDF + AES-256 + Three-Hash Integrity):** Exports separate or dual Indonesian (`id-ID`) and English (`en-US`) PDF reports locally with canonical Snapshot SHA-256 integrity, embedded Liberation Fonts 2.1.5 (`SIL OFL 1.1`), and optional RustCrypto AES-256 (`R = 6`) encryption.
6. **Reversible 1-Click CLI & Antigravity MCP Setup:** All `v0.8.0-beta.1+` installers bundle `secdna-cli` and `secdna-mcp` directly inside the package, offering user-owned linking (`~/.local/bin` on macOS; `%LOCALAPPDATA%\SECDNA\bin` on Windows) and reversible `mcp_config.json` registration (`secdna-cli uninstall-mcp`).

---

## Platform Downloads / Unduhan Platform (Free to Use)

- **Cross-Platform Beta (Apple Silicon + Intel Mac + Windows 11 x64):** [**Download `v0.8.0-beta.1` (Pre-release)**](https://github.com/Harizalbanget/secdna/releases/tag/v0.8.0-beta.1) *(GitHub's sidebar `Latest` badge displays stable `v0.7.0`; click the `v0.8.0-beta.1` link or `+ 6 releases` / [**All Releases**](https://github.com/Harizalbanget/secdna/releases) to download Windows & Intel Mac installers).*
- **Latest Stable (macOS Apple Silicon):** [**Download `v0.7.0` (Stable)**](https://github.com/Harizalbanget/secdna/releases/tag/v0.7.0) *(does not auto-upgrade to `-beta` prereleases).*

Always verify downloaded installers against `SHA256SUMS.txt` before running.

> **Signing & Security Advisory:** Current preview/beta installers are **unsigned** (no paid Apple Developer ID notarization and no Authenticode certificate yet). SHA-256 verification confirms **download integrity against transit corruption**, **not** cryptographic publisher identity. **Never** run recursive quarantine removal (`xattr -cr`) or disable Gatekeeper, Microsoft Defender Antivirus, or SmartScreen globally.

| Platform | Architecture | Installer Package (`v0.8.0-beta.1+`) | Direct Link (`v0.8.0-beta.1`) | Verification & Compatibility Notice |
| --- | --- | --- | --- | --- |
| **macOS Apple Silicon** | `aarch64` (`M1`+) | `SecDNA-v0.8.0-beta.1-macos-apple-silicon-arm64.dmg` | [Download `.dmg`](https://github.com/Harizalbanget/secdna/releases/download/v0.8.0-beta.1/SecDNA-v0.8.0-beta.1-macos-apple-silicon-arm64.dmg) | Automated workspace suite, bundle privacy, structural PDF QA passed; end-user beta GUI UAT via GitHub distribution. |
| **macOS Intel** | `x86_64` (Core i5+, `macOS 12.0+`) | `SecDNA-v0.8.0-beta.1-macos-intel-x64.dmg` | [Download `.dmg`](https://github.com/Harizalbanget/secdna/releases/download/v0.8.0-beta.1/SecDNA-v0.8.0-beta.1-macos-intel-x64.dmg) | Physical compatibility demonstrated on **MacBook Air Intel Core i5 (`macOS Monterey 12.7.6`)**; latest rebuilt candidate UAT deferred to GitHub beta download. *Note: macOS Monterey is vendor EOL; use security-supported OS for production assessments.* |
| **Windows 11 x64** | `x86_64-pc-windows-msvc` | `SecDNA-v0.8.0-beta.1-windows-x64-setup.exe` | [Download `.exe`](https://github.com/Harizalbanget/secdna/releases/download/v0.8.0-beta.1/SecDNA-v0.8.0-beta.1-windows-x64-setup.exe) | Built & verified in native Windows Server CI (PE AMD64, CLI/MCP, AES-256 PDF & embedded font QA); physical Windows 11 desktop UAT pending beta feedback. |

### All Released Versions / Daftar Semua Versi Rilis

| Version | Release Type | Date (UTC) | Supported Platforms | Release Link |
| --- | --- | --- | --- | --- |
| **`v0.8.0-beta.1`** | **Pre-release (Cross-Platform Beta)** | `2026-12-14` | macOS Apple Silicon (`arm64`), macOS Intel (`x86_64`), Windows 11 (`x86_64`) | [**`v0.8.0-beta.1`**](https://github.com/Harizalbanget/secdna/releases/tag/v0.8.0-beta.1) |
| **`v0.7.0`** | **Latest Stable** | `2026-12-13` | macOS Apple Silicon (`arm64`) — Bilingual PDF Report Generator & MASVS v2 | [**`v0.7.0`**](https://github.com/Harizalbanget/secdna/releases/tag/v0.7.0) |
| **`v0.5.0`** | Stable | `2026-12-12` | macOS Apple Silicon (`arm64`) — Safe IDOR/BOLA & Vibecoding Hardening | [**`v0.5.0`**](https://github.com/Harizalbanget/secdna/releases/tag/v0.5.0) |
| **`v0.4.0`** | Stable | `2026-12-08` | macOS Apple Silicon (`arm64`) — WSTG Standards Sync & Auto-Updater | [**`v0.4.0`**](https://github.com/Harizalbanget/secdna/releases/tag/v0.4.0) |
| **`v0.3.0`** | Stable | `2026-12-07` | macOS Apple Silicon (`arm64`) — Safe IDOR Engine & Compliance Mapping | [**`v0.3.0`**](https://github.com/Harizalbanget/secdna/releases/tag/v0.3.0) |
| **`v0.1.0`** | Initial Release | `2026-12-06` | macOS Apple Silicon (`arm64`) — Initial Tri-Surface Security Engine | [**`v0.1.0`**](https://github.com/Harizalbanget/secdna/releases/tag/v0.1.0) |
| **`intel-latest`** | Rolling Intel Feed | `2026-12-07` | Offline SQLite Intel DB (`OSV.dev` + `CISA KEV` + `endoflife.date` + `WSTG`) | [**`intel-latest`**](https://github.com/Harizalbanget/secdna/releases/tag/intel-latest) |

*(Browse all release assets & changelogs on [**GitHub Releases (`Harizalbanget/secdna`)**](https://github.com/Harizalbanget/secdna/releases).)*

---

## Documentation & Guides / Dokumentasi & Panduan

- **[Panduan Penggunaan Desktop (White-Box, Black-Box & Grey-Box)](docs/PANDUAN_PENGGUNAAN.md)** — Langkah penggunaan lengkap `SECDNA` mulai Allowlist hingga ekspor laporan.
- **[Platform Compatibility Matrix](docs/SUPPORTED_PLATFORMS.md)** — Pemisahan target minimum, OS teruji fisik, siklus keamanan vendor, dan cakupan verifikasi.
- **[Panduan Instalasi macOS (Apple Silicon & Intel)](docs/INSTALL_MACOS.md)** — Langkah resmi pemasangan `.dmg`, verifikasi `SHA-256`, dan kontrol *Privacy & Security* tanpa menonaktifkan Gatekeeper.
- **[Panduan Instalasi Windows 11 x64](docs/INSTALL_WINDOWS.md)** — Langkah instalasi NSIS `.exe`, prasyarat WebView2, verifikasi `Get-FileHash`, dan kebijakan SmartScreen.
- **[Panduan Ekspor Laporan Kerentanan PDF (ID)](docs/reporting/USER_GUIDE_ID.md)** & **[English Guide](docs/reporting/USER_GUIDE_EN.md)** — Panduan Laporan PDF A4 dwibahasa + integritas tiga-hash.
- **[Panduan Integrasi MCP dengan Gemini Antigravity](docs/MCP_ANTIGRAVITY.md)** — Aktivasi 1-klik `secdna-mcp` dan pencabutan aman (`uninstall-mcp`).
- **[Panduan CLI & Policy-as-Code CI/CD](docs/CLI_CICD.md)** — Otomasi `secdna-cli`, exit codes, dan ekspor SARIF.
- **[Kebijakan Keamanan & Privasi](SECURITY.md)** & **[Ketentuan Penggunaan Binary](LICENSE_NOTICE.md)**.

---

## Developer & Support / Pengembang & Dukungan

- **Developer:** Harizal *(Certified Cyber Security Analyst)*
- **Email:** [harizal@official.id](mailto:harizal@official.id)

If SECDNA helps strengthen your digital product security, you can support ongoing development via Trakteer:

<a href="https://trakteer.id/officialid" target="_blank"><img src="https://edge-cdn.trakteer.id/images/embed/trbtn-red-1.png?v=14-05-2025" height="40" alt="Trakteer Saya" /></a>
