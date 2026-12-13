# EnterprisePulse Power BI Dashboard Plan

## Status

No `.pbix` file was created because Power BI Desktop is not available in this
environment and no MySQL ODBC or MySQL .NET connector was found.

The following implementation package is complete and can be used after the
required Power BI Desktop, MySQL connector, and MySQL credentials are
available.

## Recommended data source

Use the existing MySQL 8 database and table:

- Database: `enterprisepulse_v1`
- Table: `asuse_l02_v1`
- Records: 712,651
- Source mode: Import for this dashboard

The simplest connection method is Power BI Desktop:

1. Get Data > Database > MySQL Database.
2. Server: `localhost` or the configured MySQL host.
3. Database: `enterprisepulse_v1`.
4. Select `asuse_l02_v1`.
5. Import only the 23 required columns unless future refresh needs all.

Power BI requires a MySQL-compatible driver. Install either:

- Oracle MySQL Connector/NET (recommended for Power BI's native MySQL connector), or
- MySQL ODBC Connector and use Get Data > ODBC.

Do not place MySQL passwords into project files or SQL scripts.

## Simple alternative

Power BI Desktop can also import a prepared Parquet file, but it should not
replace the MySQL source unless the user chooses a file-based refresh model.
The requested warehouse remains the primary source for this dashboard.

## Available source fields

The following fields are used:

| Field | Power BI role | Meaning |
|---|---|---|
| `source_record_id` | hidden surrogate key | Database row key |
| `sec` | sector dimension code | 1 rural, 2 urban |
| `nssreg` | region slicer/code | NSS-region code |
| `dist` | optional detail | District code |
| `b2i202a` | industry slicer/code | NIC 2008 2-digit code |
| `b2i202b` | industry detail/code | NIC 2008 5-digit code |
| `b2i204` | optional establishment characteristic | Ownership code |
| `b2i213` | optional establishment characteristic | Establishment type |
| `b2i216` | optional establishment characteristic | Operation nature |
| `b2i217` | optional characteristic | Operating months |
| `b2i222` | computer usage | 1 yes, 2 no |
| `b2i223` | internet usage | 1 yes, 2 no |
| `mlt` | weight column | Final weight = MLT / 100 |
| Survey design fields | hidden or supporting | FSU, stratum, sub-stratum, sub-round, SSS, segment |

Do not invent NIC names or state names.

## Page 1 - Digital Adoption Overview

Visuals:

- Card: Total Establishments
- Card: Computer Use %
- Card: Internet Use %
- Card: Neither Computer nor Internet %
- Card: Both Computer and Internet %
- Clustered bar: Computer 1/2
- Clustered bar: Internet 1/2
- Stacked or clustered bar: Computer vs Internet combination

Recommended filters:

- Sector
- NIC 2-digit code
- NSS-region
- Computer usage
- Internet usage

## Page 2 - Rural vs Urban Analysis

Visuals:

- Two clustered-column charts: sector by computer Yes percentage
- Two clustered-column charts: sector by internet Yes percentage
- Count table: sector, computer/internet status, record count, percentage
- Optional slicers for industry and NSS-region

Labels:

- 1 = Rural
- 2 = Urban

## Page 3 - Industry and Regional Analysis

Visuals:

- Top/Bottom or horizontal bar: computer use by NIC 2-digit code
- Horizontal bar: internet use by NIC 2-digit code
- Regional line or bar: computer usage by NSS-region code
- Regional bar: internet usage by NSS-region code
- Industry and region slicers

Keep NIC codes visible as codes. Use validated descriptions only after they
have been added to a separate lookup table.

Do not display NSS-region values as state names.

## Interactivity

- Sector slicer
- NIC 2-digit industry slicer
- NSS-region slicer
- Computer usage slicer
- Internet usage slicer
- Cross-filtering enabled
- Display tooltips containing record count and percentage

## Design standards

- Blue: primary computer/internet results
- Orange: negative/no response
- Grey: missing or unexpected
- Consistent 14–16 point chart titles
- Percentage labels with one decimal place
- No decorative 3D charts
- Footer: `ASUSE 2025 | Lean L02 V1 | Unweighted loaded-record percentages`

## Accuracy limitations

All displayed percentages should initially be unweighted:

```text
100 * category record count / valid or full visible record count
```

Do not label them as official national estimates.

The dashboard should not calculate GVA, claim causation, or imply that digital
technology caused differences in business performance.

Weighted percentages may be added later with explicit survey-estimation
documentation and uncertainty methods. The required official estimator cannot
be inferred from `mlt` alone.

## Build sequence

1. Install Power BI Desktop.
2. Install MySQL Connector/NET or MySQL ODBC.
3. Import `asuse_l02_v1` using the native MySQL or ODBC connector.
4. Apply code-label calculated columns.
5. Create DAX measures from `reports/phase9/dax_measures.dax`.
6. Create the three pages.
7. Add tooltips and slicers.
8. Validate against known L02 EDA counts.
9. Add source/limitation text boxes.
10. Save as `EnterprisePulse_Phase9_Dashboard.pbix`.

