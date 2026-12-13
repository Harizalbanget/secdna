# Regulatory Reference Register (`2026.12.2`)

Verified primary references inspected locally and cross-checked on `2026-12-13`:

| Reference ID | Official Title | Publisher & Edition | Verification Source | Notes / Non-Certification Boundary |
| --- | --- | --- | --- | --- |
| `BSSN-4-2021` | Peraturan BSSN Nomor 4 Tahun 2021 | BSSN RI (2021) | Local PDF verified (`docs/reporting/references/peraturan-bssn-4-2021.pdf`, `peraturan.bpk.go.id/Details/174275`) | Verified Pasal 25, Pasal 26 (huruf a–m), Pasal 27 ayat (1)–(7), Pasal 28–29 (mobile). Marked `ApplicableRegulatoryReference` for SPBE profile and `ContextualTechnicalReference` otherwise. |
| `BSSN-8-2024` | Peraturan BSSN Nomor 8 Tahun 2024 | BSSN RI (2024) | JDIH BPK (`peraturan.bpk.go.id/Details/309821`) | Documentation criteria & audit traceability context; SecDNA reports are NOT official SPBE audit reports. |
| `KOMDIGI-6-2025` | Permenkomdigi Nomor 6 Tahun 2025 | Komdigi RI (2025) | JDIH BPK (`peraturan.bpk.go.id/Details/317343`) | SPBE application development baseline reference; technical indicators only. |
| `UU-PDP-27-2022` | UU Nomor 27 Tahun 2022 (UU PDP) | Pemerintah RI (2022) | Primary Indonesian legislation reference | Personal data minimization, NIK/email redaction in logs/reports, access hygiene. |
| `OWASP-WSTG-4.2` | OWASP Web Security Testing Guide | OWASP Foundation (v4.2, Dec 2020) | `wstg.owasp.org` | Adapted non-destructive web testing structure without verbatim CC BY-SA text copying. |
| `OWASP-ASVS-5.0.0` | OWASP Application Security Verification Standard | OWASP Foundation (5.0.0, May 30, 2025) | Local JSON verified (`docs/reporting/references/owasp-asvs-5.0.0.json`) | Verified requirement-level IDs (`V1.1.2`, `V1.2.4`, `V3.3.1`, `V3.3.4`, `V3.4.3`, `V8.2.2`, `V8.3.1`, `V9.2.1`, `V11.4.2`, `V13.2.3`, `V13.3.1`, `V16.2.5`, `V16.5.1`, `V16.5.3`). |
| `OWASP-TOP10-2025` | OWASP Top 10 | OWASP Foundation (2025) | `owasp.org/Top10/` | Category taxonomy (`A01:2025`–`A10:2025`). |
| `OWASP-API-2023` | OWASP API Security Top 10 | OWASP Foundation (2023) | `owasp.org/API-Security/` | API1–API10 classification for BOLA, BFLA, BOPLA, SSRF. |
| `OWASP-MASVS-2.1.0` | OWASP MASVS & MASTG | OWASP Foundation (v2.1.0, Jan 2024) | `mas.owasp.org` | Mobile storage, crypto, network, platform, and build controls. |
| `FIRST-CVSS-4.0` | FIRST CVSS v4.0 (and preserved v3.1) | FIRST.org, Inc. (Nov 2023) | Local BSD-2-Clause reference scripts (`docs/reporting/references/first-cvss-v4-*.js`) | Exact MacroVector engine (`CVSS-B`/`BT`/`BE`/`BTE`); never infers CVSS from CWE. |
| `MITRE-CWE` | MITRE CWE Dictionary | MITRE | `cwe.mitre.org` | Canonical software weakness IDs (`CWE-*`). |
| `CVE-CATALOG` | Common Vulnerabilities and Exposures | CVE Program / NVD | `cve.org` | Public advisory identifiers via local OSV/KEV sync. |
| `NIST-SP-800-115` | NIST SP 800-115 Rev 1 | NIST (Sept 2008) | `csrc.nist.gov/pubs/sp/800/115/final` | Technical testing methodology alignment. |
| `ISO-27001-2022` | ISO/IEC 27001:2022 & 27002:2022 | ISO / IEC (2022) | `iso.org` | Contextual Annex A control tags only (`A.8.8`, `A.8.24`, `A.8.25`–`A.8.28`); no copyrighted ISO prose reproduced. |
