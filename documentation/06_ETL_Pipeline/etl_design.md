# EnterprisePulse Phase 6 ETL Design

## Scope

The ETL loads only the Level 02 Lean V1 Parquet into MySQL 8.

Source:

- `data/processed/enterprisepulse/v1/asuse_l02_v1.parquet`
- 712,651 rows
- 23 source columns

It does not read raw CSV files, join levels, calculate GVA, or perform
population estimates.

## Connection

Credentials are read from environment variables:

- `MYSQL_HOST`, default `127.0.0.1`
- `MYSQL_PORT`, default `3306`
- `MYSQL_USER`, default `root`
- `MYSQL_PASSWORD`, required
- `MYSQL_DATABASE`, default `enterprisepulse_v1`

Passwords are never written to scripts or documentation. They must not be
passed as command-line arguments.

## Pre-load checks

The script:

1. Verifies the Parquet file exists.
2. Verifies the exact 23-column schema.
3. Verifies 712,651 source rows.
4. Verifies candidate 13-field key uniqueness.
5. Verifies required fields are not missing.
6. Verifies computer/internet codes are 1 or 2.
7. Verifies the target database/table state.
8. Stops safely if the table already contains records.

## Database creation

The script runs:

- `sql/01_create_database.sql`
- `sql/02_create_tables.sql`, only if `asuse_l02_v1` does not exist

It does not delete or truncate existing data.

## Row loading

- Batch size: 20,000 rows
- Dedicated staging table: `asuse_l02_v1_loading`
- No secondary indexes or constraints during staging inserts
- The staging table has only the surrogate primary key during bulk loading
- Parameterized `executemany` inserts
- Original categorical codes remain strings
- `b2i217` is converted to an integer
- `mlt` is converted to a numeric type
- Missing values become `None`/SQL `NULL`
- No missing values are changed to zero

## Transactions

All row inserts are in one transaction. A failure rolls back the staging
inserts. Batch timing is recorded even though the transaction commits once.

## Validation

After commit:

- verify MySQL row count equals 712,651;
- verify candidate composite-key uniqueness;
- report duplicate candidate-key count;
- report elapsed time;
- preserve source and database counts in the completion report.

## Guardrails

The script refuses to execute unless `--execute` is supplied. It stops before
inserts if the table contains records.
