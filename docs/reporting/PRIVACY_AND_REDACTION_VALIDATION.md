# Privacy, Redaction & Isolation Validation (`QA-12`)

## 1. Automated Pre-Render Sanitization (`crates/report-generator/src/redaction.rs`)
Every exported PDF passes through mandatory pre-render scrubbing before entering PDF strings or compressed streams:
- **API Keys & Tokens:** Google API keys (`AIza...`), Stripe (`sk_live_...`, `rk_live_...`), GitHub tokens (`ghp_...`), AWS keys (`AKIA...`), JWT payloads (`eyJ...`), and Bearer headers -> `[REDACTED]`.
- **Database DSN Passwords & Internal IPs:** Postgres/MySQL/Mongo credentials and private/internal IPs -> `[REDACTED_CREDENTIAL]` / `[REDACTED_INTERNAL_IP]`.
- **Personal Identifiable Information (UU PDP No. 27/2022):** Indonesian NIK 16-digit numbers and email addresses -> `[REDACTED_NIK]` / `[REDACTED_EMAIL]`.
- **Host Path Normalization:** Absolute developer paths (`/Users/<name>/...`) stripped relative to `project_root` via `normalize_project_relative_path`.
- **HTML / Script Neutralization:** `<script>` and `javascript:` neutralized before text emission.
- **No Remediation Leakage:** Even when raw `Finding` objects contain `remediation_summary` and `secure_code_example`, `AssessmentReport` excludes them by schema design and PDF streams are tested for zero leakage.

## 2. Independent Verification Results
1. `redaction_and_injection_neutralization_remove_secrets_and_abs_paths` (**PASS**): Verified masking of Google key, JWT signature, DB password, internal IP, 16-digit NIK, email, `/Users/...`, `<script>`, and `javascript:`.
2. `section_w_edge_cases_dedup_zero_partial_failed_and_bilingual_consistency` (**PASS**): Decompressed Zlib PDF content streams and verified zero presence of `sk_live_51ABC`, `MySecret123`, `DO_NOT_LEAK_REMEDIATION_TEXT_IN_PDF`, `DO_NOT_LEAK_REPLACEMENT_CODE_IN_PDF`, or `/Users/secretuser`.
3. `pdftotext` Python verification across all regenerated sample PDFs confirmed zero leaked sentinel secrets or remediation strings.
4. **Local-First Execution:** `report-generator` has no HTTP client dependency in `crates/report-generator/Cargo.toml` — PDF generation performs zero outbound network requests.
