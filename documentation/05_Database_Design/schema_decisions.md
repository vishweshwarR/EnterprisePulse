# EnterprisePulse Lean V1 Schema Decisions

## Decision 1: One source-preserving table

Use one table named `asuse_l02_v1`.

Reason:

- The V1 dataset contains only the 23 L02 source fields.
- Phase 4 found no missing values or exact duplicate rows in L02.
- The 13-field candidate key is unique within L02.
- A simple table avoids invented dimensions and unsupported relationships.

Alternative considered:

- Star schema with geography, industry, ownership, and digital dimensions.

Rejected for V1 because:

- It would duplicate source codes.
- It would require lookup data that is not fully loaded or validated.
- It would add join complexity without an approved warehouse need.

## Decision 2: Add a surrogate primary key

Use `source_record_id BIGINT UNSIGNED AUTO_INCREMENT`.

Reason:

- A surrogate is stable for MySQL and efficient for primary-key operations.
- It does not claim that an official ASUSE primary key was found.
- It is not derived from `estno`, `mlt`, or `nssreg`.

The candidate composite key remains separate and is declared unique.

## Decision 3: Preserve original codes as strings

Identifiers and questionnaire codes should use `CHAR` types.

Examples:

- `sec='1'` means rural
- `sec='2'` means urban
- `b2i222='1'` means computer use
- `b2i222='2'` means no computer use
- `b2i223='1'` means internet use
- `b2i223='2'` means no internet use

Reason:

- Preserves leading zeros and official code meaning.
- Avoids accidental arithmetic or re-coding during loading.
- Makes missing values distinguishable from zero.

Numeric only for `b2i217` and `mlt`.

## Decision 4: Keep MLT numeric but separate from identifiers

Use `DECIMAL(20,0) UNSIGNED`.

Reason:

- V1 observed MLT values are integer strings.
- MLT is positive and no missing values were observed.
- The field is documented as a multiplier/weight.

MLT must not be indexed as a primary key or used as a join key.

## Decision 5: Preserve missing values

Use `NULL` where source-code fields may be missing. Do not use `0`, `-1`, or
blank strings as silent missing-value replacements.

Current V1 data:

- all 23 fields had zero missing values;
- therefore no missing replacement is needed in the current file.

The loader should still preserve `NULL` if future data or an approved update
contains missing values.

## Decision 6: Keep dimensions out of V1

Do not create separate tables for:

- sector
- state
- district
- NIC industry
- ownership
- establishment type
- digital indicator

Reason:

- There is no NIC code-name lookup loaded in the V1 profile.
- State and district names are not all validated.
- Source values are already available in the L02 record table.

## Decision 7: No cross-level relationships

Do not add foreign keys to L09 or L15.

Reason:

- L09 and L15 are deferred.
- Cross-level grain and referential integrity remain unverified.
- The L02 Parquet candidate key passed only within L02.

## Decision 8: Index focused analysis columns

Create indexes for:

- rural/urban comparisons;
- state-region comparisons;
- major industry comparisons;
- computer/internet comparisons;
- rural/urban plus digital combinations;
- NSS-region plus digital combinations.

Avoid an index on every code column.

## Decision 9: MLP/MySQL loading semantics

The approved loader should:

1. Read the V1 Parquet only.
2. Preserve source column names or use a documented rename map.
3. Preserve codes as strings.
4. Convert only numeric `b2i217` and `mlt` during loading.
5. Keep actual missing values as `NULL`.
6. Validate the 712,651 source row count.
7. Validate the 23 output columns.
8. Verify unique candidate business keys before enabling the unique constraint.

No loading is authorized in this design-only task.
