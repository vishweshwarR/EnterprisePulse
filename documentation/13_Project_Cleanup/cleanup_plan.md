# EnterprisePulse – Phase 13 Cleanup Plan

**Date:** 2026-12-13  
**Project Root:** `C:\Users\DELL\Documents\project\EnterprisePulse`  
**Status:** **PENDING USER APPROVAL (NO FILES DELETED)**

---

## 1. Proposed Removals (Safe & Verified)

| # | Target Path | Size | Reason | Impact |
|---|---|---:|---|---|
| 1 | `dashboard\pbip\EnterprisePulse.pbix` | 13,494,486 B (`12.87 MB`) | Redundant `.pbix` binary saved inside `dashboard\pbip\` during the initial `14:11:54` Save As attempt before PBIP export succeeded at `14:32:42`. | Zero impact on `EnterprisePulse.pbip`, `EnterprisePulse.Report/`, `EnterprisePulse.SemanticModel/`, original `dashboard\EnterprisePulse.pbix`, or backup PBIX. |
| 2 | `scripts\__pycache__\` (10 `.pyc` files) | 126,184 B (`0.12 MB`) | Compiled Python 3.14 bytecode cache. | Zero impact; Python regenerates automatically if scripts are run, and `.gitignore` already excludes `__pycache__/`. |

**Total Safe Cleanup Savings:** **13,620,670 bytes (~12.99 MB)**

---

## 2. Optional Item Requiring Your Decision (`NEEDS REVIEW`)

| # | Target Path | Size | Question for Approval |
|---|---|---|---|
| 3 | `scripts\convert_v1_to_parquet.py` | 3,144 B (`0.003 MB`) | Earlier multi-level (`1, 2, 9, 15`) prototype superseded by `scripts\convert_l02_v1.py`. Should we **keep** it as historical documentation (current `README.md` notes it as an earlier prototype) or **remove** it (and remove its mention from `README.md`)? |

---

## 3. Files & Folders That Must Remain Untouched

### Essential Repository Files (Published to GitHub)
- `.gitignore`, `README.md`, `requirements.txt`
- `dashboard\pbip\EnterprisePulse.pbip`, `dashboard\pbip\.gitignore`
- `dashboard\pbip\EnterprisePulse.Report\` (all PBIR `2.0.0` JSONs & `Fluent2-CY26SU11.json`)
- `dashboard\pbip\EnterprisePulse.SemanticModel\definition\` (all TMDL files, 5 original measures, 3 display columns)
- `scripts\*.py` (all active ETL, validation, and EDA scripts)
- `sql\01_create_database.sql`, `sql\02_create_tables.sql`, `sql\phase7\01`–`05_*.sql`
- `reports\phase10\screenshots\` (all 3 final dashboard PNGs)
- `reports\phase8\charts\`, `reports\phase9\`, `documentation\`

### Local-Only Files (Kept Locally, Excluded by `.gitignore`)
- `data\raw\` (~1.93 GB raw ASUSE 2025 ZIPs & CSVs)
- `data\processed\` (`3.03 MB` Parquet & manifest)
- `.venv\` (`375.66 MB` Python virtual environment)
- `dashboard\EnterprisePulse.pbix` (`12.87 MB` original PBIX)
- `dashboard\EnterprisePulse_pre_dashboard_backup_20261211_1140.pbix` (`12.87 MB` immutable backup)
- `dashboard\pbip\EnterprisePulse.SemanticModel\.pbi\cache.abf` (`12.89 MB` embedded model cache) & `localSettings.json`

---

## 4. Verification Plan (Executed Only After Approval)

1. Remove only the approved items (`dashboard\pbip\EnterprisePulse.pbix`, `scripts\__pycache__\`, and optionally `scripts\convert_v1_to_parquet.py`).
2. Verify original `dashboard\EnterprisePulse.pbix`, backup PBIX, `data\`, `sql\`, and PBIP project remain intact.
3. Re-verify `README.md` screenshot & script links, `requirements.txt`, `.gitignore`, and dry-run GitHub exclusion rules.
