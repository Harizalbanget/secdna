# PDF Encryption Validation (`QA-10`)

## 1. Encryption Specification (`crates/report-generator/src/pdf_crypto.rs`)
Optional password protection implements **ISO 32000-2 PDF 2.0 Encryption (`R = 6`, Algorithm `V = 5`, `CFM /AESV3`, 256-bit AES)**:
- Key derivation follows Algorithm 2.B (iterative SHA-256/384/512 mixing with 64-byte modular rounding rounds) using macOS `CommonCrypto` (`CCRandomGenerateBytes`, `CCCryptorCreateWithMode` AES-256-CBC).
- Cryptographic keys, `/O`, `/U`, `/OE`, `/UE`, and `/Perms` dictionaries are generated locally without external network calls or external CLI wrappers.
- Strings and indirect streams (including embedded font streams and page content streams) are encrypted per-object; `/Encrypt` metadata and stream lengths stay conformant with PDF 2.0.
- Passwords supplied via CLI/UI are accepted ephemerally for PDF generation and are **never stored** in SQLite, logs, sidecars, or report bodies.

## 2. Independent Verification Results
Sample Artifact: `docs/reporting/samples/SecDNA_Sample_Encrypted_Report_ID.pdf`  
Synthetic QA Test Password (documented solely for verifying this QA fixture): `SecDNA-2026-Strong!`

1. **Automated Unit Test (`aes_256_pdf_encryption_verified_with_macos_pdfkit`):** **PASS**
   - Confirmed header `%PDF-2.0`, `/CFM /AESV3`, and `/Encrypt` dictionary.
   - Confirmed Apple `PDFKit` reports `isEncrypted == true` and `isLocked == true` initially.
   - Confirmed `doc.unlock(withPassword: "WrongPassword123")` returns **`false`**.
   - Confirmed `doc.unlock(withPassword: "SecDNA-2026-Strong!")` returns **`true`** (`pages=10`, `outlines=15`).
2. **Poppler Independent CLI Checks:** **PASS**
   - `pdfinfo` / `pdffonts` without password cleanly fails with `Command Line Error: Incorrect password`.
   - `pdfinfo -upw SecDNA-2026-Strong! SecDNA_Sample_Encrypted_Report_ID.pdf` reports `PDF version: 2.0`, `Pages: 10`, `Encrypted: yes (print:yes copy:yes change:yes addNotes:yes algorithm:AES-256)`.
   - `pdffonts -upw SecDNA-2026-Strong!` confirms `SECDNA-Sans`, `SECDNA-Sans-Bold`, and `SECDNA-Mono` CID TrueType `Identity-H` embedded intact.
3. **SHA-256 Sidecar:** `SecDNA_Sample_Encrypted_Report_ID.pdf.sha256` passed `shasum -a 256 -c` (`OK`).
4. **Tools Not Installed Here:** `qpdf` is not installed on this macOS host (`NOT TESTED`).
