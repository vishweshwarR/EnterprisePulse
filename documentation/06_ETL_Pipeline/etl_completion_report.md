# EnterprisePulse Phase 6 ETL Completion Report

## Status: COMPLETED

- Source: `data/processed/enterprisepulse/v1/asuse_l02_v1.parquet`
- Database: `enterprisepulse_v1`
- Target: `asuse_l02_v1`
- Loading table: `asuse_l02_v1_loading`
- Expected source rows: 712,651
- Batch size: 20,000

- Existing target rows before load: 0
- Loaded staging rows: 712,651
- Duplicate candidate keys: 0
- Total elapsed time: 184.33 seconds

## Batch timings

| Batch | Rows | Seconds |
|---:|---:|---:|
| 1 | 20,000 | 2.32 |
| 2 | 20,000 | 1.92 |
| 3 | 20,000 | 1.89 |
| 4 | 20,000 | 2.63 |
| 5 | 20,000 | 3.08 |
| 6 | 20,000 | 3.51 |
| 7 | 20,000 | 3.30 |
| 8 | 20,000 | 2.42 |
| 9 | 20,000 | 1.85 |
| 10 | 20,000 | 1.87 |
| 11 | 20,000 | 1.85 |
| 12 | 20,000 | 1.85 |
| 13 | 20,000 | 1.83 |
| 14 | 20,000 | 1.89 |
| 15 | 20,000 | 1.87 |
| 16 | 20,000 | 1.89 |
| 17 | 20,000 | 1.87 |
| 18 | 20,000 | 1.90 |
| 19 | 20,000 | 1.62 |
| 20 | 20,000 | 1.86 |
| 21 | 20,000 | 2.27 |
| 22 | 20,000 | 2.04 |
| 23 | 20,000 | 1.82 |
| 24 | 20,000 | 1.75 |
| 25 | 20,000 | 2.00 |
| 26 | 20,000 | 1.76 |
| 27 | 20,000 | 1.84 |
| 28 | 20,000 | 1.81 |
| 29 | 20,000 | 2.21 |
| 30 | 20,000 | 1.80 |
| 31 | 20,000 | 1.94 |
| 32 | 20,000 | 1.87 |
| 33 | 20,000 | 1.78 |
| 34 | 20,000 | 1.81 |
| 35 | 20,000 | 1.94 |
| 36 | 12,651 | 1.19 |

## Safety

- Original raw CSV files were not read or modified.
- The Parquet source was not modified.
- No delete or truncate operation is used.
- Existing target rows cause an immediate safe stop.
- GVA and cross-level joins were not performed.