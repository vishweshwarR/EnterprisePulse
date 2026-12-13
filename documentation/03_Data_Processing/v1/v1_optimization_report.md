# EnterprisePulse Lean Dataset V1 Optimization Report

## Planning status

This report is a planning-stage output. No V1 Parquet files were created,
no source CSV was modified, no GVA was calculated, no joins were performed,
and no MySQL or dashboard work was started.

## Included source levels

The V1 working-extract candidate levels are:

| Level | Source file | Selected fields | Purpose |
|---:|---|---:|---|
| 01 | asuseL1.csv | 14 | Survey geography, candidate linkage, FSU/stratum design, and MLT |
| 02 | asuseL2.csv | 29 | Industry, establishment characteristics, rural/urban geography, and core computer/internet use |
| 09 | asuseL9.csv | 22 | Documented worker categories and candidate total-workforce field |
| 15 | asuseL15.csv | 20 | Minimal directly documented ICT indicators and routinely computer/internet workforce counts |

No output should be created for Levels 03–08 or 10–14 and 16 in V1. Those
levels are DEFERRED_V2 or EXCLUDED because they have no established minimum
V1 role, or because financial and other advanced variables require later
validation.

## Core V1 findings

The manifest contains all 357 original inventory fields and assigns every
field a retention decision:

- CORE: 88
- SUPPORTING: 165
- DEFERRED_V2: 73
- EXCLUDED: 31

The 85-field V1 output projection includes only the 14, 29, 22, and 20
CORE/SUPPORTING fields from Levels 01, 02, 09, and 15 respectively.

## Research questions

V1 should answer or support:

- computer-use prevalence and distribution;
- internet-use prevalence and distribution;
- digital adoption by major industry;
- digital adoption by state through NSS-region derivation;
- rural versus urban digital adoption;
- digital adoption by selected establishment characteristics;
- workforce-size description using the documented fields.

Financial performance and GVA per worker are not in V1.

## Variable evidence

Key evidence sources:

- `documentation/02_Data_Understanding/level_inventory.csv`
- `documentation/02_Data_Understanding/research_variable_candidates.csv`
- `documentation/02_Data_Understanding/variable_mapping.csv`
- `documentation/02_Data_Understanding/header_reconciliation.csv`
- `documentation/02_Data_Understanding/level_relationship_notes.md`
- `documentation/02_Data_Understanding/task3_completion_report.md`
- `documentation/02_Data_Understanding/task3_5_feasibility_report.md`
- `documentation/02_Data_Understanding/official_codebook_review.md`
- `documentation/03_Data_Processing/column_selection_manifest.csv`

No cross-level record-grain or relationship report was found in:

- `documentation/02_Data_Understanding/record_grain_assessment.csv`
- `documentation/02_Data_Understanding/key_uniqueness_results.csv`

Therefore, all candidate relationship fields are retained but no primary key
or cross-level join is declared.

## Workforce limitation

Level 09 item 789 is retained as a candidate total-worker field, but the
official manuals conflict on whether it totals items 781–785 or 781–786.
The V1 data must not present b8c9 as a validated GVA denominator.

## Financial deferral

Levels 04–08 and 10 are DEFERRED_V2 because:

- annual GVA is derived rather than direct;
- Volume I's prose conflicts with Volume II and the README on subtraction
  direction;
- item 939, item codes, reference periods, missingness, and linkage remain
  unvalidated;
- GVA and GVA per worker are outside V1.

## Size target

The 100–200 MB target is not confirmed. The representative-chunk proxy does
not establish Parquet/Zstandard file size. An exact measurement requires
PyArrow and an approved smoke test/full conversion.

PyArrow is absent from the existing virtual environment. The exact
installation command is:

```powershell
.\.venv\Scripts\python.exe -m pip install pyarrow
```

No package was installed during planning.

## Raw-data protection

Read-only source hashes are recorded in:

- `documentation/03_Data_Processing/v1/raw_source_hashes.csv`

The original files remain outside `data/processed/`. No source filename,
size, content, or hash was modified by this planning task.

## Stop point

Planning is complete. Full conversion is not authorized.

After explicit approval, the next commands should be:

1. Install PyArrow:
   `.\.venv\Scripts\python.exe -m pip install pyarrow`
2. Verify installation:
   `.\.venv\Scripts\python.exe -c "import pyarrow; print(pyarrow.__version__)"`
3. Run the approved converter and validator before any MySQL or dashboard work.
