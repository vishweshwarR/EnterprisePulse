# EnterprisePulse Working-Extract Processing Estimate

## Source workload

The source CSV root is
`C:\Users\DELL\Documents\project\EnterprisePulse\data\raw\CSV_ASUSE2025\CSV_ASUSE2025`.

The 16 files contain no random sample; a future approved extract must preserve
all rows in every selected level.

| Level | Source file | Source bytes |
|---:|---|---:|
| 01 | asuseL1.csv | 53,284,970 |
| 02 | asuseL2.csv | 98,457,543 |
| 03 | asuseL3.csv | 61,451,667 |
| 04 | asuseL4.csv | 184,273,081 |
| 05 | asuseL5.csv | 262,035,551 |
| 06 | asuseL6.csv | 268,383,911 |
| 07 | asuseL7.csv | 12,543,798 |
| 08 | asuseL8.csv | 151,040,939 |
| 09 | asuseL9.csv | 109,908,409 |
| 10 | asuseL10.csv | 40,525,625 |
| 11 | asuseL11.csv | 278,244,748 |
| 12 | asuseL12.csv | 12,917,111 |
| 13 | asuseL13.csv | 3,169,418 |
| 14 | asuseL14.csv | 98,866,547 |
| 15 | asuseL15.csv | 32,317,705 |
| 16 | asuseL16.csv | 131,414,567 |
| **Total** | **16 files** | **1,798,835,590** |

The combined source size is about 1.7 GiB / 1.7988 GB decimal.

## Selected column counts

Counts below include Required, Supporting, and Optional fields for which
`selected_for_working_extract=YES`. Levels 11–14 and 16 retain only the 14
shared linkage/design fields.

| Level | Original columns | Working-extract columns | Excluded columns |
|---:|---:|---:|---:|
| 01 | 21 | 21 | 0 |
| 02 | 60 | 32 | 28 |
| 03 | 34 | 34 | 0 |
| 04 | 17 | 17 | 0 |
| 05 | 16 | 16 | 0 |
| 06 | 17 | 17 | 0 |
| 07 | 16 | 16 | 0 |
| 08 | 16 | 16 | 0 |
| 09 | 22 | 22 | 0 |
| 10 | 16 | 16 | 0 |
| 11 | 19 | 14 | 5 |
| 12 | 17 | 14 | 3 |
| 13 | 16 | 14 | 2 |
| 14 | 16 | 14 | 2 |
| 15 | 38 | 38 | 0 |
| 16 | 16 | 14 | 2 |
| **Total** | **357** | **315** | **42** |

The manifest does not recommend dropping rows. Its 42 Exclude fields are
column exclusions only.

## Workload model

The workload is approximately:

- 16 CSV files
- 1,798,835,590 source bytes
- 357 source columns inspected only in the manifest
- 315 working columns selected
- 42 source columns excluded
- one future chunked pass over the source files
- no repeated full-file scans recommended

The source files range from 3.17 MB (L13) to 268.38 MB (L06). The largest
compression and projection savings are in L11 and L02 because of their larger
source widths or level-specific fields that are outside the minimum research
scope.

## Processing estimate

No exact completion time is claimed. A reasonable estimate depends on disk
speed, compression level, chunk size, whether CSV inference is disabled, and
whether PyArrow code is validated.

The work is moderate to high I/O because the source is approximately 1.7 GB,
but it is a one-pass project:

- Read with a chunk size of 25,000–100,000 rows after approval.
- Preserve source identifiers and codes as strings.
- Select only manifest fields marked Required, Supporting, or Optional.
- Write compressed Parquet per level.
- Validate each output's row count against the corresponding source file.
- Validate each output's columns against the manifest.

There will be no exact guarantee of storage savings until the approved
conversion runs and Parquet statistics are measured. Compression may be modest
or substantial depending on code columns and field cardinality.

## PyArrow status

`pyarrow_available=False` in the current project virtual environment.
The plan recommends Parquet, but an approved implementation must first:

1. Change the dependency manifest if project dependency tracking is required.
2. Install PyArrow into `.venv`.
3. Run a small Parquet write/read smoke test.
4. Start the 16-level conversion only after these checks and explicit approval.

No package is being installed and no conversion is being run in this task.
