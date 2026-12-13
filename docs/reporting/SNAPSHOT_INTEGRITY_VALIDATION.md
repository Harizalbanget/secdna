# Snapshot Integrity Validation (`QA-01`, `QA-06`, `QA-11`)

## 1. Canonical Language-Independent Hashing Design
In `crates/report-generator/src/normalizer.rs` (`build_immutable_snapshot`) and `schema.rs` (`ImmutableAssessmentSnapshot`), the canonical `assessment_snapshot_sha256` is computed exclusively over canonical JSON serialized from language-independent assessment facts:
- `snapshot_schema_version` (`"1.0.0"`)
- `assessment_id`
- `assessment_started_at`, `assessment_completed_at`, `assessment_status`
- `secdna_version`, `scanner_versions`, `ruleset_versions`
- `vulnerability_database_source`, `vulnerability_database_version`, `vulnerability_database_updated_at`
- `files_discovered`, `files_assessed`, `dependencies_discovered`, `dependencies_assessed`
- Sorted canonical `CanonicalFindingFact` items (`finding_id`, `fingerprint`, `rule_id`, `category_key`, `severity_rank`, `confidence`, `verification_status`, `cvss_version`, `cvss_score`, `cvss_vector`, sorted `cwe_ids`, sorted `cve_ids`, normalized `affected_file`, `affected_line_start`, `affected_endpoint`, `occurrence_count`, `evidence_hash`)

Excluded from the hash:
- `report_language` (`id-ID` vs `en-US`)
- Presentation metadata (`organization_name`, `confidentiality_classification`)
- Localized headings, labels, and explanatory prose

## 2. Independent Verification Results
1. **Demo Commerce EN vs ID Parity:**
   - `SecDNA_Laporan_Kerentanan_DemoCommerce_ID.pdf` Assessment ID: `00000000-0000-4000-8000-000000000001`
   - `SecDNA_Vulnerability_Report_DemoCommerce_EN.pdf` Assessment ID: `00000000-0000-4000-8000-000000000001`
   - Canonical Snapshot SHA-256 (verified identically via `pdftotext` on both PDFs):  
     `b11e9db87afeb639eb6ec235463ce2588cffe22889bc6c221ecbbec617c78326`
   - Sidecar PDF file SHA-256 hashes differ as expected because rendered language bytes differ.
2. **Presentation Mutation Test:** `qa_01_02_03_04_integrity_localization_semantics_and_standards_verification` confirmed changing `organization_name` and `confidentiality_classification` preserves the exact `assessment_snapshot_sha256`.
3. **Technical Finding Mutation Test:** Changing severity on one finding immediately changes `assessment_snapshot_sha256` (`assert_ne!` passed).
4. **Scenario UUID Isolation (`QA-06`):** Each synthetic sample scenario (`Partial_ID` `...0002`, `Large100_EN` `...0003`, `ZeroFinding_EN` `...0004`, `Historical_ID` `...0005`, `Encrypted_ID` `...0006`, `Failed_EN` `...0007`, `Large1000_EN` `...0008`, `ZeroFinding_ID` `...0009`) holds a distinct `assessment_id`.
