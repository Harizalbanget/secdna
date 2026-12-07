#!/usr/bin/env python3
"""
SECDNA Security Intel Feed Compiler
Compiles free upstream feeds (OSV.dev bulk ZIPs, CISA KEV JSON, endoflife.date API v1)
into a compact, indexed SQLite database compressed with Zstandard (secdna-intel.db.zst)
plus an integrity manifest (intel-manifest.json).
"""

from __future__ import annotations

import argparse
import hashlib
import io
import json
import os
import shutil
import sqlite3
import subprocess
import sys
import urllib.error
import urllib.request
import zipfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

USER_AGENT = "SECDNA-Intel-Builder/1.0 (+https://github.com/Harizalbanget/secdna)"
OSV_ECOSYSTEMS = ["npm", "Packagist", "PyPI", "Go", "crates.io"]
KEV_URL = "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
EOL_FULL_URL = "https://endoflife.date/api/v1/products/full"
EOL_PRODUCT_SLUGS = [
    "nodejs",
    "php",
    "laravel",
    "nextjs",
    "react",
    "vue",
    "nuxt",
    "django",
    "python",
    "fastapi",
    "ruby",
    "rails",
    "go",
    "postgresql",
    "mysql",
    "mariadb",
    "redis",
    "nginx",
    "wordpress",
]
TARGET_EOL_SET = set(EOL_PRODUCT_SLUGS)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def fetch_bytes(url: str, timeout: int = 120) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read()


def fetch_json(url: str, timeout: int = 60) -> Any:
    return json.loads(fetch_bytes(url, timeout=timeout).decode("utf-8"))


def init_schema(conn: sqlite3.Connection) -> None:
    conn.executescript(
        """
        CREATE TABLE IF NOT EXISTS intel_meta (
            key TEXT PRIMARY KEY,
            value TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS osv_advisories (
            id TEXT PRIMARY KEY,
            cve_ids TEXT NOT NULL,
            severity TEXT NOT NULL,
            cvss_score REAL,
            summary TEXT NOT NULL,
            reference_url TEXT NOT NULL,
            published TEXT NOT NULL,
            modified TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS osv_affected (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            advisory_id TEXT NOT NULL,
            ecosystem TEXT NOT NULL,
            package_name TEXT NOT NULL,
            range_type TEXT NOT NULL,
            introduced TEXT,
            fixed TEXT,
            last_affected TEXT
        );

        CREATE INDEX IF NOT EXISTS idx_osv_eco_pkg
            ON osv_affected(ecosystem, package_name);

        CREATE TABLE IF NOT EXISTS cisa_kev (
            cve_id TEXT PRIMARY KEY,
            vendor_project TEXT NOT NULL,
            product TEXT NOT NULL,
            vulnerability_name TEXT NOT NULL,
            date_added TEXT NOT NULL,
            due_date TEXT NOT NULL,
            ransomware_use TEXT NOT NULL,
            required_action TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS eol_cycles (
            product_slug TEXT NOT NULL,
            cycle TEXT NOT NULL,
            aliases TEXT NOT NULL,
            is_lts INTEGER NOT NULL,
            is_eol INTEGER NOT NULL,
            eol_from TEXT,
            is_maintained INTEGER NOT NULL,
            latest_patch TEXT,
            PRIMARY KEY (product_slug, cycle)
        );
        """
    )


def normalize_ecosystem(eco: str) -> str:
    low = eco.strip().lower()
    if low == "npm":
        return "npm"
    if low == "packagist":
        return "Packagist"
    if low == "pypi":
        return "PyPI"
    if low == "go":
        return "Go"
    if low in ("crates.io", "cargo"):
        return "crates.io"
    return eco.strip()


def extract_severity(adv: dict[str, Any]) -> tuple[str, float | None]:
    db_spec = adv.get("database_specific") or {}
    raw_sev = str(db_spec.get("severity") or "").strip().lower()
    score: float | None = None

    for sev_entry in adv.get("severity") or []:
        s_val = str(sev_entry.get("score") or "")
        if s_val.replace(".", "", 1).isdigit():
            try:
                score = float(s_val)
            except ValueError:
                pass

    if not raw_sev:
        if score is not None:
            if score >= 9.0:
                raw_sev = "critical"
            elif score >= 7.0:
                raw_sev = "high"
            elif score >= 4.0:
                raw_sev = "medium"
            else:
                raw_sev = "low"
        else:
            raw_sev = "medium"
    elif raw_sev == "moderate":
        raw_sev = "medium"

    return raw_sev, score


def extract_reference_url(adv: dict[str, Any]) -> str:
    refs = adv.get("references") or []
    for preferred in ("ADVISORY", "WEB", "FIX", "PACKAGE"):
        for r in refs:
            if r.get("type") == preferred and r.get("url"):
                return str(r["url"])
    for r in refs:
        if r.get("url"):
            return str(r["url"])
    adv_id = adv.get("id", "")
    return f"https://osv.dev/vulnerability/{adv_id}"


def ingest_osv_record(
    conn: sqlite3.Connection, adv: dict[str, Any], default_ecosystem: str
) -> tuple[int, int]:
    if adv.get("withdrawn"):
        return 0, 0

    adv_id = str(adv.get("id") or "").strip()
    if not adv_id:
        return 0, 0

    aliases = [str(a) for a in (adv.get("aliases") or []) if str(a).startswith("CVE-")]
    if adv_id.startswith("CVE-") and adv_id not in aliases:
        aliases.insert(0, adv_id)
    cve_ids_json = json.dumps(aliases)

    severity, cvss_score = extract_severity(adv)
    summary = str(adv.get("summary") or adv.get("details") or adv_id).strip()[:500]
    ref_url = extract_reference_url(adv)
    published = str(adv.get("published") or "")
    modified = str(adv.get("modified") or "")

    affected_rows: list[tuple[str, str, str, str, str | None, str | None, str | None]] = []
    for aff in adv.get("affected") or []:
        pkg = aff.get("package") or {}
        eco = normalize_ecosystem(str(pkg.get("ecosystem") or default_ecosystem))
        pkg_name = str(pkg.get("name") or "").strip().lower()
        if not pkg_name:
            continue

        ranges = aff.get("ranges") or []
        if ranges:
            for rng in ranges:
                range_type = str(rng.get("type") or "ECOSYSTEM")
                events = rng.get("events") or []
                introduced: str | None = None
                fixed: str | None = None
                last_affected: str | None = None
                for ev in events:
                    if "introduced" in ev:
                        if introduced is not None and (fixed is not None or last_affected is not None):
                            affected_rows.append(
                                (adv_id, eco, pkg_name, range_type, introduced, fixed, last_affected)
                            )
                            fixed = None
                            last_affected = None
                        introduced = str(ev["introduced"])
                    elif "fixed" in ev:
                        fixed = str(ev["fixed"])
                    elif "last_affected" in ev:
                        last_affected = str(ev["last_affected"])
                if introduced is not None or fixed is not None or last_affected is not None:
                    affected_rows.append(
                        (adv_id, eco, pkg_name, range_type, introduced, fixed, last_affected)
                    )
        else:
            for ver in aff.get("versions") or []:
                v_str = str(ver).strip()
                if v_str:
                    affected_rows.append((adv_id, eco, pkg_name, "EXACT", v_str, None, v_str))

    if not affected_rows:
        return 0, 0

    conn.execute(
        """
        INSERT OR REPLACE INTO osv_advisories
            (id, cve_ids, severity, cvss_score, summary, reference_url, published, modified)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (adv_id, cve_ids_json, severity, cvss_score, summary, ref_url, published, modified),
    )
    conn.executemany(
        """
        INSERT INTO osv_affected
            (advisory_id, ecosystem, package_name, range_type, introduced, fixed, last_affected)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        affected_rows,
    )
    return 1, len(affected_rows)


def ingest_osv_live(conn: sqlite3.Connection) -> tuple[int, int]:
    total_adv = 0
    total_aff = 0
    for eco in OSV_ECOSYSTEMS:
        zip_url = f"https://storage.googleapis.com/osv-vulnerabilities/{eco}/all.zip"
        print(f"[OSV] Downloading {zip_url} ...", flush=True)
        raw = fetch_bytes(zip_url, timeout=240)
        with zipfile.ZipFile(io.BytesIO(raw)) as zf:
            eco_adv = 0
            for name in zf.namelist():
                if not name.endswith(".json"):
                    continue
                try:
                    adv = json.loads(zf.read(name).decode("utf-8"))
                except Exception:
                    continue
                a, f = ingest_osv_record(conn, adv, eco)
                eco_adv += a
                total_adv += a
                total_aff += f
        conn.commit()
        print(f"[OSV] {eco}: {eco_adv} advisories ingested", flush=True)
    return total_adv, total_aff


def ingest_kev_records(conn: sqlite3.Connection, vulns: list[dict[str, Any]]) -> int:
    rows = []
    for v in vulns:
        cve = str(v.get("cveID") or "").strip().upper()
        if not cve:
            continue
        rows.append(
            (
                cve,
                str(v.get("vendorProject") or ""),
                str(v.get("product") or ""),
                str(v.get("vulnerabilityName") or ""),
                str(v.get("dateAdded") or ""),
                str(v.get("dueDate") or ""),
                str(v.get("knownRansomwareCampaignUse") or "Unknown"),
                str(v.get("requiredAction") or ""),
            )
        )
    conn.executemany(
        """
        INSERT OR REPLACE INTO cisa_kev
            (cve_id, vendor_project, product, vulnerability_name, date_added, due_date, ransomware_use, required_action)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """,
        rows,
    )
    conn.commit()
    return len(rows)


def ingest_eol_products(conn: sqlite3.Connection, products: list[dict[str, Any]]) -> int:
    rows = []
    for prod in products:
        slug = str(prod.get("name") or prod.get("slug") or "").strip().lower()
        if not slug or slug not in TARGET_EOL_SET:
            continue
        aliases = json.dumps([str(a).lower() for a in (prod.get("aliases") or [])])
        for rel in prod.get("releases") or []:
            cycle = str(rel.get("name") or "").strip()
            if not cycle:
                continue
            latest_obj = rel.get("latest") or {}
            latest_patch = (
                str(latest_obj.get("name"))
                if isinstance(latest_obj, dict) and latest_obj.get("name")
                else (str(latest_obj) if isinstance(latest_obj, str) else None)
            )
            rows.append(
                (
                    slug,
                    cycle,
                    aliases,
                    1 if rel.get("isLts") else 0,
                    1 if rel.get("isEol") else 0,
                    str(rel.get("eolFrom")) if rel.get("eolFrom") else None,
                    1 if rel.get("isMaintained", not bool(rel.get("isEol"))) else 0,
                    latest_patch,
                )
            )
    conn.executemany(
        """
        INSERT OR REPLACE INTO eol_cycles
            (product_slug, cycle, aliases, is_lts, is_eol, eol_from, is_maintained, latest_patch)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """,
        rows,
    )
    conn.commit()
    return len(rows)


def ingest_eol_live(conn: sqlite3.Connection) -> int:
    try:
        data = fetch_json(EOL_FULL_URL, timeout=90)
        products = data.get("result") if isinstance(data, dict) else data
        if isinstance(products, list):
            count = ingest_eol_products(conn, products)
            if count > 0:
                print(f"[EOL] Full endpoint ingested {count} cycles", flush=True)
                return count
    except Exception as exc:
        print(f"[EOL] Full endpoint fallback ({exc}), querying targeted slugs...", flush=True)

    collected: list[dict[str, Any]] = []
    for slug in EOL_PRODUCT_SLUGS:
        try:
            d = fetch_json(f"https://endoflife.date/api/v1/products/{slug}", timeout=30)
            res = d.get("result") if isinstance(d, dict) else d
            if isinstance(res, dict):
                collected.append(res)
        except Exception:
            continue
    count = ingest_eol_products(conn, collected)
    print(f"[EOL] Per-product fallback ingested {count} cycles", flush=True)
    return count


def ingest_sample_fixtures(conn: sqlite3.Connection) -> tuple[int, int, int, int]:
    sample_osv = [
        {
            "id": "GHSA-jf85-cpcp-j695",
            "aliases": ["CVE-2021-23337"],
            "summary": "Lodash command injection via template function",
            "database_specific": {"severity": "HIGH"},
            "affected": [
                {
                    "package": {"ecosystem": "npm", "name": "lodash"},
                    "ranges": [
                        {"type": "SEMVER", "events": [{"introduced": "0"}, {"fixed": "4.17.21"}]}
                    ],
                }
            ],
        },
        {
            "id": "GHSA-f82v-jwr5-mffw",
            "aliases": ["CVE-2025-29927"],
            "summary": "Next.js middleware authorization bypass",
            "database_specific": {"severity": "CRITICAL"},
            "affected": [
                {
                    "package": {"ecosystem": "npm", "name": "next"},
                    "ranges": [
                        {
                            "type": "SEMVER",
                            "events": [{"introduced": "15.0.0"}, {"fixed": "15.2.3"}],
                        }
                    ],
                }
            ],
        },
        {
            "id": "GHSA-laravel-sample-001",
            "aliases": ["CVE-2024-52301"],
            "summary": "Laravel framework query manipulation sample advisory",
            "database_specific": {"severity": "HIGH"},
            "affected": [
                {
                    "package": {"ecosystem": "Packagist", "name": "laravel/framework"},
                    "ranges": [
                        {
                            "type": "ECOSYSTEM",
                            "events": [{"introduced": "10.0.0"}, {"fixed": "10.48.23"}],
                        }
                    ],
                }
            ],
        },
        {
            "id": "PYSEC-2021-142",
            "aliases": ["CVE-2020-14343"],
            "summary": "PyYAML arbitrary code execution via FullLoader",
            "database_specific": {"severity": "CRITICAL"},
            "affected": [
                {
                    "package": {"ecosystem": "PyPI", "name": "pyyaml"},
                    "ranges": [
                        {
                            "type": "ECOSYSTEM",
                            "events": [{"introduced": "0"}, {"fixed": "5.4"}],
                        }
                    ],
                }
            ],
        },
    ]

    adv_count = 0
    aff_count = 0
    for rec in sample_osv:
        a, f = ingest_osv_record(conn, rec, "npm")
        adv_count += a
        aff_count += f
    conn.commit()

    kev_count = ingest_kev_records(
        conn,
        [
            {
                "cveID": "CVE-2025-29927",
                "vendorProject": "Vercel",
                "product": "Next.js",
                "vulnerabilityName": "Next.js Middleware Authorization Bypass",
                "dateAdded": "2025-03-25",
                "dueDate": "2025-04-15",
                "knownRansomwareCampaignUse": "Unknown",
                "requiredAction": "Upgrade Next.js to >= 15.2.3",
            }
        ],
    )

    eol_count = ingest_eol_products(
        conn,
        [
            {
                "name": "nodejs",
                "aliases": ["node"],
                "releases": [
                    {
                        "name": "16",
                        "isLts": True,
                        "isEol": True,
                        "eolFrom": "2023-09-11",
                        "isMaintained": False,
                        "latest": {"name": "16.20.2"},
                    },
                    {
                        "name": "22",
                        "isLts": True,
                        "isEol": False,
                        "eolFrom": "2027-04-30",
                        "isMaintained": True,
                        "latest": {"name": "22.14.0"},
                    },
                ],
            },
            {
                "name": "php",
                "aliases": [],
                "releases": [
                    {
                        "name": "7.4",
                        "isLts": False,
                        "isEol": True,
                        "eolFrom": "2022-11-28",
                        "isMaintained": False,
                        "latest": {"name": "7.4.33"},
                    },
                    {
                        "name": "8.3",
                        "isLts": False,
                        "isEol": False,
                        "eolFrom": "2027-12-31",
                        "isMaintained": True,
                        "latest": {"name": "8.3.17"},
                    },
                ],
            },
            {
                "name": "laravel",
                "aliases": ["laravel/framework"],
                "releases": [
                    {
                        "name": "8",
                        "isLts": False,
                        "isEol": True,
                        "eolFrom": "2023-01-24",
                        "isMaintained": False,
                        "latest": {"name": "8.83.27"},
                    }
                ],
            },
        ],
    )
    return adv_count, aff_count, kev_count, eol_count


def compress_zstd(src: Path, dst: Path) -> None:
    try:
        import zstandard as zstd  # type: ignore

        cctx = zstd.ZstdCompressor(level=19)
        with src.open("rb") as fin, dst.open("wb") as fout:
            cctx.copy_stream(fin, fout)
        return
    except ImportError:
        pass

    zstd_bin = shutil.which("zstd")
    if not zstd_bin:
        raise RuntimeError("Neither Python 'zstandard' package nor 'zstd' CLI binary is available.")
    subprocess.run([zstd_bin, "-19", "-q", "-f", str(src), "-o", str(dst)], check=True)


def main() -> int:
    parser = argparse.ArgumentParser(description="Build compressed SECDNA security intel DB")
    parser.add_argument("--out-dir", required=True, help="Output directory for artifacts")
    parser.add_argument(
        "--sample-test",
        action="store_true",
        help="Generate offline sample intel fixture DB without downloading upstream feeds",
    )
    args = parser.parse_args()

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    db_path = out_dir / "secdna-intel.db"
    zst_path = out_dir / "secdna-intel.db.zst"
    manifest_path = out_dir / "intel-manifest.json"

    for p in (db_path, zst_path, manifest_path):
        if p.exists():
            p.unlink()

    built_at = datetime.now(timezone.utc).isoformat()
    conn = sqlite3.connect(str(db_path))
    try:
        init_schema(conn)
        if args.sample_test:
            adv_count, aff_count, kev_count, eol_count = ingest_sample_fixtures(conn)
        else:
            adv_count, aff_count = ingest_osv_live(conn)
            kev_json = fetch_json(KEV_URL, timeout=60)
            kev_count = ingest_kev_records(conn, kev_json.get("vulnerabilities") or [])
            print(f"[KEV] Ingested {kev_count} actively exploited CVEs", flush=True)
            eol_count = ingest_eol_live(conn)

        meta_rows = [
            ("schema_version", "1"),
            ("built_at", built_at),
            ("osv_count", str(adv_count)),
            ("osv_affected_count", str(aff_count)),
            ("kev_count", str(kev_count)),
            ("eol_count", str(eol_count)),
            ("ecosystems", ",".join(OSV_ECOSYSTEMS)),
        ]
        conn.executemany("INSERT OR REPLACE INTO intel_meta (key, value) VALUES (?, ?)", meta_rows)
        conn.commit()
        conn.execute("PRAGMA journal_mode = DELETE;")
        conn.execute("PRAGMA page_size = 4096;")
        conn.execute("VACUUM;")
        conn.execute("ANALYZE;")
    finally:
        conn.close()

    uncompressed_bytes = db_path.stat().st_size
    uncompressed_sha256 = sha256_file(db_path)

    compress_zstd(db_path, zst_path)
    compressed_bytes = zst_path.stat().st_size
    compressed_sha256 = sha256_file(zst_path)

    manifest = {
        "schema_version": 1,
        "built_at": built_at,
        "db_filename": "secdna-intel.db.zst",
        "compressed_bytes": compressed_bytes,
        "uncompressed_bytes": uncompressed_bytes,
        "compressed_sha256": compressed_sha256,
        "uncompressed_sha256": uncompressed_sha256,
        "counts": {
            "osv_advisories": adv_count,
            "osv_affected": aff_count,
            "cisa_kev": kev_count,
            "eol_cycles": eol_count,
        },
        "sources": ["osv.dev", "cisa-kev", "endoflife.date"],
    }
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")

    # Remove intermediate uncompressed .db so only .db.zst + manifest remain in out-dir
    if db_path.exists():
        db_path.unlink()

    print(
        f"[SECDNA Intel] Built {zst_path.name} ({compressed_bytes} bytes zst, {uncompressed_bytes} bytes raw): "
        f"OSV={adv_count}, Affected={aff_count}, KEV={kev_count}, EOL={eol_count}",
        flush=True,
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
