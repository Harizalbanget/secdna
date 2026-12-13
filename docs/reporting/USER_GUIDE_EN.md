# User Guide: Exporting Vulnerability Assessment Reports (SECDNA)

## Overview
The **Vulnerability Assessment Report Generator** exports structured, formal **A4 PDF** assessment documentation completely **locally (offline-first)** without sending source code, credentials, or findings to external servers.

## Exporting via SECDNA Desktop
1. Open **Export Report** (`Reports`) from the left sidebar.
2. Select **Vulnerability Assessment Report (PDF)**.
3. Choose an existing completed/partial scan snapshot (or consolidated findings).
4. Choose **Report Language**: `Bahasa Indonesia`, `English`, or `Both Languages — 2 Separate PDF Files`.
5. Choose the **Assessment Profile**, **Document Classification** (default `Confidential`), optional metadata, and evidence/AES-256 password options.
6. Review the live **Report Output Preview** card and click **Save & Generate A4 PDF**.
7. Verify file integrity anytime using the companion `.sha256` sidecar:
   ```bash
   shasum -a 256 -c <report-file>.pdf.sha256
   ```

## Exporting via Headless CLI (`secdna-cli`)
```bash
secdna-cli export-pdf \
  --scan-id <SCAN_UUID> \
  --db ~/Library/Application\ Support/app.secdna.desktop/secdna_audit.db \
  --lang both \
  --out ./reports/
```
