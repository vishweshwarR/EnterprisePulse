# EnterprisePulse – Phase 13 Cleanup Inventory

**Date:** 2026-12-13  
**Project Root:** `C:\Users\DELL\Documents\project\EnterprisePulse`  
**Scope:** Complete recursive inventory (`184` non-`.venv` files + `.venv/` with `10,115` files / `375.66 MB`; `0` empty directories).

---

## Classification Legend

1. **ESSENTIAL** — Core source code, SQL, PBIP report/model definitions, root config, and active screenshots that must remain.
2. **KEEP FOR DOCUMENTATION** — Phase reports, manifests, data dictionaries, and Phase 8 EDA evidence.
3. **LOCAL ONLY** — Raw/processed data, `.venv/`, local PBIX baselines, and Power BI local cache (`cache.abf`, `localSettings.json`) excluded from GitHub via `.gitignore`.
4. **SAFE TO REMOVE** — Confirmed redundant or temporary generated files with zero active dependencies.
5. **NEEDS REVIEW** — Uncertain/historical files requiring user decision before removal.

---

## 1. Root Files & Virtual Environment

| Relative Path | Size | Last Modified | Purpose | Dependencies | Category | Recommended Action & Reason |
|---|---:|---|---|---|---|---|
| `.gitignore` | 409 B | 2026-12-13 20:41:58 | GitHub exclusion rules | Referenced in Phase 12/13 | **ESSENTIAL** | Keep |
| `README.md` | 8,486 B | 2026-12-13 20:41:59 | Repository documentation | Links to `screenshots/`, `scripts/`, `sql/`, `pbip/` | **ESSENTIAL** | Keep |
| `requirements.txt` | 110 B | 2026-12-13 20:41:59 | Pinned Python dependencies | Referenced in `README.md` | **ESSENTIAL** | Keep |
| `.venv/` (`10,115` files) | 375.66 MB | — | Local Python 3.14 virtualenv | Local execution only | **LOCAL ONLY** | Keep locally (excluded by `.gitignore`) |

---

## 2. Dashboard (`dashboard/`)

| Relative Path | Size | Last Modified | Purpose | Dependencies | Category | Recommended Action & Reason |
|---|---:|---|---|---|---|---|
| `dashboard/pbip/EnterprisePulse.pbip` | 187 B | 2026-12-13 20:29:21 | PBIP project entry point | Referenced by `README.md`, Phase 10/11/12 | **ESSENTIAL** | Keep |
| `dashboard/pbip/.gitignore` | 45 B | 2026-12-11 14:32:42 | PBIP local cache ignore | Power BI Desktop | **ESSENTIAL** | Keep |
| `dashboard/pbip/EnterprisePulse.Report/` (49 files) | ~260 KB | 2026-12-13 20:33:37 | PBIR 3-page report definitions + Fluent2 theme | Linked by `EnterprisePulse.pbip` | **ESSENTIAL** | Keep (excluding `.pbi/localSettings.json` on GitHub) |
| `dashboard/pbip/EnterprisePulse.Report/.pbi/localSettings.json` | 2,716 B | 2026-12-13 20:29:22 | Local Power BI Desktop UI state | Local PBI Desktop | **LOCAL ONLY** | Keep locally (excluded by `.gitignore`) |
| `dashboard/pbip/EnterprisePulse.SemanticModel/definition/` (4 `.tmdl` files + `.platform`, `definition.pbism`, `diagramLayout.json`) | ~8.3 KB | 2026-12-13 20:29:22 | TMDL semantic model, 5 measures, 3 display columns | Linked by `definition.pbir` | **ESSENTIAL** | Keep |
| `dashboard/pbip/EnterprisePulse.SemanticModel/.pbi/cache.abf` | 13,512,106 B (12.89 MB) | 2026-12-13 20:29:22 | Embedded 712,651-row VertiPaq cache | Required locally so PBI opens without MySQL re-import | **LOCAL ONLY** | Keep locally (excluded by `.gitignore`) |
| `dashboard/pbip/EnterprisePulse.SemanticModel/.pbi/localSettings.json` & `editorSettings.json` | 474 B / 217 B | 2026-12-13 20:29:22 | Local semantic model editor/UI settings | Local PBI Desktop | **LOCAL ONLY** | Keep locally (`localSettings.json` excluded by `.gitignore`) |
| `dashboard/EnterprisePulse.pbix` | 13,494,468 B (12.87 MB) | 2026-12-11 12:17:04 | Original pre-Phase-10 PBIX | Referenced in Phase 10/11 verification | **LOCAL ONLY** | Keep locally (excluded by `.gitignore`) |
| `dashboard/EnterprisePulse_pre_dashboard_backup_20261211_1140.pbix` | 13,494,204 B (12.87 MB) | 2026-12-11 11:28:05 | Immutable pre-dashboard backup | Referenced in Phase 10/11 verification | **LOCAL ONLY** | Keep locally (excluded by `.gitignore`) |
| `dashboard/pbip/EnterprisePulse.pbix` | 13,494,486 B (12.87 MB) | 2026-12-11 14:11:54 | Redundant `.pbix` from earlier Save As inside `pbip/` | None (PBIP uses `EnterprisePulse.pbip`) | **SAFE TO REMOVE** | **REMOVED (Verified)** — deleted cleanly |

---

## 3. Python Scripts (`scripts/`)

| Relative Path | Size | Last Modified | Purpose | Dependencies | Category | Recommended Action & Reason |
|---|---:|---|---|---|---|---|
| `scripts/inspect_archive.py` | 799 B | 2026-12-10 11:52:36 | Phase 1 ZIP inspection | None | **KEEP FOR DOCUMENTATION** | Keep |
| `scripts/inspect_levels.py` | 9,179 B | 2026-12-10 12:37:14 | Phase 2 16-level inspection | None | **KEEP FOR DOCUMENTATION** | Keep |
| `scripts/assess_record_grain.py` | 19,879 B | 2026-12-10 14:35:57 | Phase 2 grain/key check | None | **KEEP FOR DOCUMENTATION** | Keep |
| `scripts/record_raw_hashes.py` | 1,512 B | 2026-12-11 08:49:00 | Raw file SHA-256 recorder | None | **KEEP FOR DOCUMENTATION** | Keep |
| `scripts/estimate_v1_size.py` | 3,897 B | 2026-12-11 08:52:13 | Lean V1 size estimator | None | **KEEP FOR DOCUMENTATION** | Keep |
| `scripts/build_v1_manifest.py` | 8,966 B | 2026-12-11 08:53:26 | Lean V1 column manifest builder | None | **ESSENTIAL** | Keep |
| `scripts/convert_l02_v1.py` | 9,901 B | 2026-12-11 09:11:16 | Active L02 V1 Parquet converter | Referenced in `README.md` | **ESSENTIAL** | Keep |
| `scripts/convert_v1_to_parquet.py` | 3,144 B | 2026-12-11 08:54:27 | Earlier multi-level (`1,2,9,15`) prototype | Zero active dependencies (`README.md` parenthetical updated) | **SAFE TO REMOVE (Approved)** | **REMOVED (Verified)** — deleted cleanly |
| `scripts/validate_v1_dataset.py` | 2,758 B | 2026-12-11 08:54:37 | V1 Parquet validation | Referenced in `README.md` | **ESSENTIAL** | Keep |
| `scripts/assess_v1_data_quality.py` | 18,964 B | 2026-12-11 09:16:12 | Phase 4 data quality profiler | None | **ESSENTIAL** | Keep |
| `scripts/load_v1_to_mysql.py` | 15,017 B | 2026-12-11 09:44:01 | Phase 6 MySQL staged loader | Referenced in `README.md` | **ESSENTIAL** | Keep |
| `scripts/run_phase8_eda.py` | 16,921 B | 2026-12-11 10:10:29 | Phase 8 EDA & chart generator | Generates `reports/phase8/charts/` | **ESSENTIAL** | Keep |
| `scripts/verify_github_ready.py` | — | — | Not present in `scripts/` (ran from external scratch) | None | N/A | Already absent from project |
| `scripts/__pycache__/*.pyc` (10 files) | 126,184 B (123.2 KB) | 2026-12-10–12-11 | Python bytecode cache | Auto-regenerated by Python | **SAFE TO REMOVE** | **REMOVED (Verified)** — deleted cleanly |

---

## 4. SQL, Data, Reports & Documentation

| Folder / Group | Size | Purpose | Category | Recommended Action & Reason |
|---|---:|---|---|---|
| `sql/01_create_database.sql`, `02_create_tables.sql`, `sql/phase7/01`–`05` (7 files) | ~18.5 KB | MySQL DDL & Phase 7 analysis | **ESSENTIAL** | Keep |
| `reports/phase10/screenshots/` (3 PNGs) | 733.6 KB | Final verified dashboard screenshots | **ESSENTIAL** | Keep (embedded in `README.md`) |
| `reports/phase8/charts/` (7 PNGs) & `reports/phase9/` (3 files) | ~419 KB | Phase 8 EDA charts & Phase 9 reference scripts | **KEEP FOR DOCUMENTATION** | Keep |
| `documentation/` (`optimization/`, `phase2/`–`phase12/`, official PDF/XLSX/DOCX) | ~1.8 MB | Complete project audit trail & codebooks | **KEEP FOR DOCUMENTATION** | Keep |
| `data/raw/` (18 files: 16 CSVs + 2 ZIPs) | 1,978.12 MB (1.93 GB) | Official ASUSE 2025 raw microdata | **LOCAL ONLY** | Keep locally (excluded by `.gitignore`) |
| `data/processed/enterprisepulse/v1/` (3 files) | 3.03 MB | `asuse_l02_v1.parquet`, manifest, report | **LOCAL ONLY** | Keep locally (excluded by `.gitignore`) |

---

## 5. Temporary Phase 10 & Phase 12 Artifacts

- Checked entire workspace for `.tmp`, `.log`, temporary `.dax`, or scratch scripts: **0** found in `C:\Users\DELL\Documents\project\EnterprisePulse` (all temporary build/validation scripts were isolated in the external scratch directory).
