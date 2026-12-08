#!/usr/bin/env python3
"""
SECDNA Official Standards & Methodology Feed Builder
Fetches official OWASP WSTG release metadata & checklists directly from OWASP/wstg,
maps controls to SECDNA's 6-stage Kali-aligned defensive pipeline (PTES, NIST SP 800-115,
OWASP API Top 10, UU PDP, BSSN/SPBE), and emits SHA-256 verified JSON artifacts.
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import os
import pathlib
import sys
import urllib.request

SCHEMA_VERSION = 1
USER_AGENT = "SECDNA-Standards-Builder/1.0"
WSTG_LATEST_RELEASE_API = "https://api.github.com/repos/OWASP/wstg/releases/latest"
WSTG_CHECKLIST_RAW_CANDIDATES = [
    "https://raw.githubusercontent.com/OWASP/wstg/{ref}/checklists/checklist.json",
    "https://raw.githubusercontent.com/OWASP/wstg/{ref}/checklist/checklist.json",
]

# Deterministic mapping from official WSTG ID prefixes to SECDNA metadata & tag aliases
PREFIX_METADATA = {
    "WSTG-INFO": {
        "tags": ["SERVER_BANNER_LEAK", "SECURITY_HEADERS", "SECURITY_MISCONFIGURATION"],
        "kali_stage": "1_info_gathering",
        "ptes_stage": "Intelligence Gathering",
        "nist_phase": "Target Identification & Analysis",
        "api_refs": ["API9:2023"],
    },
    "WSTG-CONF": {
        "tags": [
            "SECURITY_HEADERS",
            "TLS_TRANSPORT",
            "CORS_DEBUG_MISCONFIG",
            "SECURITY_MISCONFIGURATION",
            "SUPPLY_CHAIN_SCA",
            "SUPPLY_CHAIN_RISK",
            "KNOWN_CVE_KEV",
            "FRAMEWORK_EOL",
            "API_SURFACE_AND_RATE_LIMIT",
        ],
        "kali_stage": "2_server_tls_headers",
        "ptes_stage": "Vulnerability Analysis",
        "nist_phase": "Target Vulnerability Validation",
        "api_refs": ["API8:2023"],
    },
    "WSTG-IDNT": {
        "tags": ["MISSING_ACCESS_CONTROL"],
        "kali_stage": "3_routes_and_sensitive_files",
        "ptes_stage": "Intelligence Gathering",
        "nist_phase": "Target Identification & Analysis",
        "api_refs": ["API2:2023"],
    },
    "WSTG-ATHN": {
        "tags": ["JWT_AUTH_WEAKNESS", "CREDENTIAL_HYGIENE"],
        "kali_stage": "4_traffic_session_authz",
        "ptes_stage": "Vulnerability Analysis",
        "nist_phase": "Target Vulnerability Validation",
        "api_refs": ["API2:2023"],
    },
    "WSTG-ATHZ": {
        "tags": ["IDOR_BOLA", "IDOR_BOLA_VIOLATION", "BFLA_PRIVILEGE_ESCALATION", "MISSING_ACCESS_CONTROL"],
        "kali_stage": "4_traffic_session_authz",
        "ptes_stage": "Vulnerability Analysis",
        "nist_phase": "Target Vulnerability Validation",
        "api_refs": ["API1:2023", "API5:2023"],
    },
    "WSTG-SESS": {
        "tags": ["INSECURE_COOKIE", "COOKIE_SESSION_HARDENING", "SESSION_STORAGE", "CSRF_PROTECTION"],
        "kali_stage": "4_traffic_session_authz",
        "ptes_stage": "Vulnerability Analysis",
        "nist_phase": "Target Vulnerability Validation",
        "api_refs": ["API2:2023"],
    },
    "WSTG-INPV": {
        "tags": [
            "XSS_SINK",
            "INJECTION_OR_XSS_SINK",
            "INSECURE_DESERIALIZATION_OR_EXEC",
            "SQL_INJECTION",
            "SSRF_HYGIENE",
            "SSRF_UNVALIDATED_FETCH",
            "LLM_PROMPT_AND_OUTPUT_RISK",
        ],
        "kali_stage": "5_vuln_verification_safe",
        "ptes_stage": "Vulnerability Analysis",
        "nist_phase": "Target Vulnerability Validation",
        "api_refs": ["API7:2023", "API8:2023"],
    },
    "WSTG-ERRH": {
        "tags": ["FAIL_OPEN_EXCEPTION", "STACK_TRACE_LEAK", "MISHANDLING_EXCEPTIONAL_CONDITIONS"],
        "kali_stage": "5_vuln_verification_safe",
        "ptes_stage": "Vulnerability Analysis",
        "nist_phase": "Target Vulnerability Validation",
        "api_refs": ["API8:2023"],
    },
    "WSTG-CRYP": {
        "tags": ["TLS_TRANSPORT", "CLIENT_SECRET_EXPOSURE"],
        "kali_stage": "2_server_tls_headers",
        "ptes_stage": "Vulnerability Analysis",
        "nist_phase": "Review Techniques",
        "api_refs": ["API2:2023"],
    },
    "WSTG-BUSL": {
        "tags": ["BOPLA_MASS_ASSIGNMENT"],
        "kali_stage": "5_vuln_verification_safe",
        "ptes_stage": "Vulnerability Analysis",
        "nist_phase": "Target Vulnerability Validation",
        "api_refs": ["API6:2023"],
    },
    "WSTG-CLNT": {
        "tags": ["XSS_SINK", "CLIENT_SECRET_EXPOSURE", "SESSION_STORAGE", "PII_STORAGE_UNPROTECTED"],
        "kali_stage": "4_traffic_session_authz",
        "ptes_stage": "Vulnerability Analysis",
        "nist_phase": "Target Vulnerability Validation",
        "api_refs": ["API3:2023"],
    },
    "WSTG-APIT": {
        "tags": ["IDOR_BOLA", "IDOR_BOLA_VIOLATION", "BOPLA_MASS_ASSIGNMENT", "GRAPHQL_EXPOSURE", "API_SURFACE_AND_RATE_LIMIT"],
        "kali_stage": "4_traffic_session_authz",
        "ptes_stage": "Vulnerability Analysis",
        "nist_phase": "Target Vulnerability Validation",
        "api_refs": ["API1:2023", "API3:2023", "API9:2023"],
    },
}

DEFAULT_META = {
    "tags": ["GENERAL_WEB_SECURITY"],
    "kali_stage": "5_vuln_verification_safe",
    "ptes_stage": "Vulnerability Analysis",
    "nist_phase": "Target Vulnerability Validation",
    "api_refs": [],
}


def http_get_json(url: str) -> dict:
    headers = {"User-Agent": USER_AGENT, "Accept": "application/vnd.github+json"}
    token = os.environ.get("GITHUB_TOKEN")
    if token and "api.github.com" in url:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fetch_wstg_checklist(ref: str) -> dict:
    last_err: Exception | None = None
    for tmpl in WSTG_CHECKLIST_RAW_CANDIDATES:
        url = tmpl.format(ref=ref)
        try:
            return http_get_json(url)
        except Exception as exc:
            last_err = exc
    raise RuntimeError(f"Failed fetching WSTG checklist for ref '{ref}': {last_err}")


def infer_meta(wstg_id: str) -> dict:
    parts = wstg_id.split("-")
    prefix = "-".join(parts[:2]) if len(parts) >= 2 else wstg_id
    return PREFIX_METADATA.get(prefix, DEFAULT_META)


def parse_official_checklist(checklist_data: dict, version_label: str, channel: str) -> list[dict]:
    controls = []
    categories = checklist_data.get("categories", {})
    for cat_name, cat_obj in categories.items():
        for test in cat_obj.get("tests", []):
            wid = str(test.get("id", "")).strip()
            name = str(test.get("name", "")).strip()
            if not wid or not name:
                continue
            meta = infer_meta(wid)
            controls.append({
                "id": wid,
                "category": cat_name,
                "title": name,
                "wstg_version": version_label,
                "channel": channel,
                "kali_stage": meta["kali_stage"],
                "ptes_stage": meta["ptes_stage"],
                "nist_phase": meta["nist_phase"],
                "owasp_api_refs": meta["api_refs"],
                "compliance_tags": meta["tags"],
                "safe_mode": "defensive_non_destructive",
            })
    return controls


def build_bundle(sample_only: bool, release_base_url: str) -> tuple[dict, dict]:
    now_iso = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    if sample_only:
        stable_ver = "4.2"
        preview_ver = "5.0-dev"
        controls = [
            {
                "id": "WSTG-INFO-02",
                "category": "Information Gathering",
                "title": "Fingerprint Web Server",
                "wstg_version": "4.2",
                "channel": "stable",
                "kali_stage": "1_info_gathering",
                "ptes_stage": "Intelligence Gathering",
                "nist_phase": "Target Identification & Analysis",
                "owasp_api_refs": ["API9:2023"],
                "compliance_tags": ["SERVER_BANNER_LEAK", "SECURITY_HEADERS", "SECURITY_MISCONFIGURATION"],
                "safe_mode": "passive_headers_and_local_intel",
            },
            {
                "id": "WSTG-ATHZ-04",
                "category": "Authorization Testing",
                "title": "Testing for Insecure Direct Object References",
                "wstg_version": "4.2",
                "channel": "stable",
                "kali_stage": "4_traffic_session_authz",
                "ptes_stage": "Vulnerability Analysis",
                "nist_phase": "Target Vulnerability Validation",
                "owasp_api_refs": ["API1:2023", "API5:2023"],
                "compliance_tags": ["IDOR_BOLA", "IDOR_BOLA_VIOLATION", "MISSING_ACCESS_CONTROL"],
                "safe_mode": "multi_identity_readonly_replay",
            },
            {
                "id": "WSTG-INPV-01",
                "category": "Input Validation Testing",
                "title": "Testing for Reflected Cross Site Scripting",
                "wstg_version": "4.2",
                "channel": "stable",
                "kali_stage": "5_vuln_verification_safe",
                "ptes_stage": "Vulnerability Analysis",
                "nist_phase": "Target Vulnerability Validation",
                "owasp_api_refs": ["API8:2023"],
                "compliance_tags": ["XSS_SINK", "INJECTION_OR_XSS_SINK", "CSP_WEAKNESS"],
                "safe_mode": "ast_and_benign_canary",
            },
        ]
    else:
        rel = http_get_json(WSTG_LATEST_RELEASE_API)
        tag_name = str(rel.get("tag_name", "v4.2")).strip()
        stable_ver = tag_name.lstrip("v")
        stable_checklist = fetch_wstg_checklist(tag_name)
        controls = parse_official_checklist(stable_checklist, stable_ver, "stable")

        preview_ver = None
        try:
            master_checklist = fetch_wstg_checklist("master")
            stable_ids = {c["id"] for c in controls}
            master_controls = parse_official_checklist(master_checklist, "5.0-dev", "preview")
            new_preview = [c for c in master_controls if c["id"] not in stable_ids]
            if new_preview:
                preview_ver = "5.0-dev"
                controls.extend(new_preview)
        except Exception as exc:
            print(f"[warn] preview branch fetch skipped: {exc}", file=sys.stderr)

    bundle = {
        "schema_version": SCHEMA_VERSION,
        "generated_at": now_iso,
        "wstg_stable_version": stable_ver,
        "wstg_preview_version": preview_ver,
        "sources": [
            {"name": "OWASP WSTG", "version": f"v{stable_ver}", "url": "https://github.com/OWASP/wstg"},
            {"name": "OWASP Top 10", "version": "2025", "url": "https://owasp.org/Top10/"},
            {"name": "OWASP API Security Top 10", "version": "2023", "url": "https://owasp.org/API-Security/"},
            {"name": "OWASP ASVS", "version": "5.0.0", "url": "https://github.com/OWASP/ASVS"},
            {"name": "PTES", "version": "Standard", "url": "http://www.pentest-standard.org/"},
            {"name": "NIST SP 800-115", "version": "Rev 1", "url": "https://csrc.nist.gov/publications/detail/sp/800-115/final"},
            {"name": "UU PDP Indonesia", "version": "UU No. 27/2022", "url": "https://peraturan.bpk.go.id"},
            {"name": "BSSN / SPBE", "version": "National Security Baseline", "url": "https://bssn.go.id"},
        ],
        "wstg_controls": controls,
    }

    raw_bytes = json.dumps(bundle, indent=2, ensure_ascii=False).encode("utf-8")
    digest = hashlib.sha256(raw_bytes).hexdigest()

    manifest = {
        "schema_version": SCHEMA_VERSION,
        "generated_at": now_iso,
        "wstg_stable_version": stable_ver,
        "wstg_preview_version": preview_ver,
        "bundle_url": f"{release_base_url.rstrip('/')}/standards-bundle.json",
        "bundle_sha256": digest,
        "bundle_bytes": len(raw_bytes),
        "controls_count": len(controls),
    }
    return bundle, manifest


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out-dir", default="dist-intel")
    parser.add_argument(
        "--release-base-url",
        default="https://github.com/Harizalbanget/secdna/releases/download/intel-latest",
    )
    parser.add_argument("--sample-test", action="store_true")
    args = parser.parse_args()

    out_dir = pathlib.Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    bundle, manifest = build_bundle(args.sample_test, args.release_base_url)
    (out_dir / "standards-bundle.json").write_text(
        json.dumps(bundle, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    (out_dir / "standards-manifest.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    print(
        f"Built standards-bundle.json (WSTG stable={manifest['wstg_stable_version']}, "
        f"controls={manifest['controls_count']}, sha256={manifest['bundle_sha256'][:16]}...)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
