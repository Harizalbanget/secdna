# SECDNA Supported Platforms & Compatibility Matrix

**Product Positioning:** *Discover Vulnerabilities. Document Findings. Empower Professionals.* · *Free to Use. Local-First. Privacy by Design.*

---

## Platform Matrix (4-Dimension Distinction)

| Platform | Target Triple | Declared Min Target | Tested Hardware / OS | Vendor OS Security Lifecycle | Verified Scope & Release Status |
| --- | --- | --- | --- | --- | --- |
| **macOS Apple Silicon** | `aarch64-apple-darwin` | `macOS 12.0` | Apple M1 workstation | Supported | Automated workspace suite, bundle privacy checks, structural PDF font & AES-256 QA, bundled CLI/MCP space+Unicode smoke checks passing; end-user beta GUI UAT via GitHub distribution. |
| **macOS Intel (`x86_64`)** | `x86_64-apple-darwin` | `macOS 12.0` (`minos 12.0`) | **MacBook Air Intel Core i5 (`macOS Monterey 12.7.6`)** | **LEGACY / VENDOR EOL** | Physical platform compatibility demonstrated (`v0.7.0` Core GUI + CLI). Latest rebuilt candidate (`v0.8.0-beta.1` bundled MCP/CLI + reversible setup) UAT deferred to GitHub beta download prior to stable promotion. |
| **Windows 11 (`x86_64`)** | `x86_64-pc-windows-msvc` | Windows 11 x64 (`x86_64`, Evergreen WebView2) | Windows Server 2022 CI (`windows-2022`); physical Windows 11 PC UAT pending | Supported | Native MSVC + NSIS `.exe` build, locked tests, MCP stdio, offline CLI scan, AES-256 `qpdf`, structural `pdffonts` QA & 13 regression cases, and binary privacy checks passed in CI (`NOT YET TESTED ON PHYSICAL WINDOWS 11 DESKTOP`). |

---

## Explicit Compatibility & Security Policies

1. **No Unverified Generalization:** Compatibility demonstrated on one MacBook Air Intel Core i5 running `macOS 12.7.6` does not certify every Intel Mac model or every macOS release. Windows Server CI execution does not substitute for physical Windows 11 desktop UAT.
2. **Legacy OS Security Advisory (`macOS Monterey 12.7.6`):** Apple no longer issues security patches for macOS `12.x`. Use an actively security-supported OS for sensitive or production security assessments.
3. **Unsigned Preview Builds:** Beta installers currently ship without paid Apple notarization or Authenticode certificates. Verify `SHA256SUMS.txt` for download integrity and never disable Gatekeeper, Microsoft Defender, or SmartScreen.
4. **Channel Isolation:** Stable `v0.7.0` updater ignores `-beta` prereleases so production users are not silently moved to beta builds.
