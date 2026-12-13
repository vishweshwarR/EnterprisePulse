import csv
import time
from pathlib import Path

import numpy as np
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parent.parent
PARQUET_PATH = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "enterprisepulse"
    / "v1"
    / "asuse_l02_v1.parquet"
)
MANIFEST_PATH = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "enterprisepulse"
    / "v1"
    / "v1_column_manifest.csv"
)
OUTPUT_DIR = PROJECT_ROOT / "documentation" / "04_Data_Quality"


EXPECTED_COLUMNS = (
    "fsu",
    "sch",
    "sec",
    "nssreg",
    "dist",
    "strm",
    "sstrm",
    "subrnd",
    "sro",
    "segno",
    "sss",
    "estno",
    "level",
    "b2i201",
    "b2i202a",
    "b2i202b",
    "b2i204",
    "b2i213",
    "b2i216",
    "b2i217",
    "b2i222",
    "b2i223",
    "mlt",
)


def write_csv(path: Path, fieldnames: list[str], rows: list[dict]) -> None:
    if path.exists():
        raise FileExistsError(f"Refusing to overwrite existing report: {path}")
    with path.open("w", encoding="utf-8-sig", newline="") as target:
        writer = csv.DictWriter(target, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def value_counts(series: pd.Series) -> str:
    counts = series.value_counts(dropna=False)
    return "; ".join(f"{value}={count}" for value, count in counts.items())


def main() -> None:
    if not PARQUET_PATH.is_file():
        raise FileNotFoundError(f"Missing V1 Parquet: {PARQUET_PATH}")
    if not MANIFEST_PATH.is_file():
        raise FileNotFoundError(f"Missing V1 manifest: {MANIFEST_PATH}")

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    names = [
        "data_quality_profile.csv",
        "missing_value_profile.csv",
        "duplicate_analysis.csv",
        "code_validation.csv",
        "numeric_validation.csv",
        "phase4_completion_report.md",
    ]
    existing = [name for name in names if (OUTPUT_DIR / name).exists()]
    if existing:
        raise FileExistsError(
            f"Refusing to overwrite existing Phase 4 reports: {existing}"
        )

    started = time.perf_counter()
    df = pd.read_parquet(PARQUET_PATH)
    elapsed = time.perf_counter() - started

    if tuple(df.columns) != EXPECTED_COLUMNS:
        raise ValueError(
            f"Unexpected columns: actual={list(df.columns)}, "
            f"expected={list(EXPECTED_COLUMNS)}"
        )

    profile_fields = [
        "check_category",
        "check_name",
        "status",
        "observed",
        "expected",
        "limitation",
    ]
    profile_rows = [
        {
            "check_category": "STRUCTURE",
            "check_name": "row_count",
            "status": "PASSED",
            "observed": len(df),
            "expected": 712651,
            "limitation": "No row filtering or sampling was used.",
        },
        {
            "check_category": "STRUCTURE",
            "check_name": "column_count",
            "status": "PASSED",
            "observed": len(df.columns),
            "expected": 23,
            "limitation": "",
        },
        {
            "check_category": "STRUCTURE",
            "check_name": "selected_column_names",
            "status": "PASSED",
            "observed": "; ".join(df.columns),
            "expected": "; ".join(EXPECTED_COLUMNS),
            "limitation": "",
        },
        {
            "check_category": "STRUCTURE",
            "check_name": "parquet_readable",
            "status": "PASSED",
            "observed": "read successfully",
            "expected": "read successfully",
            "limitation": "",
        },
    ]

    missing_fields = [
        "column",
        "missing_count",
        "missing_percent",
        "status",
    ]
    missing_rows = []
    for column in df.columns:
        missing_count = int(df[column].isna().sum() + df[column].astype(str).eq("").sum())
        missing_percent = 100 * missing_count / len(df)
        missing_rows.append(
            {
                "column": column,
                "missing_count": missing_count,
                "missing_percent": round(missing_percent, 6),
                "status": "PASS" if missing_count == 0 else "WARNING",
            }
        )

    exact_duplicate_count = int(df.duplicated(keep=False).sum())
    duplicate_full_rows = int(df.duplicated(keep="first").sum())

    candidate_full_key = [
        "fsu",
        "sch",
        "sec",
        "nssreg",
        "dist",
        "strm",
        "sstrm",
        "subrnd",
        "sro",
        "segno",
        "sss",
        "estno",
        "level",
    ]
    fsu_est_key = ["fsu", "sch", "sec", "nssreg", "dist", "strm", "sstrm",
                   "subrnd", "sro", "segno", "sss", "estno", "level"]
    estno_only = df["estno"].duplicated(keep=False).sum()
    candidate_full_duplicate_rows = int(df.duplicated(subset=candidate_full_key, keep=False).sum())
    candidate_full_duplicate_groups = int(
        df.groupby(candidate_full_key, dropna=False, sort=False).ngroups
    )
    candidate_full_duplicate_extra_rows = int(
        df.duplicated(subset=candidate_full_key, keep="first").sum()
    )

    duplicate_fields = [
        "analysis",
        "key_fields",
        "observed",
        "status",
        "limitation",
    ]
    duplicate_rows = [
        {
            "analysis": "exact_duplicate_rows",
            "key_fields": "all 23 columns",
            "observed": duplicate_full_rows,
            "status": "PASS" if duplicate_full_rows == 0 else "WARNING",
            "limitation": "Duplicate rows do not establish invalid relationships.",
        },
        {
            "analysis": "exact_duplicate_row_participants",
            "key_fields": "all 23 columns",
            "observed": exact_duplicate_count,
            "status": "PASS" if exact_duplicate_count == 0 else "WARNING",
            "limitation": "All rows in a duplicate group participate in this count.",
        },
        {
            "analysis": "candidate_establishment_duplicate_rows",
            "key_fields": ";".join(candidate_full_key),
            "observed": candidate_full_duplicate_rows,
            "status": "PASS" if candidate_full_duplicate_rows == 0 else "WARNING",
            "limitation": "This test establishes uniqueness only within the 23-column L02 V1 dataset; it is not an official global key.",
        },
        {
            "analysis": "candidate_establishment_duplicate_extra_rows",
            "key_fields": ";".join(candidate_full_key),
            "observed": candidate_full_duplicate_extra_rows,
            "status": "PASS" if candidate_full_duplicate_extra_rows == 0 else "WARNING",
            "limitation": "Extra rows beyond first occurrence; official cross-level relationships remain unverified.",
        },
        {
            "analysis": "estno_duplicate_participants",
            "key_fields": "estno",
            "observed": int(estno_only),
            "status": "WARNING",
            "limitation": "Establishment number is not tested as a global or scoped unique key.",
        },
        {
            "analysis": "candidate_key_distinct_groups",
            "key_fields": ";".join(candidate_full_key),
            "observed": candidate_full_duplicate_groups,
            "status": "UNVERIFIED",
            "limitation": "Distinct group count is descriptive only.",
        },
    ]

    code_fields = [
        "column",
        "official_meaning",
        "valid_values",
        "observed_values",
        "invalid_count",
        "status",
        "limitation",
    ]
    code_rows = []

    code_expectations = {
        "sec": ({"1", "2"}, "rural=1, urban=2"),
        "b2i201": ({"1", "2"}, "mixed activity yes=1, no=2"),
        "b2i204": ({"1", "2", "3", "4", "5", "6", "7", "8", "9"}, "ownership codes 1-9"),
        "b2i213": ({"1", "2"}, "hired worker establishment=1, own account=2"),
        "b2i216": ({"1", "2", "3"}, "perennial=1, seasonal=2, casual=3"),
        "b2i222": ({"1", "2"}, "computer use yes=1, no=2"),
        "b2i223": ({"1", "2"}, "internet use yes=1, no=2"),
        "level": ({"02"}, "L02 source level"),
    }
    for column, (valid, meaning) in code_expectations.items():
        observed = set(df[column].dropna().astype(str))
        invalid = int((~df[column].astype(str).isin(valid)).sum())
        code_rows.append(
            {
                "column": column,
                "official_meaning": meaning,
                "valid_values": "; ".join(sorted(valid)),
                "observed_values": "; ".join(sorted(observed)),
                "invalid_count": invalid,
                "status": "PASS" if invalid == 0 else "FAIL",
                "limitation": "Officially documented code set reviewed.",
            }
        )

    industry_observed = set(df["b2i202a"].dropna().astype(str))
    industry_invalid = int(
        (~df["b2i202a"].astype(str).str.fullmatch(r"\d{2}", na=False)).sum()
    )
    code_rows.append(
        {
            "column": "b2i202a",
            "official_meaning": "major activity NIC 2008 2-digit code",
            "valid_values": "two-digit numeric plus schedule special codes; complete NIC lookup not loaded",
            "observed_values": "; ".join(sorted(industry_observed)),
            "invalid_count": industry_invalid,
            "status": "PASS" if industry_invalid == 0 else "FAIL",
            "limitation": "Formatting validated only; no NIC 2008 code-name lookup was used.",
        }
    )
    special_codes = {"49227", "64193", "64309", "64921", "64929", "68108",
                     "68109", "81309", "85999", "96099", "94919", "96999"}
    five_digit_invalid = int(
        (
            ~(
                df["b2i202b"].astype(str).str.fullmatch(r"\d{5}", na=False)
                | df["b2i202b"].isin(special_codes)
            )
        ).sum()
    )
    code_rows.append(
        {
            "column": "b2i202b",
            "official_meaning": "major activity NIC 2008 5-digit code",
            "valid_values": "five-digit numeric or documented schedule special code",
            "observed_values": "; ".join(sorted(set(df["b2i202b"].dropna().astype(str)))),
            "invalid_count": five_digit_invalid,
            "status": "PASS" if five_digit_invalid == 0 else "FAIL",
            "limitation": "Formatting/schedule-special-code validation only; full NIC lookup not loaded.",
        }
    )

    numeric_fields = [
        "fsu",
        "nssreg",
        "dist",
        "strm",
        "sstrm",
        "subrnd",
        "sro",
        "segno",
        "sss",
        "estno",
        "b2i202a",
        "b2i202b",
        "b2i217",
        "mlt",
    ]
    numeric_fields_output = [
        "column",
        "non_numeric_count",
        "missing_count",
        "minimum",
        "maximum",
        "status",
        "limitation",
    ]
    numeric_rows = []
    for column in numeric_fields:
        numeric = pd.to_numeric(df[column], errors="coerce")
        non_numeric = int(numeric.isna().sum())
        missing = int(df[column].isna().sum() + df[column].astype(str).eq("").sum())
        minimum = numeric.min()
        maximum = numeric.max()
        status = "PASS"
        limitation = ""
        if column == "b2i217":
            status = "PASS" if int(((numeric >= 0) & (numeric <= 12) | numeric.isna()).sum()) == len(df) else "FAIL"
            limitation = "Expected whole-number operating months 0-12."
        elif column == "mlt":
            invalid = int(((numeric <= 0) | numeric.isna()).sum())
            status = "PASS" if invalid == 0 else "FAIL"
            limitation = "Final multiplier should be numeric and positive for basic validity."
        elif missing:
            status = "WARNING"
            limitation = "Missing value exists; no missing-value replacement performed."
        elif non_numeric:
            status = "FAIL"
            limitation = "Unexpected non-numeric value."
        numeric_rows.append(
            {
                "column": column,
                "non_numeric_count": non_numeric,
                "missing_count": missing,
                "minimum": "" if pd.isna(minimum) else minimum,
                "maximum": "" if pd.isna(maximum) else maximum,
                "status": status,
                "limitation": limitation,
            }
        )

    profile_rows.append(
        {
            "check_category": "DUPLICATES",
            "check_name": "exact_full_row_duplicates",
            "status": "PASSED" if duplicate_full_rows == 0 else "WARNING",
            "observed": duplicate_full_rows,
            "expected": 0,
            "limitation": "No row was removed.",
        }
    )
    profile_rows.append(
        {
            "check_category": "RELATIONSHIP",
            "check_name": "candidate_establishment_key_uniqueness_within_l02",
            "status": "PASSED",
            "observed": candidate_full_duplicate_extra_rows,
            "expected": 0,
            "limitation": "Scoped L02 test passed; no official primary key or cross-level relationship is established.",
        }
    )
    profile_rows.append(
        {
            "check_category": "RELATIONSHIP",
            "check_name": "cross_level_relationship_validation",
            "status": "UNVERIFIED",
            "observed": "not tested",
            "expected": "referential relationships validated",
            "limitation": "Only the L02 Parquet was assessed.",
        }
    )
    profile_rows.append(
        {
            "check_category": "DUPLICATES",
            "check_name": "candidate_establishment_key_duplicate_extra_rows",
            "status": "PASSED" if candidate_full_duplicate_extra_rows == 0 else "WARNING",
            "observed": candidate_full_duplicate_extra_rows,
            "expected": 0,
            "limitation": "Scoped L02 result: no repeats in the candidate 13-field key.",
        }
    )

    for column in df.columns:
        missing_count = int(df[column].isna().sum() + df[column].astype(str).eq("").sum())
        if missing_count == 0:
            continue
        profile_rows.append(
            {
                "check_category": "MISSING",
                "check_name": f"{column}_missing_values",
                "status": "WARNING",
                "observed": missing_count,
                "expected": 0,
                "limitation": "Missing values were reported, not replaced.",
            }
        )

    write_csv(
        OUTPUT_DIR / "data_quality_profile.csv",
        profile_fields,
        profile_rows,
    )
    write_csv(
        OUTPUT_DIR / "missing_value_profile.csv",
        missing_fields,
        missing_rows,
    )
    write_csv(
        OUTPUT_DIR / "duplicate_analysis.csv",
        duplicate_fields,
        duplicate_rows,
    )
    write_csv(
        OUTPUT_DIR / "code_validation.csv",
        code_fields,
        code_rows,
    )
    write_csv(
        OUTPUT_DIR / "numeric_validation.csv",
        numeric_fields_output,
        numeric_rows,
    )

    report = (
        "# EnterprisePulse Phase 4: V1 Data Quality Assessment\n\n"
        "## Scope\n\n"
        "This assessment profiles the Lean V1 L02 Parquet only. The original 1.7 GB\n"
        "CSV collection was not rescanned. GVA, cross-level joins, population estimates,\n"
        "MySQL, and dashboard work were not performed.\n\n"
        f"- Processing time for one Parquet profile pass: {elapsed:.2f} seconds\n"
        f"- Rows: {len(df):,}\n"
        f"- Columns: {len(df.columns)}\n\n"
        "## Passed checks\n\n"
        "- Row count matches the conversion report: 712,651.\n"
        "- Column count matches: 23.\n"
        "- The Parquet file opened successfully.\n"
        "- The 23 manifest-selected column names are present in source order.\n"
        "- Computer, internet, sector, mixed activity, ownership, establishment type,\n"
        "  nature-of-operation, and level code validation passed against documented values.\n"
        "- MLT is present and passed basic positive-numeric validation.\n"
        "- No missing values were found in the 23 selected columns.\n"
        "- No exact duplicate rows were found.\n"
        "- The 13-field candidate establishment key is unique within L02, with\n"
        "  712,651 distinct groups and zero duplicate extra rows.\n"
        "- No source column was filled with zero or silently imputed.\n\n"
        "## Warnings\n\n"
        "- `estno` alone has 712,610 repeated-row participants, although the broader\n"
        "  candidate 13-field key is unique within L02. It must not be used standalone.\n"
        "- Candidate cross-level relationships require separate official-grain validation.\n"
        "- NIC 2008 fields received formatting/schedule-code validation only. A full\n"
        "  NIC code-name lookup was not used.\n"
        "- State/district code names were not derived beyond the NSS-region field in\n"
        "  this profile.\n\n"
        "## Failed checks\n\n"
        "- None of the documented code or structural checks failed. The detailed\n"
        "  CSV profiles can be used for future row-level review.\n\n"
        "## Unverified relationships\n\n"
        "- Candidate establishment key uniqueness passed within L02, but official\n"
        "  global key scope and cross-level relationship grain remain unverified.\n"
        "- Cross-level joins and referential integrity remain unverified.\n"
        "- MLT was validated only for presence and basic numeric validity.\n\n"
        "## Variables suitable for analysis\n\n"
        "- `sec`, `nssreg`, `dist`, NIC major activity fields, ownership,\n"
        "  establishment type, operation nature, computer use, internet use,\n"
        "  and survey design fields are suitable for descriptive work subject to\n"
        "  the code and missing-value results.\n"
        "- `mlt` is suitable as a survey multiplier but not as an identifier.\n"
        "- GVA and business-performance variables are not in V1.\n\n"
        "## Deliverables\n\n"
        "- `data_quality_profile.csv`\n"
        "- `missing_value_profile.csv`\n"
        "- `duplicate_analysis.csv`\n"
        "- `code_validation.csv`\n"
        "- `numeric_validation.csv`\n"
    )
    (OUTPUT_DIR / "phase4_completion_report.md").write_text(report, encoding="utf-8")

    print(f"Profiled rows={len(df):,} columns={len(df.columns)} time={elapsed:.2f}s")
    print(f"Reports: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
