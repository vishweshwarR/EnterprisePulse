# ASUSE 2025 CSV Variable Mapping Notes

## Result

The 16 CSV files contain 357 columns in total. The crosswalk in
[`variable_mapping.csv`](./variable_mapping.csv) records a proposed correspondence
between each observed CSV header and the official variable in the workbook's
`layout` worksheet.

| Mapping status | Count | Meaning |
|---|---:|---|
| `OFFICIALLY_VERIFIED` | 32 | The CSV header is identical to the official layout variable name. |
| `STRONGLY_SUPPORTED` | 325 | Official catalogue and workbook evidence support the correspondence, but no direct alias crosswalk states that the two names are equivalent. |
| `UNVERIFIED` | 0 | No candidate mapping was left without supporting evidence. |
| `UNRESOLVED` | 0 | No individual CSV-to-layout correspondence remained unresolved. |

These counts concern the CSV-header-to-workbook-variable correspondence. The
official catalogue DDI directly documents the CSV variable names and labels for
all 357 columns; that does not by itself document how the converter relates
those names to the separate `layout` worksheet's variable names.

## Why the names differ

The observed naming forms differ: for example, CSV/DDI `sch` corresponds to
workbook `schedule`, and CSV/DDI `b2i234` corresponds to workbook `item_234`.
The README says the supplied executable converts TXT files to CSV and points
users to the layout workbook. It does not explain why the names differ or give
rules for transforming one naming form into the other. Therefore, the observed
difference is verified, but its cause and the converter's naming convention
are not.

## How the crosswalk was built

The CSV files were read only for their headers. For every level, those headers
and their order were checked against the official catalogue DDI. Each DDI
label was then matched to the corresponding description in the workbook's
`Data Layout ASUSE 2025` sheet, using the level and the workbook's block/item
reference. The variable name and field length were taken from the workbook's
`layout` sheet. Field lengths were checked against the matching `Data Layout`
fields. This supplies more evidence than an order-only pairing.

Column position alone is not proof of meaning: two fields can occupy adjacent
positions while representing different questions, and labels can repeat.
Accordingly, the checks also used the DDI label, level, field length, and
block/item reference. The five repeated Level 02 labels were resolved using
their documented item references, 234 through 238.

Examples from the crosswalk:

- Level 01: CSV `sch` → layout `schedule`, description `Schedule`, block 1,
  item 2 (`STRONGLY_SUPPORTED`).
- Level 02: CSV `b2i234` → layout `item_234`, item reference 234
  (`STRONGLY_SUPPORTED`).
- Level 10: CSV `b8c3` → layout `value_10`, description `Value (Rs.)`,
  Block 9, column 3 (`STRONGLY_SUPPORTED`).
- A direct-name case is `fsu` → `fsu` (`OFFICIALLY_VERIFIED`).

## Evidence examined

1. **Official catalogue DDI/XML export**
   - Source: [ASUSE 2025 catalogue](https://microdata.gov.in/NADA/index.php/catalog/293)
     and its [DDI/XML export](https://microdata.gov.in/NADA/index.php/metadata/export/293/ddi).
   - The export contains variable names, file IDs (`F1` through `F16`), labels,
     and catalogue widths.
   - For each level, its ordered variable-name list exactly matches the actual
     CSV header names and order: 357 of 357 columns.
2. **Official layout workbook**
   - Source: [`NSS_ASUSE_2025_Layout_mult_post.xlsx`](../01_Data_Acquisition/NSS_ASUSE_2025_Layout_mult_post.xlsx).
   - The `Data Layout ASUSE 2025` worksheet provides descriptions, block/item
     references, field lengths, and byte positions.
   - The `layout` worksheet provides level, variable name, and field length.
   - Within each of the 16 levels, the field-length sequence in `layout`
     matches the sequence in `Data Layout ASUSE 2025`; the DDI label for each
     CSV column also matches that field's description (case and punctuation
     normalized): 357 of 357 columns.
3. **README and converter archive**
   - [`README_ASUSE_2025.docx`](../01_Data_Acquisition/README_ASUSE_2025.docx) and the existing
     converter ZIP were checked for naming or alias instructions.
   - No direct CSV-header-to-`layout`-variable crosswalk or naming rule was
     found. The ZIP contains the converter executable but no separate
     crosswalk or converter documentation. The executable was not run.

## How statuses were assigned

- `OFFICIALLY_VERIFIED`: the actual CSV header is exactly the same string as
  the official `layout` variable name. The catalogue DDI independently
  confirms the header's file and label.
- `STRONGLY_SUPPORTED`: the DDI identifies the observed CSV header and label
  in the correct level; that label matches the corresponding `Data Layout`
  description; and the official `layout` field length matches the `Data
  Layout` field length. The repeated field sequence provides corroboration,
  but is not used as the sole proof.
- `UNVERIFIED` and `UNRESOLVED`: neither was needed for an individual mapping
  after applying these checks. The converter's general naming rule remains
  undocumented; see
  [`unresolved_mapping_questions.md`](./unresolved_mapping_questions.md).

## Cases requiring care

- Five Level 02 fields share the DDI label
  `If 'yes' in item 227, Additional registration/ licenses`. They were
  distinguished using the DDI variable's
  documented item number and the corresponding official item references
  234–238, not by label or column position alone.
- In Level 10, CSV/DDI header `b8c3` is labeled `Value (Rs.)`. The workbook
  identifies the corresponding field as Block 9, column 3, with layout variable
  `value_10`. This mapping is `STRONGLY_SUPPORTED`; the DDI documents the
  unusual header and label, but does not explain the `b8c3` naming rule.

## Reconciliation report

[`header_reconciliation.csv`](./header_reconciliation.csv) retains its original
name-comparison columns and adds the evidence-based status, DDI description,
and concise evidence summary. The original positional comparison is preserved;
the new fields record the later evidence assessment.

## Scope and limitations

This is a metadata crosswalk only. No raw survey records were read for this
mapping, converted, changed, or merged. No value codes or variable meanings
were inferred from abbreviations. The crosswalk is suitable for referring to
CSV fields using official labels and for continuing metadata review, while
`STRONGLY_SUPPORTED` mappings should not be described as a converter-certified
alias rule.
