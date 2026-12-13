# ASUSE 2025 Level Structure and Relationship Notes

## What the files represent

The README describes the source as final multiplier-posted unit-level data for
the ASUSE 2025 ESU schedule, divided into 16 level-wise files. The workbook
maps levels 01–16 to survey blocks or block sections. The CSVs in this project
are the corresponding level files; they were inspected here by header only.

The documented block headings and field labels support treating the levels as
different views/sections of the same survey schedule. They do **not** by
themselves establish row-level join cardinality or prove that every record in
one level has a matching record in another.

## Level overview

The field-level inventory is in
[`level_inventory.csv`](./level_inventory.csv). It includes every CSV header,
official layout name, official description, block/item reference, byte
location, level heading, and a cautious summary of the level's apparent
coverage.

| Level | CSV columns | Workbook block/heading | What the documented fields indicate |
|---:|---:|---|---|
| 01 | 21 | Block 1; items 1503 and 1508 of Block 15 | Survey/sample identifiers, status/disposition, informant, date and canvass time. |
| 02 | 60 | Block 2 | Establishment profile and activity, ownership, operating pattern, computer/internet use, registration, exporting and service arrangements. |
| 03 | 34 | Blocks 2.1, 2.2 and 2.3 | Activity-category indicators, accounting/reference-period details, selected-unit and branch information. |
| 04 | 17 | Block 3, sections 3.1–3.14 | Item number, 3-digit product code and value (Rs.); item/section meanings need the official item definitions. |
| 05 | 16 | Block 4 | Item number and value (Rs.); item meanings are not stated in the mapped labels. |
| 06 | 17 | Block 5, sections 5.1–5.14 | Item number, 3-digit product code and value (Rs.); item/section meanings need the official item definitions. |
| 07 | 16 | Block 6 | Item number and value (Rs.); item meanings are not stated in the mapped labels. |
| 08 | 16 | Blocks 7.1 and 7.2 | Item number and value (Rs.); item meanings are not stated in the mapped labels. |
| 09 | 22 | Block 8 | Average worker counts by full/part-time status and sex, including a total. |
| 10 | 16 | Block 9 | Item number and value (Rs.); item meanings are not stated in the mapped labels. |
| 11 | 19 | Block 10 | Owned/hired asset values, net additions to owned assets, and rent payable on hired assets. |
| 12 | 17 | Block 11 | Amount outstanding and interest payable for the reference period. |
| 13 | 16 | Block 11.1 | Item number and amount (Rs.); item meanings are not stated in the mapped labels. |
| 14 | 16 | Block 12 | Item number and value (Rs.); item meanings are not stated in the mapped labels. |
| 15 | 38 | Block 13 | Web/intranet presence, internet commerce and uses, connection types, and employed persons routinely using computers or internet. |
| 16 | 16 | Block 14 | Item number and amount (Rs.); item meanings are not stated in the mapped labels. |

## Fields common to all 16 levels

The actual CSV headers and the Task 2 crosswalk show these 14 fields in every
level. The first 13 are survey or structural identifiers/classifications;
`mlt` is a weight, not an identifier.

| CSV header | Official layout variable | Official description | Structural interpretation |
|---|---|---|---|
| `fsu` | `fsu` | FSU Serial No. | Potential sample-unit identifier component. |
| `sch` | `schedule` | Schedule | Schedule classification/identifier component. |
| `sec` | `sector` | Sector | Official LSU classification: rural = 1, urban = 2; not a confirmed key. |
| `nssreg` | `nss_region` | NSS-Region | Region code; README says its first two digits can be used to derive state code. |
| `dist` | `district` | District | District code/identifier component. |
| `strm` | `stratum` | Stratum | Sampling-stratum component. |
| `sstrm` | `sub_stratum` | Sub-stratum | Sampling sub-stratum component. |
| `subrnd` | `sub_round` | Sub-Round | Survey round component. |
| `sro` | `sub_region` | FOD-Sub-Region | Field-office sub-region component. |
| `segno` | `segment` | Segment no. (1, 2 or 9) | Segment component. |
| `sss` | `SSS_no` | Second-stage-stratum no. | Second-stage-stratum component. |
| `estno` | `est_no` | Sample establishment no. | Potential sampled-establishment identifier component. |
| `level` | `level` | Level | Structural level field; workbook marks it generated. |
| `mlt` | `mult` | MLT | Survey multiplier/weight, not a key. |

These are **potential key components**, not a confirmed primary key. Neither
the workbook nor the inspected DDI declares a unique key. `estno` is explicitly
described as a sample establishment number, but its uniqueness scope is not
specified. `level` distinguishes a level/record type and should not be assumed
to identify an establishment. `MLT` is identified in the README as a weight
and is not a join key.

The README says the first two digits of `NSS-Region` can be used to derive a
state code and points to the workbook's `State Code` sheet for the mapping.
No separate state-name field appears in the shared headers. The DDI does not
provide response-category labels for `Sector`, but Volume II, PDF page 2,
Schedule LSU item 3, defines rural = 1 and urban = 2. This documents the
classification meaning of `sec`; it does not establish key uniqueness or
value consistency across levels. The separate ESU item 212 location code is
not the same documented field, and its values remain unresolved.

## Relationships and join confidence

### Documented

- The README says there are 16 data files for 16 levels of the same ESU
  schedule.
- Workbook headings assign different survey blocks/sections to those levels.
- The same 13 identifier/classification headers and `mlt` appear in every
  level.
- The final source-text field in each level is the multiplier, described by
  the README as 20 bytes; the workbook marks `MLT` as generated and its remark
  as `Multiplier`.

### Not established

- No primary or foreign keys are declared in the inspected workbook/DDI.
- No record values were inspected to test uniqueness or compare identifier
  values between levels.
- No one-to-one or one-to-many relationship is confirmed.
- Item/value levels may contain multiple item rows for a sampled unit, but
  actual row cardinality and the required detail key have not been tested.
- The presence of common headers does not prove that their values are
  consistent across levels or that all levels contain the same sampled units.

### Proposed later tests (not run)

1. In a bounded/chunked check, test candidate establishment keys within each
   level. Start with the shared identifier fields excluding `mlt`; do not
   assume the candidate combination is unique.
2. Verify that the generated `level` value agrees with the file's level.
3. Check whether item/product-code fields are needed to distinguish multiple
   records for one sampled establishment in item/value levels.
4. Compare sampled-unit key sets across levels and report unmatched units;
   investigate them rather than silently dropping records.
5. Compare `mlt` across levels for matched units, without assuming weights
   must be identical.
6. Only after those checks, document valid join keys and observed
   cardinalities.

## Research-variable candidates and limitations

The detailed list is in
[`research_variable_candidates.csv`](./research_variable_candidates.csv).
Important documented candidates include:

- **Digital adoption:** Level 02 items 222 and 223 ask whether computers and
  internet were used in the last 365 days; Volume II, PDF page 19, defines
  yes = 1 and no = 2. Level 15 contains detailed
  web/intranet, internet-commerce, connection, internet-use and worker-use
  items.
- **Industry and business profile:** Level 02 includes NIC 2008 activity
  fields and establishment characteristics; Level 03 contains activity
  indicators and selected-unit/branch items.
- **Employment:** Level 09 contains average worker counts by status and sex.
  Level 15 includes average employed persons routinely using computers and
  internet at work.
- **Geography:** `nssreg`, `dist`, and `sec` are common structural fields.
  Volume II, PDF page 2, defines `sec` as rural = 1 and urban = 2; Level 02
  also has a separate establishment-location question whose code meanings
  remain unverified.
- **Financial/performance candidates:** Levels 04–08 and 10 contain
  item-number/value fields used by the README's item-based annual GVA
  derivation. The formula supplies a documented method, but individual CSV
  rows remain generic until their item codes, values, and reference periods
  are checked. Levels 11–14 and 16 contain assets, liabilities, or generic
  monetary fields; the reviewed GVA formula does not establish those fields
  as GVA components.
- **Survey weights:** `mlt` is present in all levels. The README calls it the
  multiplier/weight calculated under the estimation procedure; no weighted
  estimates were produced.

No single mapped variable is a direct GVA field. However, the README's
**“Formulae for Calculation of Annual GVA in ASUSE 2025”** section provides
official item-based formulas for annual output, annual input, and annual GVA,
including market/non-market and reference-period rules. GVA is therefore
**calculable only after documented derivation (classification B)**, subject
to checking the item-coded rows and values in the actual records. GVA per
worker is not yet established: the Level 09 total is described as an average
number of workers, but period alignment, worker coverage, zero/missing values,
and cross-level linkage remain unverified. The README's separate turnover
method must not be confused with GVA.

## Sources

- Official [ASUSE 2025 catalogue](https://microdata.gov.in/NADA/index.php/catalog/293)
  and its [DDI/XML export](https://microdata.gov.in/NADA/index.php/metadata/export/293/ddi).
- [`NSS_ASUSE_2025_Layout_mult_post.xlsx`](../01_Data_Acquisition/NSS_ASUSE_2025_Layout_mult_post.xlsx),
  worksheets `Data Layout ASUSE 2025`, `layout`, and `State Code`.
- [`README_ASUSE_2025.docx`](../01_Data_Acquisition/README_ASUSE_2025.docx), sections describing
  the ESU data files, annual GVA, annual multiplier, and its list of official
  references.
- [`official_codebook_review.md`](./official_codebook_review.md), official
  Volume I/II review, exact item references, and unresolved source conflicts.
- Task 2's [`variable_mapping.csv`](./variable_mapping.csv) and
  [`variable_mapping_notes.md`](./variable_mapping_notes.md).
