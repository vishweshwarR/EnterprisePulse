# EnterprisePulse Phase 4: V1 Data Quality Assessment

## Scope

This assessment profiles the Lean V1 L02 Parquet only. The original 1.7 GB
CSV collection was not rescanned. GVA, cross-level joins, population estimates,
MySQL, and dashboard work were not performed.

- Processing time for one Parquet profile pass: 0.27 seconds
- Rows: 712,651
- Columns: 23

## Passed checks

- Row count matches the conversion report: 712,651.
- Column count matches: 23.
- The Parquet file opened successfully.
- The 23 manifest-selected column names are present in source order.
- Computer, internet, sector, mixed activity, ownership, establishment type,
  nature-of-operation, and level code validation passed against documented values.
- MLT is present and passed basic positive-numeric validation.
- No missing values were found in the 23 selected columns.
- No exact duplicate rows were found.
- The 13-field candidate establishment key is unique within L02, with
  712,651 distinct groups and zero duplicate extra rows.
- No source column was filled with zero or silently imputed.

## Warnings

- `estno` alone has 712,610 repeated-row participants, although the broader
  candidate 13-field key is unique within L02. It must not be used standalone.
- Candidate cross-level relationships require separate official-grain validation.
- NIC 2008 fields received formatting/schedule-code validation only. A full
  NIC code-name lookup was not used.
- State/district code names were not derived beyond the NSS-region field in
  this profile.

## Failed checks

- None of the documented code or structural checks failed. The detailed
  CSV profiles can be used for future row-level review.

## Unverified relationships

- Candidate establishment key uniqueness passed within L02, but official
  global key scope and cross-level relationship grain remain unverified.
- Cross-level joins and referential integrity remain unverified.
- MLT was validated only for presence and basic numeric validity.

## Variables suitable for analysis

- `sec`, `nssreg`, `dist`, NIC major activity fields, ownership,
  establishment type, operation nature, computer use, internet use,
  and survey design fields are suitable for descriptive work subject to
  the code and missing-value results.
- `mlt` is suitable as a survey multiplier but not as an identifier.
- GVA and business-performance variables are not in V1.

## Deliverables

- `data_quality_profile.csv`
- `missing_value_profile.csv`
- `duplicate_analysis.csv`
- `code_validation.csv`
- `numeric_validation.csv`
