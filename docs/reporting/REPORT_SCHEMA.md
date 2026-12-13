# SECDNA Canonical Assessment Report Schema (`1.0.0`)

Defined in `crates/report-generator/src/schema.rs` (`REPORT_SCHEMA_VERSION = "1.0.0"`).

## Top-Level Structure: `AssessmentReport`
| Field | Type | Description |
| --- | --- | --- |
| `report_id` | `String` | Deterministic/unique report identifier (e.g. `SEC-RPT-20261213-A1B2C3`) |
| `report_schema_version` | `String` | Semantic report schema version (`"1.0.0"`) |
| `report_revision` | `u32` | Revision counter starting at `1` |
| `assessment_id` | `String` | Source scan UUID or consolidated workspace snapshot ID |
| `assessment_snapshot_sha256` | `String` | Language-invariant SHA-256 over immutable finding summary & IDs |
| `application_name` | `String` | Target application display name |
| `application_version` | `Option<String>` | Optional target application version |
| `organization_name` | `Option<String>` | Optional organization name |
| `prepared_for` | `Option<String>` | Optional recipient metadata |
| `assessment_reference_number` | `Option<String>` | Optional engagement/ticket reference |
| `assessment_profile` | `AssessmentProfile` | `general_application`, `web_application`, `api`, `mobile_application`, `spbe_application`, `other` |
| `assessment_status` | `AssessmentCompletionStatus` | `completed`, `partial`, `cancelled`, `failed`, `running` |
| `standards_registry_version` | `String` | Versioned standards registry tag (`2026.12.1`) |
| `assessment_statistics` | `AssessmentStatistics` | Unique findings count, occurrence count, severity, CWE, OWASP & category distributions |
| `findings` | `Vec<VulnerabilityFinding>` | Deduplicated normalized findings |
| `report_language` | `SingleReportLocale` | `id_id` or `en_us` |
| `confidentiality_classification` | `ConfidentialityClassification` | `confidential` (default), `internal_use_only`, `restricted` |

## Per-Finding Model: `VulnerabilityFinding`
Intentionally excludes all remediation instructions, patch snippets, replacement source code, and remediation deadlines.
- Identifiers: `finding_id`, `fingerprint`, `rule_id`, `scanner_name`, `scanner_version`
- Classification & Scoring: `severity`, `severity_source`, `confidence`, `verification_status`, `cvss_version`, `cvss_score`, `cvss_vector`, `cvss_nomenclature`, `cvss_source`
- References: `cwe_ids`, `cve_ids`, `owasp_mappings`, `asvs_masvs_mappings`, `bssn_mappings`, `references`
- Location & Evidence: `affected_component`, `affected_file` (project-relative), `affected_line_start`, `affected_line_end`, `affected_endpoint`, `affected_dependency`, `installed_version`, `evidence` (redacted), `evidence_omitted_reason`, `evidence_hash`
- Risk Context & Limitations: `occurrence_count`, `first_detected_at`, `assessment_method`, `technical_impact`, `confidentiality_impact`, `integrity_impact`, `availability_impact`, `assessment_limitations`, `professional_validation_requirement`
