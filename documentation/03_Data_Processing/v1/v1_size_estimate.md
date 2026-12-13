# V1 Compressed Parquet Size Estimate

## Method

This is a planning estimate, not a converted-dataset measurement.
A first representative chunk of 25,000 rows was read from each candidate
V1 level using only manifest CORE/SUPPORTING fields.

No full source file was scanned for this estimate.

The raw source bytes and Zlib-compressed CSV-projection bytes below are
proxies. Zlib is not an actual Parquet/Zstandard measurement.

| Level | Selected fields | Representative rows | Projected raw CSV bytes | Zlib proxy bytes |
|---:|---:|---:|---:|---:|
| 1 | 14 | 25000 | 1253031 | 75457 |
| 2 | 29 | 25000 | 2286066 | 197490 |
| 9 | 22 | 25000 | 1630522 | 87282 |
| 15 | 20 | 25000 | 1607674 | 107470 |

## Target assessment

The 100–200 MB total target is **UNCONFIRMED** until PyArrow and Zstandard
Parquet conversion are available. The source is approximately 1.7 GB,
and V1 projection is expected to reduce columns substantially in some
levels. This estimate does not claim an exact Parquet size.

## PyArrow

PyArrow is missing from the current `.venv`. The exact approved
installation command is:

```powershell
.\.venv\Scripts\python.exe -m pip install pyarrow
```

No package was installed and no full conversion was started.