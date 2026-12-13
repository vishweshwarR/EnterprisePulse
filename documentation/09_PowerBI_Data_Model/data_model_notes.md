# EnterprisePulse Power BI Data Model Notes

## Recommended model

Use a one-table import model for the L02 V1 dashboard:

```text
asuse_l02_v1
```

Do not create dimensions or relationships unless the project adds verified
lookup tables.

## Source

- Server: configured MySQL host, usually `127.0.0.1`
- Database: `enterprisepulse_v1`
- Table: `asuse_l02_v1`
- Source row count: 712,651
- 23 source fields

## Column classifications

### Keys and design fields

- `source_record_id`: hidden, unique surrogate row key
- `fsu`, `sch`, `sec`, `nssreg`, `dist`, `strm`, `sstrm`, `subrnd`,
  `sro`, `segno`, `sss`, `estno`, `level`

### Analysis fields

- `b2i202a`, `b2i202b`: industry codes
- `b2i204`: ownership code
- `b2i213`: establishment type
- `b2i216`: nature of operation
- `b2i217`: operating months
- `b2i222`: computer use
- `b2i223`: internet use
- `mlt`: survey multiplier

## Power Query transformations

Keep these source transformations:

1. Preserve `b2i222` and `b2i223` as text.
2. Preserve `sec`, `nssreg`, `dist`, `b2i202a`, `b2i202b`, and survey design
   codes as text.
3. Preserve `mlt` as a whole number or decimal, according to the MySQL type.
4. Keep source `NULL` values as blank.
5. Add display-only columns:
   - Sector Label
   - Computer Usage Label
   - Internet Usage Label
   - Digital Adoption Category
   - NIC 2-Digit Display
   - NSS-Region Display

Do not convert code `1` and `2` to general text values in the stored source
column. The display columns are presentation-only.

## Display columns

Suggested DAX calculated columns:

```DAX
Sector Label =
SWITCH(
    'asuse_l02_v1'[sec],
    "1", "Rural",
    "2", "Urban",
    "Missing/Unexpected"
)
```

```DAX
Computer Usage Label =
SWITCH(
    'asuse_l02_v1'[b2i222],
    "1", "Yes",
    "2", "No",
    "Missing/Unexpected"
)
```

```DAX
Internet Usage Label =
SWITCH(
    'asuse_l02_v1'[b2i223],
    "1", "Yes",
    "2", "No",
    "Missing/Unexpected"
)
```

```DAX
Digital Adoption Category =
SWITCH(
    TRUE(),
    'asuse_l02_v1'[b2i222] = "1"
        && 'asuse_l02_v1'[b2i223] = "1", "Both",
    'asuse_l02_v1'[b2i222] = "1"
        && 'asuse_l02_v1'[b2i223] = "2", "Computer only",
    'asuse_l02_v1'[b2i222] = "2"
        && 'asuse_l02_v1'[b2i223] = "1", "Internet only",
    'asuse_l02_v1'[b2i222] = "2"
        && 'asuse_l02_v1'[b2i223] = "2", "Neither",
    "Missing/Unexpected"
)
```

## Relationships

No relationships are required in the initial model.

If verified lookup tables are added later:

- Sector lookup from `sec`
- Ownership lookup from `b2i204`
- Establishment-type lookup from `b2i213`
- Nature-of-operation lookup from `b2i216`
- NIC lookup from `b2i202a/b2i202b`

Do not create speculative relationships or state-name mappings.

## Refresh

- Use Import mode for the initial 712,651-row model.
- Refresh the table from MySQL after credentials are configured.
- Do not enable scheduled refresh until credentials and gateway requirements
  are configured.
- Do not reload or modify the warehouse table.

## Data model controls

- Hide `source_record_id`, technical survey-key fields, and raw key fields
  if they are not used in visuals.
- Keep `b2i202a`, `b2i202b`, `nssreg`, `sec`, `b2i222`, and `b2i223`
  visible for auditing.
- Summarize numeric measures explicitly; do not use implicit sums in visuals.
- Mark the report as unweighted in page text and tooltips.
