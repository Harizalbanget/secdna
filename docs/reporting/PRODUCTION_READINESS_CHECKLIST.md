# Production Readiness Checklist — SecDNA v0.7.0 Report Generator

**Overall Verdict:** **`READY WITH DOCUMENTED LIMITATIONS`**

| Control / Gate | Requirement | Verification Result |
| --- | --- | --- |
| `QA-01` Snapshot Hash Parity | EN & ID reports from same snapshot share identical `assessment_snapshot_sha256` | **PASS** (`b11e9db87afeb639eb6ec235463ce2588cffe22889bc6c221ecbbec617c78326`) |
| `QA-02` Localization Parity | Full Indonesian headers, scope, statuses, nulls, rationale, appendices | **PASS** (`0` untranslated labels found across all `_ID.pdf` samples) |
| `QA-03` Semantic Consistency | `CWE-798` never paired with authorization impact; CWE matches domain | **PASS** (`validate_finding_semantics` = `0` issues across all fixtures) |
| `QA-04` Standards Verification | OWASP ASVS 5.0.0 & BSSN No. 4/2021 verified directly from primary files; Section 12 rationale included | **PASS** (`V13.3.1`, `V11.4.2`, `V16.2.5`, `V3.3.1`, `V8.2.2`, BSSN Pasal 26–29) |
| `QA-05` Finding Index Pagination | Zero silent truncation on 100 & 1,000 findings | **PASS** (`100/100` in `Large100`, `1000/1000` in `Large1000`) |
| `QA-06` Unique Assessment IDs | Distinct UUID per assessment scenario | **PASS** (`...0001`..`...0009`) |
| `QA-07` Synthetic Markers | Sample banners visible on all synthetic fixtures; `false` in prod exports | **PASS** (10/10 synthetic samples marked; `export.rs`/`secdna-cli` set `false`) |
| `QA-08` Dynamic Narrative | Methodology & limitations driven by actual execution statuses | **PASS** |
| `QA-09` Regulatory Applicability | SPBE vs Contextual non-SPBE clearly separated + clickable references | **PASS** |
| `QA-10` AES-256 Encryption | PDF 2.0 `R=6` `/AESV3` verified with Apple `PDFKit` + Poppler | **PASS** (`qpdf` `NOT TESTED`) |
| `QA-11` SQLite Migration | Pre-v0.7.0 `0001..0006` -> `0007` preserves data & `NULL` coverage | **PASS** (`sqlite_migration_v070.rs`) |
| `QA-12` Privacy & Redaction | Secrets/NIK/paths redacted; 0 remediation text leaked | **PASS** |
| `QA-13` Visual Layout & Logo | Official circular logo (`icon.png` style) + bold column wrapping | **PASS** (`pdftoppm` visual inspection of `demo_id_fixed-04.png` etc.) |
| `QA-14` Cross-Viewer Matrix | Apple `PDFKit` & Poppler verified; external GUI/non-macOS readers | **PARTIAL (`NOT TESTED` outside Apple `PDFKit`/Poppler)** |
| `QA-15` Native macOS Fonts | `Type0` CID TrueType `Identity-H` embedded across 10/10 samples | **PASS** (`pdffonts`) |
| `QA-16` SHA-256 Sidecars | Valid `.pdf.sha256` verification on all 10 sample PDFs | **PASS** (`shasum -a 256 -c` 10/10 OK) |
| `QA-17` Version & Release Freeze | Version preserved at `0.7.0`, no GitHub release published during QA | **PASS** |
