# EnterprisePulse – Documentation Renaming and Organization Proposal

**Date:** 2026-12-13  
**Project Root:** `C:\Users\DELL\Documents\project\EnterprisePulse`  
**Status:** **PROPOSAL ONLY – AWAITING USER APPROVAL (NO FILES MOVED OR MODIFIED)**

---

## 1. Current `documentation/` Folder Tree (`48` files)

```text
documentation/
├── ASUSE_2025_Estimation_Procedure.pdf
├── NSS_ASUSE_2025_Layout_mult_post.xlsx
├── README_ASUSE_2025.docx
├── optimization/
│   ├── column_selection_manifest.csv
│   ├── optimization_plan.md
│   ├── processing_estimate.md
│   └── v1/
│       ├── lean_column_manifest.csv
│       ├── raw_source_hashes.csv
│       ├── v1_data_dictionary.csv
│       ├── v1_optimization_report.md
│       ├── v1_size_estimate.md
│       └── v1_validation_report.md
├── phase2/ (13 files)
├── phase4/ (6 files)
├── phase5/ (3 files)
├── phase6/ (2 files)
├── phase7/ (1 file)
├── phase8/ (1 file)
├── phase9/ (3 files)
├── phase10/ (2 files)
├── phase11/ (1 file)
├── phase12/ (1 file)
└── phase13/ (3 existing files + this proposal)
```

---

## 2. Proposed Professional Folder Tree

*(Note: No separate `00_Project_Overview/` folder is fabricated because no Phase 0 documentation exists; instead, a concise `documentation/README.md` index is added at the root of `documentation/` explaining the phase numbering and folder contents.)*

```text
documentation/
├── README.md                              # New index explaining phases 01–13
├── 01_Data_Acquisition/                   # Official ASUSE 2025 source docs
├── 02_Data_Understanding/                 # Former phase2/ (13 files)
├── 03_Data_Processing/                    # Former optimization/ + v1/ (9 files)
├── 04_Data_Quality/                       # Former phase4/ (6 files)
├── 05_Database_Design/                    # Former phase5/ (3 files)
├── 06_ETL_Pipeline/                       # Former phase6/ (2 files)
├── 07_SQL_Analysis/                       # Former phase7/ (1 file)
├── 08_Exploratory_Data_Analysis/          # Former phase8/ (1 file)
├── 09_PowerBI_Data_Model/                 # Former phase9/ (3 files)
├── 10_PowerBI_Dashboard/                  # Former phase10/ (2 files)
├── 11_Final_Project_Audit/                # Former phase11/ (1 file)
├── 12_GitHub_Readiness/                   # Former phase12/ (1 file)
└── 13_Project_Cleanup/                    # Former phase13/ (4 files)
```

---

## 3. Complete File Mapping (All `48` Existing Files + New Index)

| Current Path (`documentation/...`) | Proposed Destination (`documentation/...`) | Action |
|---|---|---|
| *(new)* | `README.md` | Create documentation index |
| `ASUSE_2025_Estimation_Procedure.pdf` | `01_Data_Acquisition/ASUSE_2025_Estimation_Procedure.pdf` | Move (retain official name) |
| `NSS_ASUSE_2025_Layout_mult_post.xlsx` | `01_Data_Acquisition/NSS_ASUSE_2025_Layout_mult_post.xlsx` | Move (retain official name) |
| `README_ASUSE_2025.docx` | `01_Data_Acquisition/README_ASUSE_2025.docx` | Move (retain official name) |
| `phase2/header_reconciliation.csv` | `02_Data_Understanding/header_reconciliation.csv` | Move |
| `phase2/level_inventory.csv` | `02_Data_Understanding/level_inventory.csv` | Move |
| `phase2/level_relationship_notes.md` | `02_Data_Understanding/level_relationship_notes.md` | Move |
| `phase2/level_variable_inventory.csv` | `02_Data_Understanding/level_variable_inventory.csv` | Move |
| `phase2/official_codebook_review.md` | `02_Data_Understanding/official_codebook_review.md` | Move |
| `phase2/research_feasibility_matrix.csv` | `02_Data_Understanding/research_feasibility_matrix.csv` | Move |
| `phase2/research_variable_candidates.csv` | `02_Data_Understanding/research_variable_candidates.csv` | Move |
| `phase2/task2_completion_report.md` | `02_Data_Understanding/task2_completion_report.md` | Move |
| `phase2/task3_5_feasibility_report.md` | `02_Data_Understanding/task3_5_feasibility_report.md` | Move |
| `phase2/task3_completion_report.md` | `02_Data_Understanding/task3_completion_report.md` | Move |
| `phase2/unresolved_mapping_questions.md` | `02_Data_Understanding/unresolved_mapping_questions.md` | Move |
| `phase2/variable_mapping.csv` | `02_Data_Understanding/variable_mapping.csv` | Move |
| `phase2/variable_mapping_notes.md` | `02_Data_Understanding/variable_mapping_notes.md` | Move |
| `optimization/column_selection_manifest.csv` | `03_Data_Processing/column_selection_manifest.csv` | Move |
| `optimization/optimization_plan.md` | `03_Data_Processing/optimization_plan.md` | Move |
| `optimization/processing_estimate.md` | `03_Data_Processing/processing_estimate.md` | Move |
| `optimization/v1/lean_column_manifest.csv` | `03_Data_Processing/v1/lean_column_manifest.csv` | Move |
| `optimization/v1/raw_source_hashes.csv` | `03_Data_Processing/v1/raw_source_hashes.csv` | Move |
| `optimization/v1/v1_data_dictionary.csv` | `03_Data_Processing/v1/v1_data_dictionary.csv` | Move |
| `optimization/v1/v1_optimization_report.md` | `03_Data_Processing/v1/v1_optimization_report.md` | Move |
| `optimization/v1/v1_size_estimate.md` | `03_Data_Processing/v1/v1_size_estimate.md` | Move |
| `optimization/v1/v1_validation_report.md` | `03_Data_Processing/v1/v1_validation_report.md` | Move |
| `phase4/code_validation.csv` | `04_Data_Quality/code_validation.csv` | Move |
| `phase4/data_quality_profile.csv` | `04_Data_Quality/data_quality_profile.csv` | Move |
| `phase4/duplicate_analysis.csv` | `04_Data_Quality/duplicate_analysis.csv` | Move |
| `phase4/missing_value_profile.csv` | `04_Data_Quality/missing_value_profile.csv` | Move |
| `phase4/numeric_validation.csv` | `04_Data_Quality/numeric_validation.csv` | Move |
| `phase4/phase4_completion_report.md` | `04_Data_Quality/phase4_completion_report.md` | Move |
| `phase5/column_data_type_mapping.csv` | `05_Database_Design/column_data_type_mapping.csv` | Move |
| `phase5/schema_decisions.md` | `05_Database_Design/schema_decisions.md` | Move |
| `phase5/warehouse_design.md` | `05_Database_Design/warehouse_design.md` | Move |
| `phase6/etl_completion_report.md` | `06_ETL_Pipeline/etl_completion_report.md` | Move |
| `phase6/etl_design.md` | `06_ETL_Pipeline/etl_design.md` | Move |
| `phase7/sql_analysis_plan.md` | `07_SQL_Analysis/sql_analysis_plan.md` | Move |
| `phase8/eda_completion_report.md` | `08_Exploratory_Data_Analysis/eda_completion_report.md` | Move |
| `phase9/data_model_notes.md` | `09_PowerBI_Data_Model/data_model_notes.md` | Move |
| `phase9/phase9_completion_report.md` | `09_PowerBI_Data_Model/powerbi_model_setup_report.md` | Move & Rename |
| `phase9/powerbi_dashboard_plan.md` | `09_PowerBI_Data_Model/powerbi_dashboard_plan.md` | Move |
| `phase10/dashboard_completion_report.md` | `10_PowerBI_Dashboard/dashboard_implementation_report.md` | Move & Rename |
| `phase10/pbip_verification_report.md` | `10_PowerBI_Dashboard/pbip_verification_report.md` | Move |
| `phase11/final_project_audit.md` | `11_Final_Project_Audit/final_technical_audit.md` | Move & Rename |
| `phase12/github_readiness_report.md` | `12_GitHub_Readiness/github_readiness_verification.md` | Move & Rename |
| `phase13/cleanup_inventory.md` | `13_Project_Cleanup/cleanup_inventory.md` | Move |
| `phase13/cleanup_plan.md` | `13_Project_Cleanup/cleanup_plan.md` | Move |
| `phase13/cleanup_completion_report.md` | `13_Project_Cleanup/cleanup_completion_report.md` | Move |
| `phase13/documentation_renaming_proposal.md` | `13_Project_Cleanup/documentation_renaming_proposal.md` | Move |

---

## 4. Files Proposed for Renaming (`4` files)

| Existing Filename | Proposed Filename | Reason |
|---|---|---|
| `phase9/phase9_completion_report.md` | `09_PowerBI_Data_Model/powerbi_model_setup_report.md` | Replaces generic `phase9_` prefix with descriptive topic name |
| `phase10/dashboard_completion_report.md` | `10_PowerBI_Dashboard/dashboard_implementation_report.md` | Matches standard naming table and clarifies implementation scope |
| `phase11/final_project_audit.md` | `11_Final_Project_Audit/final_technical_audit.md` | Clarifies technical audit scope |
| `phase12/github_readiness_report.md` | `12_GitHub_Readiness/github_readiness_verification.md` | Clarifies verification nature |

---

## 5. Files Retaining Current Names (`44` files)

- All `13` files in `phase2/`, `9` files in `optimization/`, `6` files in `phase4/` (keeping `phase4_completion_report.md` because `scripts/assess_v1_data_quality.py` writes that exact filename), `3` files in `phase5/`, `2` files in `phase6/`, `1` file in `phase7/`, `1` file in `phase8/`, `2` files in `phase9/`, `1` file in `phase10/` (`pbip_verification_report.md`), `3` existing files in `phase13/`, and the `3` official ASUSE 2025 source documents (`ASUSE_2025_Estimation_Procedure.pdf`, `NSS_ASUSE_2025_Layout_mult_post.xlsx`, `README_ASUSE_2025.docx`) are already professional and accurate.

---

## 6. Broken-Link & Dependency Risks (CRITICAL)

### Python Script Path Constants (`10` scripts)
The following `10` scripts construct `Path` constants pointing to `documentation/phase2`, `documentation/optimization`, `documentation/phase4`, `documentation/phase6`, and `documentation/phase8`:

1. `scripts/assess_record_grain.py` (`"documentation" / "phase2"`)
2. `scripts/inspect_levels.py` (`"documentation" / "phase2"`)
3. `scripts/build_v1_manifest.py` (`"documentation" / "phase2"`, `"documentation" / "optimization" / "v1"`)
4. `scripts/convert_l02_v1.py` (`"documentation" / "phase2"`, `"documentation" / "optimization" / "v1"`)
5. `scripts/estimate_v1_size.py` (`"documentation" / "optimization"`)
6. `scripts/record_raw_hashes.py` (`"documentation" / "optimization" / "v1"`)
7. `scripts/validate_v1_dataset.py` (`"documentation" / "optimization" / "v1"`)
8. `scripts/assess_v1_data_quality.py` (`"documentation" / "phase4"`)
9. `scripts/load_v1_to_mysql.py` (`"documentation" / "phase6"`)
10. `scripts/run_phase8_eda.py` (`"documentation" / "phase8"`)

**Mitigation:** After moving those folders, update **only** the folder path string constants in those 10 scripts (preserving 100% of Python logic) and syntax-check all 10 scripts (`python -m py_compile`).

### Other References
- **SQL scripts (`sql/`)**: `0` references to `documentation/` paths.
- **Root `README.md`**: References `documentation/` generally (`line 40`) — update description to reflect `01_Data_Acquisition/`–`13_Project_Cleanup/` and `documentation/README.md`.
- **Internal Markdown cross-references (`50` lines)**: Update internal `documentation/phase...` and `documentation/optimization/...` paths in Markdown reports so no broken doc links remain.
- **Power BI PBIP & screenshots**: `0` references to `documentation/` paths; completely unaffected.

---

## 7. Exact Migration Sequence (After Approval)

1. Create target directories `01_Data_Acquisition/` through `13_Project_Cleanup/` (including `03_Data_Processing/v1/`).
2. Move all `48` files to their approved destinations and apply the `4` approved filename renames; remove the empty legacy `phase*` and `optimization/` directories.
3. Create `documentation/README.md` indexing phases `01`–`13`.
4. Update the `10` Python script path constants (`documentation/phase*` / `optimization` → `02_Data_Understanding` / `03_Data_Processing` / `04_Data_Quality` / `06_ETL_Pipeline` / `08_Exploratory_Data_Analysis`) without changing any logic, and verify with `python -m py_compile`.
5. Update affected Markdown cross-references and root `README.md`.
6. Re-run link & GitHub exclusion verification to confirm `0` broken links and `0` regressions.
