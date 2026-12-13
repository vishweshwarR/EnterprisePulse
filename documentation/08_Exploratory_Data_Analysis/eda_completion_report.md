# EnterprisePulse Phase 8 EDA Completion Report

## Dataset and method

- Source: `data/processed/enterprisepulse/v1/asuse_l02_v1.parquet`
- Rows: 712,651
- Columns read: all 23 L02 V1 fields
- Missing values in the loaded V1 quality profile: zero across 23 fields
- No raw CSV file or original Parquet file was modified.
- No MySQL warehouse modification or SQL write operation was performed.
- The EDA used pandas and matplotlib in one full read of the small Parquet extract.

## Official code interpretation

- `b2i222=1` means computer use; `b2i222=2` means no computer use.
- `b2i223=1` means internet use; `b2i223=2` means no internet use.
- `sec=1` means rural; `sec=2` means urban.
- `b2i202a` and `b2i202b` are NIC 2008 codes. Code names are not displayed.
- `nssreg` is an NSS-region code. State names are not inferred.
- `b2i204`, `b2i213`, and `b2i216` are ownership, establishment type, and operation-nature codes.

## Main findings

- Computer use: 52,286 records (7.34% unweighted); 660,365 records (92.66% unweighted).
- Internet use: 321,632 records (45.13% unweighted); 391,019 records (54.87% unweighted).
- Computer/internet combination: neither=390,796; both=52,063; computer only=223; internet only=269,569.
- Rural computer Yes=6.11%; urban computer Yes=8.22%.
- Rural internet Yes=40.91%; urban internet Yes=48.19%.
- Within the top 20 industries by record count, NIC code 85 had the highest unweighted computer-Yes share (27.56%).
- NSS-region computer-Yes share ranged from 1.31% (region 151) to 16.39% (region 272).
- Charts show the rural/urban, industry, NSS-region, and establishment-characteristic differences as unweighted descriptive distributions in this L02 extract.
- The computer/internet combination chart distinguishes establishments reporting both, neither, or one of the two indicators.
- These findings are associations/descriptive patterns only. They do not demonstrate causation.

## Supplemental weighted calculation

- README methodology defines final weight as `MLT / 100`.
- Supplemental weighted share for computer Yes: 5.25%.
- Supplemental weighted share for internet Yes: 38.48%.
- These are simple weighted percentages for context only. They are not official national estimates, ratio estimates, or uncertainty-adjusted survey estimates.

## Charts created

- `01_computer_internet_usage.png`
- `02_computer_internet_combination.png`
- `03_rural_urban_computer_usage.png`
- `04_rural_urban_internet_usage.png`
- `05_industry_digital_adoption.png`
- `06_region_digital_adoption.png`
- `07_establishment_characteristics.png`

## Data limitations

- Percentages are based on 712,651 loaded L02 records, not official population estimates.
- MLT is available, but the required survey variance and ratio-estimation inputs are not fully implemented.
- Cross-level workforce and financial levels are absent.
- NIC code names and state names have not been locally resolved to descriptive labels.
- EDA does not establish causal effects of digital adoption.
- No GVA or financial performance measure was calculated.
