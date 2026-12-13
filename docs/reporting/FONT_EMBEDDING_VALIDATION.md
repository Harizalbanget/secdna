# Native macOS Font Embedding Validation (`QA-15`)

## 1. Embedded Fonts Used (`crates/report-generator/src/ttf.rs`)
SecDNA embeds Apple Silicon system TrueType fonts directly as Unicode `Type0` composite fonts (`CIDFontType2` + `Identity-H` encoding + full `/ToUnicode` CMap stream):
- **`SECDNA-Sans`** (Regular sans-serif)
- **`SECDNA-Sans-Bold`** (Bold sans-serif)
- **`SECDNA-Mono`** (Monospace technical excerpts & IDs)

## 2. Independent Poppler `pdffonts` Results Across All 10 Sample PDFs
Every generated sample PDF was checked with `pdffonts` (using `-upw` for the encrypted sample):

| Sample PDF | `SECDNA-Sans` (`emb`/`uni`) | `SECDNA-Sans-Bold` (`emb`/`uni`) | `SECDNA-Mono` (`emb`/`uni`) | Type & Encoding |
| --- | --- | --- | --- | --- |
| `SecDNA_Laporan_Kerentanan_DemoCommerce_ID.pdf` | `yes` / `yes` | `yes` / `yes` | `yes` / `yes` | `CID TrueType` / `Identity-H` |
| `SecDNA_Vulnerability_Report_DemoCommerce_EN.pdf` | `yes` / `yes` | `yes` / `yes` | `yes` / `yes` | `CID TrueType` / `Identity-H` |
| `SecDNA_Laporan_Kerentanan_Partial_ID.pdf` | `yes` / `yes` | `yes` / `yes` | `yes` / `yes` | `CID TrueType` / `Identity-H` |
| `SecDNA_Vulnerability_Report_Large100_EN.pdf` | `yes` / `yes` | `yes` / `yes` | `yes` / `yes` | `CID TrueType` / `Identity-H` |
| `SecDNA_Vulnerability_Report_ZeroFinding_EN.pdf` | `yes` / `yes` | `yes` / `yes` | `yes` / `yes` | `CID TrueType` / `Identity-H` |
| `SecDNA_Sample_Historical_Assessment_ID.pdf` | `yes` / `yes` | `yes` / `yes` | `yes` / `yes` | `CID TrueType` / `Identity-H` |
| `SecDNA_Sample_Encrypted_Report_ID.pdf` (`-upw`) | `yes` / `yes` | `yes` / `yes` | `yes` / `yes` | `CID TrueType` / `Identity-H` |
| `SecDNA_Sample_Failed_Assessment_EN.pdf` | `yes` / `yes` | `yes` / `yes` | `yes` / `yes` | `CID TrueType` / `Identity-H` |
| `SecDNA_Sample_Large1000_EN.pdf` | `yes` / `yes` | `yes` / `yes` | `yes` / `yes` | `CID TrueType` / `Identity-H` |
| `SecDNA_Sample_ZeroFinding_ID.pdf` | `yes` / `yes` | `yes` / `yes` | `yes` / `yes` | `CID TrueType` / `Identity-H` |

## 3. Unicode & Copy-Paste Integrity
`pdftotext` extraction verified accurate Unicode round-tripping across Indonesian diacritics/en-dashes (`—`), technical symbols, and monospace code snippets.
