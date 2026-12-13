import csv
import re
from pathlib import Path

import pandas as pd
from openpyxl import load_workbook


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data" / "raw" / "CSV_ASUSE2025"
LAYOUT_PATH = (
    PROJECT_ROOT
    / "documentation"
    / "NSS_ASUSE_2025_Layout_mult_post.xlsx"
)
PHASE2_DIR = PROJECT_ROOT / "documentation" / "02_Data_Understanding"


def get_level_number(value: object) -> int | None:
    match = re.search(r"l0*(\d+)$", str(value).strip(), re.IGNORECASE)
    return int(match.group(1)) if match else None


def main() -> None:
    if not DATA_DIR.is_dir():
        raise FileNotFoundError(f"CSV data folder not found: {DATA_DIR}")
    if not LAYOUT_PATH.is_file():
        raise FileNotFoundError(f"Layout workbook not found: {LAYOUT_PATH}")

    workbook = load_workbook(LAYOUT_PATH, read_only=True, data_only=True)
    if "layout" not in workbook.sheetnames:
        raise ValueError(
            f"Expected worksheet 'layout'; found: {workbook.sheetnames}"
        )
    if not any(
        sheet.title.strip().lower().startswith("data layout")
        for sheet in workbook.worksheets
    ):
        raise ValueError("Could not find the official data-layout worksheet.")

    layout_df = pd.read_excel(
        LAYOUT_PATH,
        sheet_name="layout",
        dtype="string",
        engine="openpyxl",
    )
    required_columns = {"level", "var_name"}
    missing_columns = required_columns.difference(layout_df.columns)
    if missing_columns:
        raise ValueError(
            f"Layout worksheet is missing required columns: "
            f"{sorted(missing_columns)}"
        )

    layout_df = layout_df.dropna(subset=["level", "var_name"]).copy()
    layout_df["level_number"] = layout_df["level"].map(get_level_number)
    if layout_df["level_number"].isna().any():
        values = layout_df.loc[
            layout_df["level_number"].isna(), "level"
        ].drop_duplicates()
        raise ValueError(
            "Could not identify level numbers for layout values: "
            + ", ".join(values.astype(str))
        )

    data_sheet = next(
        sheet
        for sheet in workbook.worksheets
        if sheet.title.strip().lower().startswith("data layout")
    )
    level_headings: dict[int, str] = {}
    heading_pattern = re.compile(
        r"\bLEVEL\s*[-–]\s*0*(\d+)\b", re.IGNORECASE
    )
    for row in data_sheet.iter_rows(values_only=True):
        for value in row:
            if isinstance(value, str):
                match = heading_pattern.search(value)
                if match:
                    level_headings[int(match.group(1))] = value.strip()

    expected_names = [f"asuseL{number}.csv" for number in range(1, 17)]
    csv_paths = sorted(
        path for path in DATA_DIR.rglob("*.csv") if path.is_file()
    )
    files_by_name: dict[str, list[Path]] = {}
    for path in csv_paths:
        files_by_name.setdefault(path.name, []).append(path)

    missing_files = [
        name for name in expected_names if name not in files_by_name
    ]
    duplicate_files = {
        name: paths
        for name, paths in files_by_name.items()
        if name in expected_names and len(paths) > 1
    }
    unexpected_files = [
        path for path in csv_paths if path.name not in expected_names
    ]

    print("ENTERPRISEPULSE - LEVEL INVENTORY AND HEADER CHECK")
    print("=" * 58)
    print("CSV records are not loaded; only each file's header is read.")
    print(f"Expected CSV files: {len(expected_names)}")
    print(f"Found CSV files:    {len(csv_paths)}")
    print(f"Missing files:      {missing_files or 'None'}")
    print(
        "Duplicate expected filenames:",
        {
            name: [str(path) for path in paths]
            for name, paths in duplicate_files.items()
        }
        or "None",
    )
    print(
        "Unexpected CSV files:",
        [str(path) for path in unexpected_files] or "None",
    )

    if missing_files or duplicate_files:
        print("Header comparison not run: expected files are missing or ambiguous.")
        raise SystemExit(1)

    inventory_rows = []
    reconciliation_rows = []

    for number in range(1, 17):
        level_name = f"asuse_2025_esu_l{number:02d}"
        official = (
            layout_df.loc[
                layout_df["level_number"] == number, "var_name"
            ]
            .astype(str)
            .str.strip()
            .tolist()
        )
        csv_path = files_by_name[f"asuseL{number}.csv"][0]
        csv_headers = pd.read_csv(csv_path, nrows=0, dtype="string").columns
        actual = [str(column).strip() for column in csv_headers]
        official_set = set(official)
        actual_set = set(actual)
        missing_variables = [
            variable for variable in official if variable not in actual_set
        ]
        extra_variables = [
            variable for variable in actual if variable not in official_set
        ]
        exact_match_count = sum(
            1 for variable in actual if variable in official_set
        )
        heading = level_headings.get(
            number, "UNVERIFIED: not found in workbook"
        )
        if len(official) == len(actual) and not missing_variables:
            comparison_status = "EXACT_NAME_MATCH"
        elif len(official) == len(actual):
            comparison_status = "SAME_COUNT_NAMES_UNRESOLVED"
        else:
            comparison_status = "COLUMN_COUNT_MISMATCH"

        print(f"\n--- Level {number:02d} ({csv_path.name}) ---")
        print("Official layout heading:", heading)
        print(f"Layout level identifier: {level_name}")
        print(f"Official variable count: {len(official)}")
        print(f"CSV header count:       {len(actual)}")
        print(f"Exact-name matches:     {exact_match_count}")
        print(f"Exact-name status:      {comparison_status}")

        inventory_rows.append(
            {
                "level": number,
                "csv_file": csv_path.relative_to(PROJECT_ROOT).as_posix(),
                "official_layout_level": level_name,
                "official_layout_heading": heading,
                "official_variable_count": len(official),
                "csv_header_count": len(actual),
                "exact_name_match_count": exact_match_count,
                "official_names_not_found_exactly": ";".join(
                    missing_variables
                ),
                "csv_names_not_found_exactly": ";".join(extra_variables),
                "comparison_status": comparison_status,
                "official_source": (
                    "NSS_ASUSE_2025_Layout_mult_post.xlsx: "
                    "layout and Data Layout ASUSE 2025 worksheets"
                ),
            }
        )

        for position in range(max(len(official), len(actual))):
            official_name = (
                official[position] if position < len(official) else ""
            )
            csv_name = actual[position] if position < len(actual) else ""
            if official_name and csv_name and official_name == csv_name:
                status = "EXACT_NAME_MATCH"
            elif official_name and csv_name:
                status = "UNVERIFIED_POSITIONAL_NAME_DIFFERENCE"
            elif official_name:
                status = "OFFICIAL_NAME_NOT_FOUND_EXACTLY"
            else:
                status = "ADDITIONAL_CSV_HEADER"
            reconciliation_rows.append(
                {
                    "level": number,
                    "csv_file": csv_path.relative_to(PROJECT_ROOT).as_posix(),
                    "observed_order_position": position + 1,
                    "official_layout_name": official_name,
                    "csv_header_name": csv_name,
                    "comparison_status": status,
                    "semantic_mapping_verified": (
                        "YES"
                        if status == "EXACT_NAME_MATCH"
                        else "NO"
                    ),
                    "source_note": (
                        "Names are paired by observed order only; "
                        "non-identical pairs are unverified."
                    ),
                }
            )

    PHASE2_DIR.mkdir(parents=True, exist_ok=True)
    reports = {
        PHASE2_DIR / "level_variable_inventory.csv": inventory_rows,
        PHASE2_DIR / "header_reconciliation.csv": reconciliation_rows,
    }
    for report_path, rows in reports.items():
        if report_path.exists():
            print(f"Report not overwritten because it already exists: {report_path}")
            continue
        with report_path.open("w", encoding="utf-8-sig", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=rows[0].keys())
            writer.writeheader()
            writer.writerows(rows)
        print(f"Created report: {report_path.relative_to(PROJECT_ROOT)}")

    workbook.close()


if __name__ == "__main__":
    main()
