# Security Standards Mapping Methodology

Implemented in `crates/report-generator/src/standards.rs` and `crates/compliance-mapper/src/mapper.rs`.

## Mapping Status Semantics (Non-Compliance Claims)
Every row in **Section 12 — Security Reference Mapping** uses strictly delimited status labels rather than binary compliance claims (`Compliant` / `Non-Compliant` / `Pass` / `Fail` are forbidden):
- **`Mapped` / `Terpetakan`**: Verified rule-to-control correlation directly observed within scope.
- **`Partially Mapped` / `Terpetakan Sebagian`**: Default for automated checks mapped to ASVS/MASVS/BSSN/OWASP because automated pattern/surface inspection covers specific technical aspects rather than whole organizational controls.
- **`Not Assessed` / `Belum Diperiksa`**: Assigned when an assessment session failed, was skipped, or when a technique was not executed.
- **`Not Applicable` / `Tidak Relevan`**: Outside the selected assessment profile.
- **`Unmapped` / `Belum Terpetakan`**: Rule emitted without verified CWE, OWASP, ASVS, or BSSN mapping at generation time.

## Verified BSSN No. 4/2021 Mapping Table (`enrich_verified_bssn_articles`)
- `CWE-798`, `CWE-259`, `CWE-287`, `CWE-347` -> `Peraturan BSSN No. 4/2021 Pasal 26 huruf a (Autentikasi) & g (Proteksi Data)`
- `CWE-614`, `CWE-384`, `CWE-352` -> `Peraturan BSSN No. 4/2021 Pasal 26 huruf b (Manajemen Sesi)`
- `CWE-639`, `CWE-862`, `CWE-863` -> `Peraturan BSSN No. 4/2021 Pasal 26 huruf c (Kontrol Akses) & l (Keamanan API)`
- `CWE-79`, `CWE-89`, `CWE-94`, `CWE-918` -> `Peraturan BSSN No. 4/2021 Pasal 26 huruf d (Validasi Input)`
- `CWE-916`, `CWE-327`, `CWE-328`, `CWE-312` -> `Peraturan BSSN No. 4/2021 Pasal 26 huruf e (Kriptografi) & Pasal 28 huruf b (Mobile)`
- `CWE-532`, `CWE-209`, `CWE-755` -> `Peraturan BSSN No. 4/2021 Pasal 26 huruf f (Penanganan Eror & Pencatatan Log)`
- `ANDROID` mobile rules -> `Peraturan BSSN No. 4/2021 Pasal 28 (Keamanan Aplikasi Berbasis Mobile)`
