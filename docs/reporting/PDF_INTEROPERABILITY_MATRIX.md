# PDF Interoperability Matrix (`QA-14`)

Only viewers and verification engines **actually executed** in this environment are reported as `PASS`. Viewers not tested here are honestly recorded as `NOT TESTED`.

| Viewer / Validator | Platform / Environment | Unencrypted Samples | AES-256 Encrypted Sample | Outlines / `/ToUnicode` Text | Status |
| --- | --- | --- | --- | --- | --- |
| **Apple `PDFKit`** (`swift` native framework backing macOS Preview) | macOS `aarch64-apple-darwin` | Loaded all 9 unencrypted PDFs cleanly (7–726 pages) | Rejected wrong password (`false`), unlocked with exact password (`true`, 10 pages) | Verified `15` outlines on all 10 PDFs | **`PASS`** |
| **Poppler `pdftotext`** | macOS Homebrew `/opt/homebrew/bin/pdftotext` | Extracted text & verified 100/100 and 1000/1000 indexes + ID/EN parity | Extracted cleanly with `-upw`; rejected access without password | Verified Unicode extraction & 0 untranslated ID labels | **`PASS`** |
| **Poppler `pdffonts`** | macOS Homebrew `/opt/homebrew/bin/pdffonts` | Confirmed 3 `CID TrueType` (`Identity-H`, `emb=yes`, `uni=yes`) | Confirmed with `-upw`; rejected without password | Font CMap & embedding verified | **`PASS`** |
| **Poppler `pdfinfo`** | macOS Homebrew `/opt/homebrew/bin/pdfinfo` | Verified PDF `1.7`, exact page counts & sizes | Verified PDF `2.0`, `algorithm:AES-256`, permissions | Metadata & page count match | **`PASS`** |
| **Poppler `pdftoppm`** | macOS Homebrew `/opt/homebrew/bin/pdftoppm` | Rasterized `DemoCommerce_ID`, `Partial_ID`, `Large100_EN`, `Historical_ID`, `Failed_EN` to PNGs for visual inspection | — | Confirmed official vector logo & fixed bold table wrap (`demo_id_fixed-04.png`) | **`PASS`** |
| **`qpdf`** CLI validator | Not installed on host | — | — | — | **`NOT TESTED`** |
| **Adobe Acrobat Reader** | macOS / Windows | — | — | — | **`NOT TESTED`** |
| **Google Chrome / Edge / Firefox / Safari UI** | macOS / Cross-platform | — | — | — | **`NOT TESTED`** |
| **Apple Preview GUI interactive click** | macOS GUI | — | — | Backed by Apple `PDFKit` (`PASS` programmatically), interactive GUI not clicked | **`NOT TESTED`** |
| **iOS Files / Android Drive / Linux Evince/Okular** | Mobile / Linux | — | — | — | **`NOT TESTED`** |
