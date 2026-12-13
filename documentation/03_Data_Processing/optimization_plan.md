# EnterprisePulse Research Extract Optimization Plan

## Purpose

This plan defines a smaller working extract for the ASUSE 2025 research
questions. It does not modify or convert the raw source files.

The recommended extract is a **planning boundary**, not an analytical dataset:
GVA is not calculated, levels are not joined, and no MySQL or dashboard work
is authorized.

## Source status

- Raw CSV root: `C:\Users\DELL\Documents\project\EnterprisePulse\data\raw\CSV_ASUSE2025\CSV_ASUSE2025`
- 16 source files: `asuseL1.csv` through `asuseL16.csv`
- Combined source size: 1,798,835,590 bytes (approximately 1.7 GB)
- Original raw ZIP and CSV files remain unchanged.
- Phase 2 inventory: 357 mapped fields across 16 levels.
- Task 4 Step 2 reports were not found in the project:
  - `C:\Users\DELL\Documents\project\EnterprisePulse\documentation\02_Data_Understanding\record_grain_assessment.csv`
  - `C:\Users\DELL\Documents\project\EnterprisePulse\documentation\02_Data_Understanding\key_uniqueness_results.csv`
- No Phase 3 report directory or Phase 3 completion report was found.
- No Phase 4 report directory was found.

## Minimum research scope

The working extract should support these areas:

1. Computer use and internet use: Level 02 items 222 and 223.
2. Establishment characteristics: selected Level 02 activity, ownership,
   establishment-type, operation, audited-books, and registration fields.
3. Industry and geography: NIC major/minor activity, rural/urban `sec`,
   NSS-region/state derivation, district, and survey geography.
4. Workforce: Level 09 total and component worker counts, plus the documented
   total-worker candidate. The item 789 781–785/781–786 discrepancy remains
   unresolved.
5. Financial performance: Level 04–08 item/value fields and Level 10
   item/value fields may be retained for future item-code validation. GVA
   remains blocked by the Volume I/GVA subtraction inconsistency and
   record-level validation gaps.
6. Survey methodology: candidate identifiers, strata, sub-strata,
   sub-round, segment, SSS, establishment number, `level`, and `mlt`.

## Column classification rules

The complete 357-row manifest is:
`C:\Users\DELL\Documents\project\EnterprisePulse\documentation\03_Data_Processing\column_selection_manifest.csv`

Classification meanings:

- **Required**: minimum direct research or mandatory linkage/weight field.
- **Supporting**: useful characteristic, item-detail, geography, design,
  or validation field that may be needed after relationships are tested.
- **Optional**: present for completeness but not required for the minimum
  research questions.
- **Exclude**: no evidence-based minimum-research role in the working extract.

The manifest contains:

- 102 Required fields
- 206 Supporting fields
- 7 Optional fields
- 42 Exclude fields

## Fields retained in all levels

Because cross-level relationships are not yet validated, every level retains
the candidate linkage and survey-design fields:

- `fsu`
- `sch`
- `sec`
- `nssreg`
- `dist`
- `strm`
- `sstrm`
- `subrnd`
- `sro`
- `segno`
- `sss`
- `estno`
- `level`
- `mlt`

`mlt` is retained as a multiplier only. It is never treated as an identifier.
No natural or primary key is declared by this plan.

## Level-specific recommendations

| Levels | Working-extract recommendation |
|---|---|
| L01 | Retain the 14 shared fields plus survey disposition/status where useful. Dates, informant, and canvass time are Optional or Exclude. |
| L02 | Core level. Retain major/minor NIC activity, mixed activity, establishment characteristics, the annual operation fields, rural/urban geography, and items 222/223. Exclude registration subfields and other fields whose meanings are not needed or remain unverified. |
| L03 | Retain reference-period fields 265–267 and the selected-unit/branch fields. Most Block 2.1 activity indicators are Supporting. |
| L04–L08 | Retain item-number/value fields, with product codes Supporting, for future item-code validation. Preserve all rows. Do not calculate GVA. |
| L09 | Retain b8c2–b8c9. b8c9 is Required only as a candidate denominator, not as a validated workforce total. |
| L10 | Retain item-number and emoluments/value fields for possible item 939 validation. GVA remains blocked. |
| L11–L14, L16 | These levels contain assets, liabilities, inventories, or net-surplus fields with no sufficiently established role in the selected minimum analysis. Retain only the 14 shared linkage/design fields. Their level-specific fields are marked Exclude. |
| L15 | Retain Block 13 digital indicators and items 1325/1326 with their different reference periods. Survey-participation fields 1323/1324 are Optional. |

## Financial boundary

Levels 04–08 and 10 are not excluded wholesale because their item/value fields
may be required for official GVA reconstruction. However:

- No GVA formula is applied in the extract.
- The Volume I subtraction wording remains inconsistent with Volume II and
  the README.
- Item 939, item 789, reference-period, value, missingness, and linkage
  validation remain incomplete.
- Exclusion from the working extract does not mean that a source field is
  invalid; it only means that no evidence-supported minimum-research role is
  established in the current optimization.

## Estimated conversion method

The user has approved a planning task only. The approved future step should:

1. Read `column_selection_manifest.csv`.
2. Perform one chunked read and one write pass per CSV.
3. Preserve every source row in each selected level.
4. Select only manifest fields marked Required, Supporting, or Optional.
5. Preserve source codes as strings.
6. Write one compressed Parquet file per level, or one partitioned dataset if
   cross-level relationships are later validated.
7. Do not join levels, calculate GVA, or apply `mlt`.

Parquet is recommended for the working extract because it reduces storage and
allows column projection. PyArrow is not available in the current virtual
environment, so it must be installed and tested before an approved conversion.
No package installation or conversion is performed by this task.

## Safety boundaries

- Raw CSV files are read-only.
- No random sampling.
- No row filtering unless explicitly approved for a later validation step.
- No raw respondent identifiers are printed.
- No raw CSV file is renamed, deleted, overwritten, or modified.
- No full-file conversion is started in this task.

