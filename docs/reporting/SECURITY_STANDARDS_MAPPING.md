# Security Standards Mapping Methodology (`2026.12.2`)

Implemented in `crates/report-generator/src/standards.rs`, `crates/compliance-mapper/src/mapper.rs`, and `rules/compliance/matrix.yaml`.

## 1. Non-Certification Mapping Semantics
Every row in **Section 12 — Security Reference Mapping** separates mapping relevance from compliance claims and includes a mandatory traceable **Mapping Rationale** sub-table:
- **`Mapped` / `Terpetakan`**: Verified direct control correlation.
- **`Partially Mapped` / `Terpetakan Sebagian`**: Default for automated checks mapped to ASVS 5.0.0 / MASVS v2.1.0 / BSSN No. 4/2021 / OWASP Top 10:2025, because single automated rules indicate partial technical relevance rather than full control satisfaction.
- **`Not Assessed` / `Belum Diperiksa`**: Session failed/skipped or supporting module was not executed.
- **`Not Applicable` / `Tidak Relevan`**: Outside the selected target architecture or profile.
- **`Unmapped` / `Belum Terpetakan`**: No verified control identifier mapped at report generation time.

## 2. Verified OWASP ASVS 5.0.0 Mappings (`docs/reporting/references/owasp-asvs-5.0.0.json`)
| Weakness / CWE | Verified ASVS 5.0.0 Requirement(s) | Exact Chapter / Title |
| --- | --- | --- |
| `CWE-798`, `CWE-259`, `CWE-321` | `V13.3.1` / `V13.2.3` | Secret Management |
| `CWE-916`, `CWE-327`, `CWE-328` | `V11.4.2` | Hashing and Hash-based Functions |
| `CWE-532` | `V16.2.5` | General Logging |
| `CWE-614`, `CWE-1004`, `CWE-1275` | `V3.3.1` / `V3.3.4` | Cookie Setup |
| `CWE-639`, `CWE-862`, `CWE-863` | `V8.2.2` / `V8.3.1` | Data-specific & Multi-tenant Authorization |
| `CWE-79` | `V1.1.2` / `V3.4.3` | Web Frontend & Encoding |
| `CWE-89` | `V1.2.4` | Injection Prevention |
| `CWE-209`, `CWE-755` | `V16.5.1` / `V16.5.3` | Error Handling |
| `CWE-347` | `V9.2.1` | Self-contained Tokens |

## 3. Verified Peraturan BSSN No. 4/2021 Mappings (`docs/reporting/references/peraturan-bssn-4-2021.pdf`)
- `CWE-798`, `CWE-259`, `CWE-287`, `CWE-347` -> `Pasal 26 huruf a & g (Pasal 27 ayat (7): Proteksi Data & Kredensial)`
- `CWE-614`, `CWE-1004`, `CWE-384`, `CWE-352` -> `Pasal 26 huruf b (Pasal 27 ayat (2) huruf f: Manajemen Sesi & Token)`
- `CWE-639`, `CWE-862`, `CWE-863` -> `Pasal 26 huruf c & l (Pasal 27 ayat (3) huruf a & d: Kontrol Akses & API)`
- `CWE-79`, `CWE-89`, `CWE-94`, `CWE-918` -> `Pasal 26 huruf d (Pasal 27 ayat (4): Validasi Input)`
- `CWE-916`, `CWE-327`, `CWE-328`, `CWE-312` -> `Pasal 26 huruf e (Pasal 27 ayat (1) huruf f: Kriptografi Kata Sandi)`
- `CWE-532`, `CWE-209`, `CWE-755` -> `Pasal 26 huruf f (Pasal 27 ayat (6) huruf c: Pelindungan Informasi pada Log & Eror)`
- `ANDROID` mobile rules -> `Pasal 28 & 29 (Keamanan Aplikasi Berbasis Mobile)`

## 4. Profile-Aware Regulatory Applicability (`RegulatoryApplicability`)
- `AssessmentProfile::SpbeApplication` -> `[Acuan Regulasi Terkait]` / `[Applicable Regulatory Reference]`
- Non-SPBE profiles (`GeneralApplication`, `WebApplication`, `Api`, `MobileApplication`) -> `[Acuan Teknis Kontekstual]` / `[Contextual Technical Reference]`
