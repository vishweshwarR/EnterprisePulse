# Phase 2, Task 3.5 — Analytical Feasibility Report

## Status

**Documentation-based review complete, with record-level checks still required.**
The evidence supports a documented method for deriving annual GVA, but does
not yet certify that every required item-code row is present and usable in the
CSV records. No raw survey records were read for this review. No cleaning,
transformation, join, database design, or final analytical calculation was
performed.

The findings concern the sampled **establishment** unit. They do not support
causal claims: this is observational survey analysis.

## Methods and sources

- Reviewed the existing Phase 2 variable crosswalk, level inventory,
  relationship notes, and 141 research-variable candidates.
- Matched relevant fields to the official DDI and the workbook's `Data Layout
  ASUSE 2025`, `layout`, and `State Code` sheets. The cited workbook row
  numbers are evidence locations, not CSV row numbers.
- Re-read the README sections on annual GVA, annual turnover, annual
  multipliers, state-code derivation, and the ESU data files.
- Reviewed the official estimation procedure's annual estimates, multiplier,
  ratio-estimation, variance, and special-case sections (pp. 12-17).
- The estimation-procedure PDF did not supply the GVA definition found in the
  README. The README is the official source for the GVA formula reviewed here.

## A. Financial variables and GVA

### What the data structure documents

The mapped financial levels use generic item-number/value fields. Relevant
level-specific headers and their documented meanings are:

| Level / block | CSV headers | Workbook/DDI description | GVA relevance established by documentation |
|---|---|---|---|
| L04 / Block 3 | `b3c2`, `b3c3`, `b3c4` | Item number, 3-digit product code, value (Rs.) | README's annual GVA formula uses item-coded terms from the financial blocks; each record's item code and value still need validation. |
| L05 / Block 4 | `b4c2`, `b4c3` | Item number, value (Rs.) | Same item-level qualification. |
| L06 / Block 5 | `b5c2`, `b5c3`, `b5c4` | Item number, 3-digit product code, value (Rs.) | Same item-level qualification. |
| L07 / Block 6 | `b6c2`, `b6c3` | Item number, value (Rs.) | Same item-level qualification. |
| L08 / Blocks 7.1 and 7.2 | `b7pt1b7pt2c2`, `b7pt1b7pt2c3` | Item number, value (Rs.) | Same item-level qualification. README identifies item 760 as a percentage in its turnover adjustment; do not treat every generic value as rupees. |
| L10 / Block 9 | `b9c2`, `b8c3` | Item number, value (Rs.) | README identifies item 939 (total emoluments) in its non-market-establishment GVA method. The level-scoped CSV header `b8c3` is the mapped value field here; it is not the L09 worker-count field with the same header. |
| L11 / Block 10 | `b10c3`-`b10c6` | Owned/hired asset market values, net additions, rent payable | These are asset/rent measures; the reviewed GVA formula does not identify these generic fields as a complete GVA measure. README also refers to selected asset items for investment estimation. |
| L12 / Block 11 | `b11c3`, `b11c4` | Amount outstanding and interest payable | Not identified as GVA formula components in the reviewed README section. |
| L13 / Block 11.1 | `b11pt1c2`, `b11pt1c3` | Item number and amount (Rs.) | Generic amount fields; no GVA role established by the reviewed formula. |
| L14 / Block 12 | `b12c2`, `b12c3` | Item number and value (Rs.) | Generic value fields; no GVA role established by the reviewed formula. |
| L16 / Block 14 | `b14c2`, `b14c3` | Item number and amount (Rs.) | Generic amount fields; no GVA role established by the reviewed formula. |

This distinction matters: the official GVA method is item-specific. A generic
`Value (Rs.)` label is not enough to assign a business concept to each row,
and matching a field's position to a formula term would not prove the
item-code mapping.

### What the official GVA method says

The README section **“Formulae for Calculation of Annual GVA in ASUSE 2025”**
defines annual GVA as annual output less annual input. It provides separate
item-based formulae for market and non-market establishments and directs
annualization according to the reference period:

- The market/non-market distinction is made using the README's stated
  conditions involving item 209 and the five-digit NIC item 202b. Item 209 is
  labelled “Whether non-profit institution?”; the code meaning for item 202b
  must be interpreted using an official NIC code list, not inferred here.
- For monthly observations, annualization uses 12 months for the stated
  perennial-operation case, or the reported number of operating months
  (`item 217`) for the seasonal/casual case.
- For the annual-reference-period case, the README specifies its annual
  formula path. The workbook/DDI label for item 265 is “Type of reference
  period for blocks 3-14”; the full response-code dictionary still needs
  verification.
- For non-market establishments, the README's output method uses the stated
  annual input and total emoluments (item 939), with the applicable
  annualization.
- The README notes that trade margins and land/building-related margins are
  included in output; those formula adjustments must not be dropped.

The README's **market-establishment formula item identifiers** are listed
here to make the required record checks concrete; these are formula terms,
not descriptions of individual questionnaire questions:

- Annual-output terms: `306, 319, 431, 556, 569, 589, 599, 609, 619, 639,
  649, 659, 664, 669, 679, 699, 719, 729, 73Z, 749, 761, 762, 763, 764`.
- Annual-input terms: `306, 309, 339, 349, 359, 389, 399, 407, 419, 431,
  439, 459, 479, 499, 509, 50Z, 543, 549`.
- Non-market output additionally uses item `939` (total emoluments) in the
  stated method.

The workbook maps Blocks 3-7 to the item/value fields in Levels 04-08 and
Block 9 to Level 10. These mappings identify where to look for the
item-coded values, not proof that every listed item occurs in the CSV records.
The separate turnover adjustment's item `760` is a percentage and is **not**
part of the GVA item lists above.

The README's separate annual-turnover method is **not** GVA. Turnover is not
intermediate consumption-adjusted value added, and item 760 is an export
percentage in that method. Do not use turnover as a synonym for output, GVA,
or labor productivity.

### GVA classification

**B — Calculable only after documented derivation.** An official formula and
annualization rules exist, but GVA is not a single documented CSV column.
The level structure supplies item-number/value fields for the relevant
blocks. The exact item-coded records, value scaling, missingness, and
reference-period cases have not been checked in the actual data, so
record-level calculability is **not yet certified**. This answer should not
be upgraded to A (directly available) or presented as a completed GVA
calculation.

## B. Workforce and GVA per worker

Level 09 / Block 8 has average worker-count fields by full-time/part-time
status and sex (`b8c3`-`b8c8`) and a documented total field, `b8c9`
(`Workers_Total`), labelled **“Average number of workers: Total.”** It is a
plausible denominator candidate, not yet a validated denominator for annual
GVA.

Before calling the ratio “GVA per worker,” verify the workforce reference
period and population coverage against the annualized GVA; confirm whether
the total includes working owners and unpaid workers; inspect zeros, blanks,
and invalid values; and validate the cross-level establishment key. Do not
divide by zero or silently impute missing workforce. Report the affected
counts and exclusions. If the denominator is valid, label the measure
precisely (for example, **annual GVA per average worker**).

For group-level population comparisons, the official ratio-estimation method
should be followed. A ratio of weighted GVA totals to weighted worker totals
is a different estimand from an unweighted mean of unit-level GVA/worker
ratios; the report must state which estimator is used.

## C. Digital-adoption feasibility

- Level 02 item 222 (`b2i222`) asks about computer use during the last 365
  days; item 223 (`b2i223`) asks about internet use during the last 365 days.
- Level 15 includes web/intranet presence, online sales and purchases,
  connection types, internet purposes, and worker-use indicators. Some are
  “as on the date of survey,” while others cover the last 365 days. They must
  not be combined without preserving their different reference periods.
- The DDI omits value labels for the core fields, but the official Volume II
  schedule provides the response codes: yes = 1, no = 2 for items 222 and
  223 (PDF p. 19, Schedule ESU:4). Volume I defines the questions (PDF p.
  101, printed p. 98). Selected Level 15 ICT items are also coded yes = 1,
  no = 2; items 1325/1326 are numeric average-person counts, not binary
  codes (Volume II PDF p. 36, Schedule ESU:21).
- The Level 02 and Level 15 indicators have not been joined to financial
  outcomes. Their common headers are only candidate key components; matching
  and cardinality remain untested.

Thus, the existence and core response-code meanings of the digital-use
questions are verified. A digital-adoption-versus-productivity estimate is
still pending record-value, key, and cross-level relationship validation.

## D. Industry, geography, and establishment characteristics

- **Industry:** Level 02 provides major activity NIC 2008 codes at two and
  five digits (`b2i202a`, `b2i202b`), and conditional minor-activity codes
  for mixed activity (`b2i203a`, `b2i203b`). Use an official NIC 2008 lookup
  and keep major/minor activity distinct.
- **State:** The README says the first two digits of `nssreg` yield the state
  code, and the workbook has a `State Code` sheet. This is documented, but
  actual data values and edge cases have not been checked. The README warns
  that NSS-region and district codes must be imported as strings to preserve
  leading zeros.
- **Rural/urban:** `sec` is labelled “Sector” in the DDI. Volume II, PDF p.
  2, Schedule LSU item 3, defines rural = 1 and urban = 2; the workbook maps
  the shared `sector` field to that item (Data Layout row 35). The mapping is
  documented, but actual values and consistency across levels have not been
  tested. The separate ESU item 212 establishment-location code remains
  unresolved.
- **District:** `dist` is labelled District, but a district-code lookup and
  record-value validation remain outstanding.
- **Enterprise characteristics:** Activity, ownership, registration and
  operating-characteristic fields exist in the mapped levels, but their
  response-code meanings must be checked before interpreting groups.

The README describes these as ESU unit-level files and, in its MSME
discussion, notes use of establishment-level data. Accordingly, results must
be described as establishment-level unless an official enterprise
aggregation rule is established.

## E. Multipliers and estimation

The README says the unit-level data include a final annual multiplier and
defines **Final Weight = MLT / 100**. It directs users to use this for annual
estimates. The `mlt` field appears in all 16 levels, but it is a weight, not
a join key or a business characteristic. Apply the final weight once per
validated sampled establishment after resolving the level/item structure;
do not sum repeated item rows or apply the weight once per repeated level.

The estimation-procedure PDF (pp. 12-17) describes the official
quarterly-to-annual estimation and variance/RSE approach. Its method should
govern weighted totals, ratios, and any uncertainty estimates. The PDF's
method description does not establish that every required design-count or
quarterly input is present in the downloaded CSV files. Design-based standard
errors and confidence intervals therefore remain pending until the required
inputs are inventoried and validated.

No population estimates, weighted proportions, GVA figures, or significance
tests were calculated in this review.

## Feasibility matrix

See [`research_feasibility_matrix.csv`](./research_feasibility_matrix.csv)
for each research question, status, candidate fields, estimator/weight notes,
limitations, and source evidence.

### Overall assessment

| Research component | Assessment |
|---|---|
| Computer/internet-use indicators exist | Verified by official labels and official yes/no codes (1/2); actual CSV values remain unchecked. |
| Detailed ICT indicators exist | Verified by official labels and schedule yes/no codes for the applicable items; preserve item-specific reference periods. Items 1325/1326 are counts. |
| Annual GVA method exists | Verified in README; GVA is derived, not a direct field. Classification B, subject to item-row and period checks. |
| Workforce denominator exists | Average total workers is documented; period, coverage, and zero/missing treatment need validation. |
| GVA per worker | Plausible but not yet certified because numerator/denominator alignment and linkage are unverified. |
| State-level analysis | Supported by README's NSS-region derivation and the workbook lookup, subject to record validation. |
| Rural/urban comparison | Rural = 1 and urban = 2 for `sec` are officially documented; record values and cross-level consistency remain unchecked. |
| Weighted annual estimates | Supported by the posted final multiplier and README; use the official estimator. |
| Design-based uncertainty | Not yet certified; availability of all variance inputs is unknown. |
| Causal effect of digital adoption | Not supported by this observational survey design. |

## Corrections to earlier Phase 2 notes

The earlier Task 3 notes said that no GVA formula had been verified. That
statement was based on variable labels and was incomplete. The README's
official annual GVA section was subsequently reviewed and does define the
formula and reference-period rules. The corrected conclusion is: **a
documented derivation exists, but record-level formula inputs and GVA per
worker are not yet validated.** The related stale statements in
[`level_relationship_notes.md`](./level_relationship_notes.md),
[`task3_completion_report.md`](./task3_completion_report.md), and the
financial-candidate limitations have been updated to reflect this evidence.

## Required follow-up before Phase 3 analysis

1. Resolve the source conflicts documented in
   [`official_codebook_review.md`](./official_codebook_review.md): Volume I's
   GVA prose reverses the subtraction direction shown by the schedules and
   README, and the item 789 worker-total range differs between Volume I and
   Volume II. Do not calculate GVA or validate the worker denominator until
   these are addressed.
2. Use an official NIC 2008 lookup for industry labels and resolve item 212's
   establishment-location codes before interpreting those fields.
3. Plan a bounded, chunk-based check of the item codes required by the
   README GVA formula, including item 939 and the applicable reference-period
   cases. If using the separate turnover method, separately verify item 760's
   percentage scaling. Preserve source files.
4. Validate a sampled-establishment key, cross-level coverage, cardinality,
   and multiplier consistency before linking outcomes and digital indicators.
5. Inspect worker-value quality and whether it measures the denominator
   population and period needed for annual GVA per worker.
6. Inventory all required variance inputs before reporting standard errors.

These are prerequisites for record-level validation, not permission to
transform or load data. No Phase 3 data-quality scan or SQL work was started.
