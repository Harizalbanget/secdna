# Panduan `secdna-cli` & Policy-as-Code (CI/CD)

**`secdna-cli`** adalah binary *headless* untuk menjalankan audit keamanan SECDNA secara otomatis dari Terminal maupun pipeline CI/CD (GitHub Actions / GitLab CI) dengan dukungan **Policy-as-Code** dan ekspor **SARIF 2.1.0**.

---

## 1. Perintah Utama

### Audit Source Code Lokal (White-Box)
```bash
secdna-cli scan \
  --path ./proyek-web \
  --policy ./secdna.policy.example.yaml \
  --format sarif \
  --out ./secdna-report.sarif
```

### Audit Build Android (`.apk` / `.aab` — OWASP MASVS v2)
```bash
secdna-cli scan-android \
  --artifact ./app/build/outputs/bundle/release/app-release.aab \
  --policy ./secdna.policy.example.yaml \
  --format json
```

### Audit URL Lokal / Staging Berizin (Runtime + QA)
```bash
secdna-cli audit-url \
  --url http://localhost:3000 \
  --engine auto \
  --qa \
  --policy ./secdna.policy.example.yaml
```

### Uji Multi-Identitas IDOR / BOLA Aman (`GET`/`HEAD` Read-Only)
```bash
secdna-cli audit-url \
  --url http://localhost:3000 \
  --authz-matrix ./authz-matrix.json \
  --policy ./secdna.policy.example.yaml
```

### Update Standar (OWASP WSTG) & Security Intel DB Lokal (OSV.dev + CISA KEV + EOL)
```bash
secdna-cli update-db
# Sertakan kontrol preview WSTG v5.0-dev atau paksa verifikasi ulang SHA-256:
secdna-cli update-db --include-preview --force
# Kembalikan ke bundel standar WSTG sebelumnya (.bak):
secdna-cli update-db --rollback-standards
```

### Mode Offline Total (CI / Air-Gapped)
```bash
secdna-cli scan --path ./proyek-web --offline --format sarif --out ./secdna.sarif
secdna-cli audit-url --url http://localhost:3000 --offline --policy ./secdna.policy.example.yaml
```

### Ekspor Ulang Laporan dari Riwayat Scan
```bash
secdna-cli export \
  --scan-id <SCAN_UUID> \
  --db ~/Library/Application\ Support/app.secdna.desktop/secdna_audit.db \
  --format html \
  --out ./laporan-audit.html
```

Format ekspor yang didukung: `sarif`, `json`, `markdown`, `html`, `bundle`.

---

## 2. Kode Keluar (Deterministic CI Exit Codes)

| Exit Code | Arti | Tindakan Pipeline |
|---|---|---|
| `0` | **Policy Passed** | Lanjutkan build / deploy |
| `1` | **Policy Gate Failed** | Hentikan merge / release (ada pelanggaran ambang batas keamanan atau DNA Drift) |
| `2` | **Configuration / Authorization Error** | Periksa file policy, argumen CLI, atau status *Allowlist* target |

---

## 3. Contoh Policy-as-Code (`secdna.policy.yaml`)

Sesuaikan ambang batas organisasi Anda menggunakan `secdna.policy.example.yaml`:

```yaml
schema_version: 1
max_critical: 0
max_high: 2
fail_on_runtime_confirmed: true
fail_on_dna_drift: true
fail_on_idor: true
required_compliance_frameworks:
  - owasp_top10
  - owasp_asvs
  - uu_pdp
  - bssn_spbe
```

---

## 4. Contoh Integrasi GitHub Actions (macOS Apple Silicon Runner)

```yaml
name: SECDNA Security Gate

on: [push, pull_request]

jobs:
  secdna-audit:
    runs-on: macos-14
    steps:
      - uses: actions/checkout@v4

      - name: Download SECDNA CLI
        run: |
          curl -L -o secdna-cli "https://github.com/Harizalbanget/secdna/releases/latest/download/secdna-cli"
          chmod +x secdna-cli

      - name: Update Local Security Intel DB (OSV + CISA KEV + EOL)
        run: ./secdna-cli update-db

      - name: Run White-Box Policy Gate
        run: |
          ./secdna-cli scan \
            --path . \
            --offline \
            --policy ./secdna.policy.yaml \
            --format sarif \
            --out secdna.sarif

      - name: Upload SARIF to GitHub Security
        if: always()
        uses: github/codeql-action/upload-sarif@v3
        with:
          sarif_file: secdna.sarif
```
