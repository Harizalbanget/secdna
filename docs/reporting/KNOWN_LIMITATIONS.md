# Known Limitations — SecDNA v0.7.0 Report Generator

1. **Non-macOS & Interactive Third-Party PDF Viewers Not Tested (`QA-14`):**  
   This QA pass verified PDF structural conformance, encryption, bookmarks, links, text extraction, font embedding, and rasterized appearance on Apple Silicon macOS using **Apple `PDFKit`** (via `swift`) and **Poppler** (`pdfinfo`, `pdffonts`, `pdftotext`, `pdftoppm`). `qpdf`, Adobe Acrobat Reader, Chromium/Chrome, Edge, Firefox, Safari interactive UI, Linux viewers, iOS Files, and Android Drive were not executed in this environment (`NOT TESTED`).
2. **Pre-v0.7.0 Historical Coverage Counts Remain `NULL`:**  
   Scans recorded prior to `migrations/0007_canonical_snapshot_hash.sql` do not have stored file/dependency coverage metrics or pre-computed canonical snapshot hashes. When re-exported, SecDNA honestly marks historical coverage metrics as unavailable rather than reconstructing counts from raw files or inventing `0`.
3. **Unmapped Rule Free-Text in Bilingual Export:**  
   When an assessment finding originates from an unmapped custom rule ID without a deterministic Indonesian template, its original English text is preserved and labeled `[Teks sumber berbahasa en-US]` rather than invoking an unverified machine translator.
4. **No Remediation Content & No Certification Claims:**  
   By intentional product architecture, PDF reports identify and document potential vulnerabilities without embedding remediation scripts, replacement code, compliance certifications, or `100% Secure` guarantees.
5. **CLI `export-pdf` & Consolidated Desktop Exports Partial Coverage Metadata:**  
   `src-tauri/src/commands/export.rs` (when exporting consolidated all-target views with `scan_id = None`) and `secdna-cli export-pdf` currently pass `None` for per-file discovery counters (`files_discovered`/`dependencies_discovered`), displaying `"Not Available"` / `"Tidak Tersedia"` rather than guessing counts until unified coverage persistence in `ScanSummary` is wired end-to-end.
