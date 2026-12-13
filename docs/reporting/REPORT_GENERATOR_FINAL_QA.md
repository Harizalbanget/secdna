# SecDNA v0.7.0 — Vulnerability Assessment Report Generator Final QA Summary

**Date:** 2026-12-13  
**Platform Evaluated:** macOS (`aarch64-apple-darwin`, Apple Silicon)  
**SecDNA Version:** `0.7.0` (`report_schema_version = "1.0.0"`, `standards_registry_version = "2026.12.2"`)  
**Release Readiness Status:** **`READY WITH DOCUMENTED LIMITATIONS`**

## 1. Executive Summary
Final hardening and quality assurance of the **SECDNA v0.7.0 Vulnerability Assessment Report Generator** (`crates/report-generator`, `crates/core-scanner`, `crates/secdna-cli`, `src-tauri`) resolved all 10 baseline PDF audit defects (`QA-01`..`QA-10`) and verified database migration compatibility (`QA-11`), redaction (`QA-12`), visual pagination/wrapping (`QA-13`), font embedding (`QA-15`), official desktop logo consistency, and ISO 32000-2 AES-256 PDF encryption.

## 2. Verification Summary
- **`cargo test --workspace`:** Exited `0` across all crates (`cdp-inspector` 4/4, `compliance-mapper` 2/2, `core-scanner` 15/15 including `pre_v070_sqlite_migration_preserves_historical_data_and_nullable_coverage`, `intel-sync` 6/6, `report-generator` 6/6 including `qa_01_02_03_04_integrity_localization_semantics_and_standards_verification`, `aes_256_pdf_encryption_verified_with_macos_pdfkit`, and `stress_test_100_and_1000_findings_performance_and_generate_all_10_required_samples`, `sast-engine` 6/6, `secdna-cli` 1/1, `secdna-mcp` 6/6, `secdna-types` 1/1).
- **10 Sample PDFs + `.sha256` Sidecars (`docs/reporting/samples/`):** All 10 files passed `shasum -a 256 -c` (`OK`), Poppler `pdffonts` (100% embedded `Type0` `CID TrueType` `Identity-H` fonts), Poppler `pdfinfo`, Poppler `pdftotext`, and Apple `PDFKit` (`swift`) load + 15-section outline checks.
- **Scale Benchmark:** 1,000-finding English report (`SecDNA_Sample_Large1000_EN.pdf`, 726 pages, 3,379,112 bytes, 1,044 link annotations, 1,000/1,000 indexed entries) rendered in `9,008 ms` on Apple Silicon.

## 3. Documented Limitations Preventing Unqualified `READY FOR RELEASE`
1. **Cross-Platform PDF Readers Not Tested on Non-macOS Hosts:** `Preview` / `PDFKit` and Poppler (`pdftotext`/`pdffonts`/`pdftoppm`/`pdfinfo`) were directly tested on macOS. `qpdf`, Adobe Acrobat Reader (Windows/macOS), Chromium/Chrome, Edge, Firefox, Foxit, macOS Safari UI, iOS Files, and Android Drive were **NOT TESTED** in this headless validation environment (`docs/reporting/PDF_INTEROPERABILITY_MATRIX.md`).
2. **Pre-v0.7.0 Historical Row Coverage Fields:** Scans migrated from pre-v0.7.0 SQLite databases retain `NULL` for `canonical_snapshot_sha256` and `coverage_stats`; the report displays `"Tidak tersedia — statistik cakupan pemeriksaan tidak tercatat pada sesi pemeriksaan ini"` rather than fabricating zero counts.
3. **English-to-Indonesian Rule Free-Text Fallback:** Rule IDs lacking deterministic localized narrative templates preserve original `en-US` finding descriptions prefixed with `[Teks sumber berbahasa en-US]` rather than machine-translating unverified security text.
