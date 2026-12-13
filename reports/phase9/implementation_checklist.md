# EnterprisePulse Power BI Implementation Checklist

## Before opening Power BI

- Install Power BI Desktop, 64-bit edition.
- Install MySQL Connector/NET or MySQL ODBC.
- Confirm MySQL 8 credentials can be entered interactively.
- Confirm `enterprisepulse_v1.asuse_l02_v1` contains 712,651 records.
- Do not reload or modify the warehouse table.

## Build

- Import the source table using native MySQL or ODBC.
- Preserve questionnaire codes as text.
- Add Sector, Computer, Internet, and Digital Adoption display columns.
- Add the measures from `dax_measures.dax`.
- Hide technical survey-key columns from report visuals.
- Create Page 1, Page 2, and Page 3.
- Add sector, NIC, region, computer, and internet slicers.
- Add footer text to state that percentages are unweighted loaded-record percentages.
- Use NIC and NSS-region codes until validated descriptive lookups exist.

## Validation

Compare:

- Total establishments: 712,651
- Computer Yes: 52,286
- Internet Yes: 321,632
- Neither: 390,796
- Both: 52,063
- Rural computer Yes: 6.11%
- Urban computer Yes: 8.22%
- Rural internet Yes: 40.91%
- Urban internet Yes: 48.19%

These are the verified EDA values. They must not be labelled national estimates.

## Not permitted

- GVA calculations
- Causal conclusions
- Invented NIC descriptions
- Invented state names
- Warehouse writes or reloads

## PBIX status

A `.pbix` is not available in this environment. It must be created manually in
Power BI Desktop after connector and software installation.
