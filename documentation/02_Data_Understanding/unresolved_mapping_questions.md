# Remaining Variable-Mapping Questions

## Individual mapping rows

No individual CSV-header-to-official-layout-variable pair remains
`UNRESOLVED`: all 357 pairs have evidence recorded in
[`variable_mapping.csv`](./variable_mapping.csv). The current status counts are
32 `OFFICIALLY_VERIFIED`, 325 `STRONGLY_SUPPORTED`, and 0 `UNVERIFIED` or
`UNRESOLVED`.

## Official crosswalk or converter naming rule

**Status: UNVERIFIED**

The official catalogue's DDI/XML export documents the CSV names, file IDs, and
labels. The workbook separately documents layout variable names, descriptions,
field lengths, and byte positions. Those sources align across all levels, but
the inspected README and converter ZIP do not explicitly state that each
catalogue DDI name is an alias for the corresponding `layout` worksheet
variable, nor do they specify the converter's naming transformation.

The README does document the procedure at a high level: it says to use the
provided executable to convert TXT files to CSV and refers users to the layout
workbook. It does not give abbreviation rules, a CSV-header crosswalk, or a
technical description of how column names are generated. The ZIP contains
only `txt2csv_asuse_2025.exe` (102,436,313 bytes); no separate instructions or
crosswalk were present. The executable was not run.

The official DDI independently confirms the names and labels used for the CSV
files, but it does not independently describe the converter's naming
convention. Thus, the 325 field correspondences remain
`STRONGLY_SUPPORTED`, not converter-certified.

To upgrade the 325 `STRONGLY_SUPPORTED` rows to direct official verification,
the needed evidence is an official variable-name crosswalk or converter
documentation/source that explicitly maps the workbook's `layout.var_name`
values to the CSV/DDI variable names. No further copy of the already-held
README, workbook, or converter ZIP is needed.

The Level 10 field is a useful example of why that distinction matters:
catalogue DDI variable `b8c3` is labeled `Value (Rs.)` for F10, while the
workbook describes Block 9, column 3, as `Value (Rs.)` and names the layout
variable `value_10`. The correspondence is strongly supported by the official
metadata, but the inspected sources do not explain why the CSV name begins
with `b8`.

## Can work proceed?

The official catalogue DDI and layout workbook are sufficient to identify the
CSV headers and their documented descriptions, block/item references, field
lengths, and byte positions. They are not sufficient to claim that the
converter's general aliasing rule is directly documented. Keep that
qualification visible when using the crosswalk. No converter execution or raw
data transformation is authorized or required for this metadata task.
