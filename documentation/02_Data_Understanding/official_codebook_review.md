# Official ASUSE 2025 Codebook Review

## Status and scope

**Task 4, Step 1 complete.** The official ASUSE 2025 Volume I and Volume II
manuals were located through the official MoSPI/NADA catalogue and reviewed
for digital-use codes, establishment characteristics, sector, reference
periods, workforce, GVA, and survey estimation.

The PDFs were read in memory from the official catalogue links. They were not
saved into the project. No respondent records were read, and no key,
uniqueness, relationship, missing-value, or financial-value tests were run.
This review does not authorize or perform Task 4, Step 2.

## Official sources

| Source | Official location | Review notes |
|---|---|---|
| ASUSE 2025, Volume I: *Instructions to Field Staff—Design, Concepts, Definitions and Procedure* | [Official related-materials page](https://microdata.gov.in/NADA/index.php/catalog/293/related-materials); [PDF](https://microdata.gov.in/NADA/index.php/catalog/293/download/4984) | 212 PDF pages. It provides definitions and instructions for survey items. |
| ASUSE 2025, Volume II: *Facsimile of Schedules LSU & ESU* | [Official related-materials page](https://microdata.gov.in/NADA/index.php/catalog/293/related-materials); [PDF](https://microdata.gov.in/NADA/index.php/catalog/293/download/4985) | 38 PDF pages. It provides the actual LSU and ESU questionnaire schedules and printed response codes. |
| ASUSE 2025 catalogue and DDI | [Catalogue](https://microdata.gov.in/NADA/index.php/catalog/293); [DDI export](https://microdata.gov.in/NADA/index.php/metadata/export/293/ddi) | The DDI supplies variable names and labels, but omits some value-code labels that the manuals provide. |
| Local README | [`README_ASUSE_2025.docx`](../01_Data_Acquisition/README_ASUSE_2025.docx) | Lists both volumes, gives the annual GVA derivation, state-code note, and final multiplier guidance. The GVA section is cited by its heading because it is a DOCX section, not a paginated manual. |
| Local layout workbook | [`NSS_ASUSE_2025_Layout_mult_post.xlsx`](../01_Data_Acquisition/NSS_ASUSE_2025_Layout_mult_post.xlsx) | `Data Layout ASUSE 2025`, `layout`, and `State Code` sheets connect the public-use fields to schedule items. Examples include `Sector` at Data Layout row 35, items 222/223 at rows 69–70, item 216 at row 63, item 265 at row 125, and worker total at row 265. |
| Local estimation procedure | [`ASUSE_2025_Estimation_Procedure.pdf`](../01_Data_Acquisition/ASUSE_2025_Estimation_Procedure.pdf) | Pages 12–17 cover multipliers, annual estimation, ratios, variance/RSE, and special cases. It does not resolve the GVA wording conflict described below. |

The two manuals were absent from the local `documentation` directory when
checked. Their official online availability is verified; a separate
publication date or edition number was not established in this review.

## Verified definitions and codes

### Sector and rural/urban classification

Volume II, PDF page 2, Schedule LSU item 3, explicitly defines **rural = 1**
and **urban = 2**. The workbook maps the shared `sector` field to this LSU
item (Data Layout sheet row 35). Therefore `sec` is a documented rural/urban
classification field, not a confirmed unique identifier. Actual values and
cross-level consistency remain untested.

Do not substitute the separate ESU item 212, “location of the establishment
(code),” for `sec`: the schedule page reviewed does not supply item 212's
code meanings.

### Digital adoption and ICT

- Volume II, PDF page 19 (printed `Schedule ESU: 4`), items 222 and 223,
  says computer use and internet use in the last 365 days are coded **yes =
  1, no = 2**.
- Volume I, PDF page 101 (printed page 98), sections 3.4.5.20–3.4.5.21,
  defines these questions. A computer includes tablets but excludes
  smartphones and devices whose primary purpose is telephony. Only use for
  the establishment's activity counts. Internet use is not limited to
  access through a computer; it may be through a phone or another device.
  Personal use by an owner or partner alone is not establishment use.
- Volume II, PDF page 36 (printed `Schedule ESU: 21`), Block 13, makes the
  ICT block conditional on item 222 or 223 being 1. Items 1301–1309,
  1311–1319, and 1321–1324 use the schedule's yes/no codes **1/2**. Their
  reference periods differ: some ask “as on the date of survey,” while
  others ask about the last 365 days.
- Items 1325 and 1326 are numeric average-person counts for workers routinely
  using computers or the internet at work during the last 365 days; they are
  not yes/no response codes.

These are definitions from the manuals, not findings about the values or
completeness of the CSV records. Keep indicators with different reference
periods distinct.

### Establishment characteristics and activity

- Volume II, PDF page 18 (printed `Schedule ESU: 3`), item 201 uses **yes =
  1, no = 2** for mixed activity. Items 202a/202b record major activity at
  two- and five-digit detail under NIC 2008; the schedule also prints selected
  special activity codes. A complete NIC 2008 code-to-description lookup is
  still needed for detailed industry labels.
- Volume I, PDF page 95 (printed page 92), section 3.4.5.4, defines item 204
  ownership codes: 1–3 are proprietary ownership by a male, female, or
  transgender owner (also applied to the HUF head); 4–5 are partnerships
  within or across households; 6 is self-help group; 7 is society/trust/
  club/association/body of individuals/membership organization; 8 is
  cooperative; 9 is other covered types. Items 205–208 are collected only
  for item 204 codes 1–5.
- Volume II, PDF page 18, item 209 codes non-profit status: 1 means a
  non-profit institution whose major receipts come from donations/grants; 2
  means a non-profit whose major receipts do not come from donations/grants;
  3 means no. Item 210 is applicable for item 209 code 1 and uses yes = 1,
  no = 2.
- Volume II, PDF page 18, item 213 defines establishment type as hired worker
  establishment = 1 and own-account establishment = 2.
- Volume II, PDF page 18, item 216 defines nature of operation as perennial
  = 1, seasonal = 2, casual = 3. Volume I, PDF page 100 (printed page 97),
  section 3.4.5.14, further defines these categories and the 30-day concept
  for casual operation. Item 217 is the numeric number of operating months
  during the last 365 days.

The manuals resolve these cited items only. Code lists for every business,
registration, location, and administrative field have not been exhaustively
reviewed.

### Financial reference period

Volume II, PDF page 21 (printed `Schedule ESU: 6`), item 265 records the
reference period for Blocks 3–14:

| Code | Schedule definition |
|---:|---|
| 1 | Last 30 days |
| 2 | Last calendar month |
| 3 | Last 30 days/last calendar month with closure |
| 4 | Last accounting year, FY 2023–24, with data collected from audited books |

For code 3, item 266 records closure days. For code 4, item 267 records the
number of months in the accounting period. These schedule definitions do not
establish which codes or values occur in the CSV records.

### GVA and financial item references

The local README section **“Formulae for Calculation of Annual GVA in ASUSE
2025”** defines annual GVA as annual output less annual input and provides
item-based annualization rules. It uses item 209 and NIC item 202b to
distinguish market from non-market establishments, and item 939 for
non-market total emoluments. The Task 3.5 report contains the README's
formula-item lists; those item/value rows have not been checked in the
records.

There is a material source inconsistency about subtraction direction:

- Volume I, PDF page 132 (printed page 129), section 3.4.12.8, says item 769
  GVA is obtained by deducting total output (item 766) from total input
  (item 765). That wording means input minus output.
- Volume II, PDF page 33 (printed `Schedule ESU: 18`), gives item 769 as
  item 766 minus item 765 (output minus input), matching the README's annual
  GVA definition.
- For non-market establishments, Volume I, PDF page 133 (printed page 130),
  section 3.4.13.5, likewise says to deduct output (item 774) from input
  (item 773). Volume II, PDF page 34 (printed `Schedule ESU: 19`), defines
  output as item 772 plus item 773 and item 779 as item 774 minus item 773.
  This schedule equation also yields output minus input and agrees with the
  README's direction.

The official schedule equations and README agree with each other, but the
Volume I prose reverses the subtraction wording for both items 769 and 779.
Do not calculate or publish GVA until this discrepancy has been acknowledged
and the intended direction is confirmed from an authoritative clarification
or the responsible official source.

Volume II, PDF page 34, item 939 is total emoluments (items 909 + 919 + 929).
Its footnote says the value is a monthly average for oral reporting and an
accounting-year total when taken from audited books. This distinction must be
preserved when later checking reference-period alignment.

### Workforce definition and item 789 discrepancy

Volume I, PDF pages 133–134 (printed pages 130–131), section 3.4.14.1,
defines workers to include persons on the establishment's payroll and under
its direct supervision, working owners, unpaid family members assisting in
the activity, and engaged helpers/apprentices/interns. It treats a worker as
a position rather than counting a replacement as a second person. It also
defines full-time status using more than half of the establishment's normal
working hours.

The worker-total instructions conflict:

- Volume II, PDF page 33 (printed `Schedule ESU: 18`), lists items 781–785
  (working owner, formal hired, informal hired, unpaid family, and other
  workers) but labels item 789 as the total of items **781–786**. No item
  786 is printed in that list.
- Volume I, PDF page 137 (printed page 134), section 3.4.14.2.10, says item
  789 totals items **781–785**.

The public-use candidate `b8c9` is labelled “Average number of workers:
Total,” but the item 786 discrepancy must be resolved before treating it as
a validated denominator for GVA per worker. No worker values were inspected.

## Survey weights and estimation

The README identifies `MLT` as the multiplier, gives **Final Weight = MLT /
100**, and says the posted multiplier is for annual estimates. The local
estimation-procedure PDF, pages 12–17, documents multiplier construction,
annual estimation, ratio estimation, and variance/RSE procedures. `mlt` is
not an identifier. No weights, population estimates, standard errors, or
confidence intervals were calculated in this step.

## Remaining gaps

1. The GVA subtraction direction in Volume I prose conflicts with both
   schedule equations and the README. Obtain an authoritative clarification
   before calculating GVA.
2. Resolve the item 789 total's 781–786 versus 781–785 discrepancy before
   validating the workforce denominator.
3. Use an official NIC 2008 classification lookup for detailed industry
   labels. The schedule includes activity codes but is not a complete
   industry-code dictionary.
4. Item 212's establishment-location code meanings and other unreviewed
   response-code dictionaries remain unverified.
5. No CSV data values have been tested. Presence, code validity, missingness,
   key uniqueness, cross-level coverage, relationship cardinality, and
   annual-GVA input completeness all remain for a later approved step.

## Step 1 validation and boundary

- Both manuals were found on the official NADA catalogue and their PDF page
  counts were verified.
- The cited codes and definitions above were checked against the schedule
  pages and/or instruction sections named above.
- Earlier statements that the core digital response codes and rural/urban
  `sec` codes were unknown are superseded by this review.
- The two identified manual discrepancies are preserved as unresolved; they
  were not silently corrected.
- No CSV records were read; no row counts, joins, key tests, GVA calculations,
  or warehouse work were performed.

**Stop point:** Task 4 Step 1 only. Await approval before Task 4 Step 2.
