# EnterprisePulse Phase 7 SQL Analysis Plan

## Scope

Phase 7 prepares read-only descriptive SQL for the L02 Lean V1 table.
No script in this phase has been executed. No source data is modified.
No GVA or financial measures are included.

## Analysis units

The table represents 712,651 L02 source records. All results should initially
be described as unweighted counts and percentages of the loaded V1 records.
They are not official ASUSE population estimates.

The `mlt` multiplier is retained but not applied in these scripts because
official ratio-estimation and variance procedures require more design evidence
than the V1 table alone provides.

## Official code meanings

| Column | Meaning | Prepared interpretation |
|---|---|---|
| `b2i222` | Establishment used computers during last 365 days | `1=yes`, `2=no` |
| `b2i223` | Establishment used internet during last 365 days | `1=yes`, `2=no` |
| `sec` | Sector | `1=rural`, `2=urban` |
| `b2i202a` | Major activity NIC 2008 2-digit code | No local full NIC name lookup is loaded |
| `b2i202b` | Major activity NIC 2008 5-digit code | No local full NIC name lookup is loaded |
| `nssreg` | NSS-region code | Raw region code shown; no state-name lookup applied |
| `mlt` | Survey multiplier/weight | Retained; not used as an identifier or as a population weight |

## Business questions and scripts

### 1. Overall digital adoption

Script:
`sql/phase7/01_overall_digital_adoption.sql`

Question:
How many L02 records reported computer use and internet use?

Required columns:
`b2i222`, `b2i223`

Method:
Two read-only grouped counts with overall unweighted percentages.
`NULL` and unexpected codes are separate categories.

### 2. Rural/urban adoption

Script:
`sql/phase7/02_rural_urban_adoption.sql`

Question:
How do computer and internet use vary between rural and urban establishments?

Required columns:
`sec`, `b2i222`, `b2i223`

Method:
Sector-level counts and percentages within each sector.
`sec=1` is rural and `sec=2` is urban.

### 3. Industry digital adoption

Script:
`sql/phase7/03_industry_digital_adoption.sql`

Question:
How do computer use and industry classification vary across major NIC codes?

Required columns:
`b2i202a`, `b2i202b`, `b2i222`

Method:
The primary result is grouped by 2-digit major activity and computer status.
An additional result shows 2-digit major activity and internet status.
A 5-digit detail result is included for later review.
The script does not assign NIC names because a complete validated lookup is
not currently in the project.

### 4. Region digital adoption

Script:
`sql/phase7/04_region_digital_adoption.sql`

Question:
How do computer and internet use vary across NSS regions?

Required columns:
`nssreg`, `b2i222`, `b2i223`

Method:
Raw NSS-region counts and within-region unweighted percentages.
No state names are fabricated.

### 5. Computer/internet comparison

Script:
`sql/phase7/05_computer_internet_comparison.sql`

Question:
How commonly do computer-use and internet-use categories occur together?

Required columns:
`b2i222`, `b2i223`

Method:
One contingency table with overall unweighted percentages.

## Invalid code handling

Each script explicitly separates:

- `NULL`;
- official code `1`;
- official code `2`;
- unexpected values.

No invalid code is silently removed. The query denominators include the
visible categories unless a `WHERE` clause is intentionally used.

## Weighting and limitations

- All prepared percentages are unweighted percentages of loaded L02 records.
- `mlt` is not applied.
- No official population estimates or confidence intervals are reported.
- No causal interpretation is made.
- A 2-digit or 5-digit NIC code is not named without a validated lookup.
- NSS-region values are codes, not state names.
- Cross-level L09/L15 relationships are not available.
- GVA and workforce productivity are not in scope.

## Recommended execution order

1. `01_overall_digital_adoption.sql`
2. `02_rural_urban_adoption.sql`
3. `05_computer_internet_comparison.sql`
4. `04_region_digital_adoption.sql`
5. `03_industry_digital_adoption.sql`

Run only after the user reviews the scripts. The industry 5-digit detail may
produce a large result and should be the final or optional query.
