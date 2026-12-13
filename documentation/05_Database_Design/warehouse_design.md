# EnterprisePulse Lean V1 Warehouse Design

## Status

**Design-only proposal for review.** No database has been created, no data
has been loaded, no SQL script has been executed, and no MySQL table exists.

## Scope

The warehouse is designed for the validated L02-only V1 Parquet:

- `data/processed/enterprisepulse/v1/asuse_l02_v1.parquet`
- 712,651 rows
- 23 source columns
- Zero missing values in the assessed V1 fields
- No exact duplicate rows
- The candidate 13-field establishment key is unique within L02

Cross-level relationships with L09, L15, and future levels remain unverified.
No foreign keys or dimensions should be added for those levels.

## Database

Proposed database name:

```text
enterprisepulse_v1
```

Proposed table name:

```text
asuse_l02_v1
```

This table is a source-preserving analytical staging table. It is not yet a
star schema and should not be described as a final fact/dimension model.

## Primary key

The table will use:

- `source_record_id`: `BIGINT UNSIGNED`, `NOT NULL`, `AUTO_INCREMENT`,
  assigned during database loading

This is a surrogate key for database operations only. It is not an ASUSE survey
identifier and must not be treated as a business key.

## Candidate business key

The candidate composite business key is:

```text
fsu, sch, sec, nssreg, dist, strm, sstrm, subrnd,
sro, segno, sss, estno, level
```

This exact 13-field key is unique in the 712,651-row L02 dataset assessed in
Phase 4. It should be declared as a `UNIQUE KEY` to preserve the observed
constraint.

Limitations:

- `estno` alone is not unique and must never be used as a standalone key.
- The candidate key is not an officially published primary key.
- It is scoped to L02 V1 and has not been validated across source levels.
- No cross-level foreign key will be declared.

## Required columns

The following 13 candidate-key columns are required and should be `NOT NULL`:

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

Additional required V1 fields:

- `mlt`: `NOT NULL` in the current quality profile
- `b2i222`: nullable in the schema to preserve future missing values
- `b2i223`: nullable in the schema to preserve future missing values

The schema should not convert missing text/codes to zero or an empty string.
All source-code fields remain strings in MySQL even when they contain numeric
characters.

## Data types

### Survey and candidate-key identifiers

| Column | MySQL type | Reason |
|---|---|---|
| `source_record_id` | `BIGINT UNSIGNED` | Surrogate database key |
| `fsu` | `CHAR(5)` | Leading-zero-safe FSU code |
| `sch` | `CHAR(3)` | Schedule code |
| `sec` | `CHAR(1)` | Rural/urban code |
| `nssreg` | `CHAR(3)` | NSS-region code |
| `dist` | `CHAR(2)` | District code |
| `strm` | `CHAR(2)` | Stratum code |
| `sstrm` | `CHAR(2)` | Sub-stratum code |
| `subrnd` | `CHAR(1)` | Sub-round code |
| `sro` | `CHAR(4)` | FOD sub-region code |
| `segno` | `CHAR(1)` | Segment code |
| `sss` | `CHAR(2)` | Second-stage-stratum code |
| `estno` | `CHAR(3)` | Establishment number |
| `level` | `CHAR(2)` | Source level; fixed to `02` |

### Establishment and digital fields

| Column | MySQL type | Reason |
|---|---|---|
| `b2i201` | `CHAR(1)` | Mixed activity code: 1/2 |
| `b2i202a` | `CHAR(2)` | NIC 2008 major activity 2-digit code |
| `b2i202b` | `CHAR(5)` | NIC 2008 major activity 5-digit code |
| `b2i204` | `CHAR(1)` | Ownership code 1–9 |
| `b2i213` | `CHAR(1)` | Establishment type code 1/2 |
| `b2i216` | `CHAR(1)` | Perennial/seasonal/casual code 1/2/3 |
| `b2i217` | `TINYINT UNSIGNED` | Operating months, observed range 1–12 |
| `b2i222` | `CHAR(1)` | Computer use code: 1=yes, 2=no |
| `b2i223` | `CHAR(1)` | Internet use: 1=yes, 2=no |
| `mlt` | `DECIMAL(20,0) UNSIGNED` | Raw posted multiplier; integer in V1 |

`mlt` is a weight. The derived final weight is `mlt / 100`, but no weighted
estimates or GVA calculations are part of this design.

## Character set and collation

Use:

- Character set: `utf8mb4`
- Collation: `utf8mb4_0900_as_ci` or a compatible MySQL 8 collation

Source identifiers and codes are ASCII, but `utf8mb4` is a professional
default for future MySQL Workbench and Power BI use.

## Table constraints

1. `source_record_id` primary key.
2. Unique composite key on the 13 candidate business-key columns.
3. Check constraints may be used for currently validated codes:
   - `sec IN ('1','2')`
   - `b2i201 IN ('1','2')`
   - `b2i204 IN ('1','2','3','4','5','6','7','8','9')`
   - `b2i213 IN ('1','2')`
   - `b2i216 IN ('1','2','3')`
   - `b2i217 BETWEEN 1 AND 12`
   - `b2i222 IN ('1','2')`
   - `b2i223 IN ('1','2')`
   - `level = '02'`
   - `mlt > 0`

Checks are optional constraints at load approval. They may be enabled only
after explicit loading and validation decisions.

## Proposed indexes

Keep indexes focused on dashboard and DQA use:

1. Primary key: `source_record_id`
2. Unique composite candidate key
3. `idx_l02_sector` on `sec`
4. `idx_l02_nss_region` on `nssreg`
5. `idx_l02_industry` on `b2i202a, b2i202b`
6. `idx_l02_digital` on `b2i222, b2i223`
7. `idx_l02_sector_digital` on `sec, b2i222, b2i223`
8. `idx_l02_region_digital` on `nssreg, b2i222, b2i223`

No index should treat `estno` or `mlt` as the primary key.

## Why no star schema

The V1 source contains one establishment-record level and 23 fields. Creating
state, district, industry, ownership, and digital-dimension tables would
require additional mappings and could hide source codes.

A simple source-preserving table is safer until:

- the candidate key is officially validated;
- cross-level relationships are established;
- financial and workforce levels are added;
- actual SQL analysis requirements are agreed.

