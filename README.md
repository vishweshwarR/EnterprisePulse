# EnterprisePulse – Small Business Digital Adoption Intelligence (ASUSE 2025)

**EnterprisePulse** is an end-to-end descriptive analytics and Business Intelligence portfolio project built with **Python**, **MySQL 8**, and **Power BI (PBIP / PBIR / TMDL)** using India's official **Annual Survey of Unincorporated Sector Enterprises (ASUSE) 2025** microdata.

> **Methodological Note:** All percentages reported in this project and dashboard are **unweighted sample-record percentages** (`712,651` Level 02 records), **not** official national population estimates. This is a descriptive observational study; findings do not establish causation.

---

## Research Question

> *"How does digital adoption vary across different characteristics of India's unincorporated businesses?"*

---

## Why ASUSE 2025 & Dataset Scope (L02 V1)

- **Official Survey Source:** ASUSE 2025 covers unincorporated non-agricultural establishments across India's rural and urban sectors.
- **Level Selection:** All 16 raw survey levels (~1.72 GB CSVs) were inspected, and **Level 02 (`asuseL2.csv`)** was selected as the Lean V1 analytical dataset because it captures establishment characteristics, industry (`b2i202a`, `b2i202b`), geography (`sec`, `nssreg`, `dist`), survey design/weight fields (`mlt`), and digital adoption indicators (`b2i222` computer use, `b2i223` internet use).
- **Lean V1 Scope:** `712,651` establishment records and `23` source columns (plus surrogate `source_record_id` in MySQL).

---

## Technology Stack

- **Python 3.14:** `pandas`, `pyarrow`, `mysql-connector-python`, `openpyxl`, `matplotlib`, `numpy`
- **Relational Warehouse:** MySQL 8.0 (`enterprisepulse_v1.asuse_l02_v1`)
- **BI & Semantic Modeling:** Power BI Desktop (`2.160.1233.0`) using **PBIP** (`PBIR` report JSON + `TMDL` semantic model) and **DAX Studio** (`dscmd.exe`)

---

## Project Architecture & Folder Structure

```text
EnterprisePulse/
├── dashboard/
│   └── pbip/
│       ├── EnterprisePulse.pbip              # Power BI Project entry point
│       ├── EnterprisePulse.Report/           # PBIR 2.0.0 3-page report definitions
│       └── EnterprisePulse.SemanticModel/    # TMDL semantic model & DAX measures
├── documentation/                            # Phase 01–13 docs & index (see documentation/README.md)
├── reports/
│   ├── phase8/charts/                        # Python EDA matplotlib charts
│   ├── phase9/                               # Reference DAX & Power Query M scripts
│   └── phase10/screenshots/                  # Verified Power BI dashboard screenshots
├── scripts/                                  # Python inspection, ETL, validation, and EDA
├── sql/                                      # MySQL DDL & Phase 7 analytical queries
├── .gitignore
├── requirements.txt
└── README.md
```

*(Note: `data/raw/` and `data/processed/` are excluded via `.gitignore` and are not redistributed in this repository.)*

---

## Python Processing & Data-Quality Workflow

1. **Archive & Schema Inspection:** `scripts/inspect_archive.py`, `scripts/inspect_levels.py`, `scripts/assess_record_grain.py`, and `scripts/build_v1_manifest.py` map official layout metadata and verify candidate business keys.
2. **Lean V1 Parquet Conversion:** `scripts/convert_l02_v1.py` extracts the 23 selected L02 columns in 25,000-row chunks into `asuse_l02_v1.parquet` while preserving survey codes as strings (keeping leading zeros intact).
3. **Data Quality & Validation:** `scripts/assess_v1_data_quality.py` and `scripts/validate_v1_dataset.py` confirm zero missing values across the 23 V1 fields and validate domain codes (`sec` in `{1,2}`, `b2i222`/`b2i223` in `{1,2}`).
4. **Exploratory Data Analysis:** `scripts/run_phase8_eda.py` produces summary statistics and charts in `reports/phase8/charts/`.

---

## MySQL Schema & ETL Process

- **DDL (`sql/01_create_database.sql`, `sql/02_create_tables.sql`):**
  - Creates database `enterprisepulse_v1` (`utf8mb4`).
  - Defines `asuse_l02_v1` with surrogate `source_record_id`, 13-field `UNIQUE` composite business key (`uq_asuse_l02_candidate_business_key`), `CHECK` constraints, `CHAR(...)` code columns, and composite analytical indexes (`sec`, `nssreg`, `b2i202a`, `b2i222`, `b2i223`).
- **Staged Batch Load (`scripts/load_v1_to_mysql.py`):**
  - Reads credentials safely from the `MYSQL_PASSWORD` environment variable (no passwords stored in code).
  - Loads `asuse_l02_v1.parquet` in 20,000-row batches into a staging table (`asuse_l02_v1_loading`), verifies the `712,651` row count, and atomically populates `asuse_l02_v1`.

---

## Main SQL & EDA Findings (Unweighted Sample)

Validated across `sql/phase7/01`–`05`, Python EDA, and Power BI DAX Studio:

| Metric | Value | Share (Unweighted) |
|---|---:|---:|
| Total Establishments (`Total Records`) | `712,651` | `100.00%` |
| Computer Users (`b2i222 = "1"`) | `52,286` | `7.34%` |
| Internet Users (`b2i223 = "1"`) | `321,632` | `45.13%` |
| Rural Computer Adoption (`sec = "1"`) | `18,292 / 299,241` | `6.11%` |
| Urban Computer Adoption (`sec = "2"`) | `33,994 / 413,410` | `8.22%` |
| Rural Internet Adoption (`sec = "1"`) | `122,407 / 299,241` | `40.91%` |
| Urban Internet Adoption (`sec = "2"`) | `199,225 / 413,410` | `48.19%` |

- Within the Top 15 industries by establishment count (`b2i202a`), code `85` recorded `27.56%` computer adoption (`27,630` records) and code `86` recorded `67.54%` internet adoption (`16,474` records).
- Within the Top 15 NSS regions by establishment count (`nssreg`), code `241` recorded `15.97%` computer adoption and code `061` recorded `73.69%` internet adoption.

---

## Power BI Dashboard (`dashboard/pbip/EnterprisePulse.pbip`)

1. **Page 1 – Digital Adoption Overview:** Header navigation, `Sector Label` / `b2i202a` / `nssreg` slicers, 4 KPI cards (`Total Records`, `Computer Adoption %`, `Internet Adoption %`, `Computer Users`), Computer & Internet usage distribution charts (`Yes`/`No`), and methodology footer.
2. **Page 2 – Rural vs Urban:** Clustered column comparison of Computer Adoption % (`8.22%` Urban vs `6.11%` Rural) and Internet Adoption % (`48.19%` Urban vs `40.91%` Rural), plus a summary table.
3. **Page 3 – Industry and Regional Analysis:** Four Top-15-by-`[Total Records]` bar charts for `b2i202a` and `nssreg`, paired with full-code detail tables and slicers (codes displayed verbatim without unverified names).

### Dashboard Screenshots

![Page 1 – Digital Adoption Overview](reports/phase10/screenshots/page1_digital_adoption_overview.png)

![Page 2 – Rural vs Urban](reports/phase10/screenshots/page2_rural_vs_urban.png)

![Page 3 – Industry and Regional Analysis](reports/phase10/screenshots/page3_industry_and_regional.png)

---

## Reproduction Instructions

1. **Environment Setup**
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```
2. **Data Placement**
   - Obtain the official ASUSE 2025 CSV distribution and place `asuseL2.csv` under `data/raw/CSV_ASUSE2025/CSV_ASUSE2025/`.
3. **Run ETL & Validation**
   ```powershell
   python scripts/convert_l02_v1.py
   python scripts/validate_v1_dataset.py
   $env:MYSQL_PASSWORD = "<your-mysql-password>"
   python scripts/load_v1_to_mysql.py
   ```
   *(Run `sql/01_create_database.sql` and `sql/02_create_tables.sql` in MySQL 8 before loading if the database does not yet exist.)*
4. **Open Power BI Project**
   - Open `dashboard/pbip/EnterprisePulse.pbip` in Power BI Desktop (`2.160+`), configure local MySQL credentials if refreshing, and refresh visuals.

---

## Important Limitations

- **Unweighted Sample Percentages:** Reported percentages reflect the `712,651` loaded L02 records only and are not official national estimates (official survey estimation requires full variance/ratio methodology beyond `mlt` alone).
- **Observational / Non-Causal:** Differences across sectors, industries, and regions are descriptive associations and do not imply that computer or internet adoption causes business performance differences.
- **Verbatim Survey Codes:** `b2i202a` (NIC 2-digit) and `nssreg` (NSS region) are shown as official codes because external descriptive lookup tables were not locally verified.
- **Raw Data Excluded:** Official ASUSE 2025 microdata is excluded from this repository via `.gitignore`.
