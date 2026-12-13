# EnterprisePulse V1 Planning Validation Report

## Validation scope

This is a planning-stage validation. It validates manifest completeness and
source-hash baseline preparation. It does not validate converted Parquet
files, source row counts, cross-level relationships, or output uniqueness.

## Manifest validation

- 357 inventory rows are represented once.
- All source levels 01–16 are represented.
- No duplicate source-level/original-header pair exists.
- All manifest classifications use CORE, SUPPORTING, DEFERRED_V2, or EXCLUDED.
- Every manifest row has source level, source filename, original column,
  official variable name, official description, purpose, classification,
  mapping confidence, evidence source, evidence location, and limitation.
- Candidate V1 output levels are L01, L02, L09, and L15.
- L01 contributes 14 selected fields.
- L02 contributes 29 selected fields.
- L09 contributes 22 selected fields.
- L15 contributes 20 selected fields.
- Total candidate V1 output fields: 85.

## Source baseline validation

The baseline hash file contains one row for each of the 16 ASUSE source CSVs:

- `documentation/03_Data_Processing/v1/raw_source_hashes.csv`

This provides SHA-256 and byte-size baselines for the later conversion
validation. It does not prove that source files remain unchanged after this
report unless their hashes are verified again after an approved conversion.

## Unverified items

The following are intentionally not claimed in this planning stage:

- source/output row-count equality;
- categorical-code validity in CSV values;
- missing-value preservation in converted data;
- candidate-key uniqueness;
- cross-level referential integrity;
- one-to-one or one-to-many cardinality;
- valid GVA calculation;
- valid GVA per-worker denominator;
- weighted population estimates;
- final 100–200 MB Parquet target.

## Stop conditions

No Parquet conversion was run. No source file was opened for record processing
during the manifest step. The approved representative estimate read only
25,000-row chunks from each candidate V1 level.

