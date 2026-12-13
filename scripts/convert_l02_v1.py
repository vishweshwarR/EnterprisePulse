import csv
import hashlib
import time
from pathlib import Path

import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq


PROJECT_ROOT = Path(__file__).resolve().parent.parent
SOURCE_PATH = (
    PROJECT_ROOT
    / "data"
    / "raw"
    / "CSV_ASUSE2025"
    / "CSV_ASUSE2025"
    / "asuseL2.csv"
)
INVENTORY_PATH = (
    PROJECT_ROOT
    / "documentation"
    / "02_Data_Understanding"
    / "level_inventory.csv"
)
OUTPUT_DIR = PROJECT_ROOT / "data" / "processed" / "enterprisepulse" / "v1"
OUTPUT_PATH = OUTPUT_DIR / "asuse_l02_v1.parquet"
MANIFEST_PATH = OUTPUT_DIR / "v1_column_manifest.csv"
REPORT_PATH = OUTPUT_DIR / "v1_conversion_report.md"
HASH_PATH = (
    PROJECT_ROOT
    / "documentation"
    / "03_Data_Processing"
    / "v1"
    / "raw_source_hashes.csv"
)
CHUNK_SIZE = 25_000

SELECTED_HEADERS = (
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


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as source:
        for chunk in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def load_inventory_rows() -> dict[str, dict[str, str]]:
    if not INVENTORY_PATH.is_file():
        raise FileNotFoundError(f"Missing inventory: {INVENTORY_PATH}")
    with INVENTORY_PATH.open("r", encoding="utf-8-sig", newline="") as source:
        rows = list(csv.DictReader(source))
    selected = {
        row["csv_header"]: row
        for row in rows
        if str(row["level"]).lstrip("0") == "2"
        and row["csv_header"] in SELECTED_HEADERS
    }
    missing = set(SELECTED_HEADERS).difference(selected)
    if missing:
        raise ValueError(f"Selected L02 columns missing from inventory: {sorted(missing)}")
    return selected


def source_hash_before() -> str:
    if not SOURCE_PATH.is_file():
        raise FileNotFoundError(f"Missing source: {SOURCE_PATH}")
    if HASH_PATH.is_file():
        with HASH_PATH.open("r", encoding="utf-8-sig", newline="") as source:
            for row in csv.DictReader(source):
                if row["filename"] == SOURCE_PATH.name:
                    return row["sha256"]
    return sha256(SOURCE_PATH)


def main() -> None:
    if OUTPUT_PATH.exists() or MANIFEST_PATH.exists() or REPORT_PATH.exists():
        raise FileExistsError(
            "Refusing to overwrite existing L02 V1 outputs."
        )
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    inventory = load_inventory_rows()
    hash_before = source_hash_before()
    source_size = SOURCE_PATH.stat().st_size
    started = time.perf_counter()
    input_rows = 0
    writer = None

    try:
        chunks = pd.read_csv(
            SOURCE_PATH,
            dtype=str,
            keep_default_na=False,
            encoding="utf-8-sig",
            chunksize=CHUNK_SIZE,
            usecols=list(SELECTED_HEADERS),
        )
        for chunk in chunks:
            input_rows += len(chunk)
            table = pa.Table.from_pandas(chunk, preserve_index=False)
            if writer is None:
                writer = pq.ParquetWriter(
                    OUTPUT_PATH,
                    table.schema,
                    compression="zstd",
                )
            writer.write_table(table)
    finally:
        if writer is not None:
            writer.close()

    elapsed = time.perf_counter() - started
    parquet_file = pq.ParquetFile(OUTPUT_PATH)
    output_rows = parquet_file.metadata.num_rows
    if output_rows != input_rows:
        raise ValueError(
            f"Row count mismatch: input={input_rows}, output={output_rows}"
        )

    actual_columns = parquet_file.schema_arrow.names
    if tuple(actual_columns) != SELECTED_HEADERS:
        raise ValueError("Parquet column order or names do not match the manifest.")

    table = parquet_file.read(columns=["b2i222", "b2i223"])
    computer_codes = table.column("b2i222").to_pandas().value_counts(dropna=False).sort_index()
    internet_codes = table.column("b2i223").to_pandas().value_counts(dropna=False).sort_index()

    with MANIFEST_PATH.open("w", encoding="utf-8-sig", newline="") as target:
        fields = [
            "source_level",
            "source_filename",
            "original_csv_column",
            "official_variable_name",
            "official_description",
            "research_purpose",
            "mapping_status",
            "evidence_source",
            "evidence_location",
        ]
        writer = csv.DictWriter(target, fieldnames=fields)
        writer.writeheader()
        for header in SELECTED_HEADERS:
            row = inventory[header]
            purpose = "Mandatory V1 identifier/design field."
            if header == "sec":
                purpose = "Rural/urban classification: rural=1, urban=2."
            elif header == "nssreg":
                purpose = "State derivation and NSS-region geography."
            elif header == "dist":
                purpose = "District geography."
            elif header == "b2i201":
                purpose = "Mixed-activity classification."
            elif header in {"b2i202a", "b2i202b"}:
                purpose = "Major industry/NIC 2008 classification."
            elif header == "b2i204":
                purpose = "Ownership category."
            elif header == "b2i213":
                purpose = "Hired-worker establishment versus own-account establishment."
            elif header == "b2i216":
                purpose = "Perennial, seasonal, or casual operation."
            elif header == "b2i217":
                purpose = "Months operated during the last 365 days."
            elif header == "b2i222":
                purpose = "Computer use: yes=1, no=2."
            elif header == "b2i223":
                purpose = "Internet use: yes=1, no=2."
            elif header == "mlt":
                purpose = "Survey multiplier/weight; not an identifier."
            writer.writerow(
                {
                    "source_level": row["level"],
                    "source_filename": row["csv_filename"],
                    "original_csv_column": header,
                    "official_variable_name": row["official_layout_variable"],
                    "official_description": row["official_description"],
                    "research_purpose": purpose,
                    "mapping_status": row["mapping_status"],
                    "evidence_source": row["evidence_source"],
                    "evidence_location": row["evidence_location"],
                }
            )

    hash_after = sha256(SOURCE_PATH)
    if hash_after != hash_before:
        raise ValueError("ASUSE L02 source hash changed during conversion.")
    output_size = OUTPUT_PATH.stat().st_size
    reduction = (1 - output_size / source_size) * 100
    computer_text = "; ".join(
        f"{str(code)}={count}" for code, count in computer_codes.items()
    )
    internet_text = "; ".join(
        f"{str(code)}={count}" for code, count in internet_codes.items()
    )

    report = (
        "# EnterprisePulse Fast Lean V1 Conversion Report\n\n"
        "## Status\n\n"
        "Completed successfully. The output contains Level 02 only. No joins,\n"
        "GVA calculations, population estimates, MySQL loading, or dashboard work\n"
        "was performed.\n\n"
        "## Source and output\n\n"
        f"- Source: `{SOURCE_PATH.relative_to(PROJECT_ROOT).as_posix()}`\n"
        f"- Source size: {source_size:,} bytes ({source_size / 1024 / 1024:.2f} MiB)\n"
        f"- Output: `{OUTPUT_PATH.relative_to(PROJECT_ROOT).as_posix()}`\n"
        f"- Output size: {output_size:,} bytes ({output_size / 1024 / 1024:.2f} MiB)\n"
        f"- Size reduction: {reduction:.2f}%\n"
        f"- Processing time: {elapsed:.2f} seconds\n\n"
        "## Row and column validation\n\n"
        f"- Input rows: {input_rows:,}\n"
        f"- Output rows: {output_rows:,}\n"
        f"- Selected columns: {len(SELECTED_HEADERS)}\n"
        "- Column names are the original L02 CSV headers.\n"
        "- MLT is retained and has not been used as an identifier.\n"
        "- All source records are retained; no random sampling or row filtering was used.\n\n"
        "## Digital codes\n\n"
        f"- Computer item 222 code counts: {computer_text}\n"
        f"- Internet item 223 code counts: {internet_text}\n"
        "- Official Volume II codes are 1=yes and 2=no.\n"
        "- The aggregate counts only confirm output code preservation; they are not estimates.\n\n"
        "## Source integrity\n\n"
        f"- SHA-256 before: `{hash_before}`\n"
        f"- SHA-256 after: `{hash_after}`\n"
        "- Source hash unchanged.\n\n"
        "## Limitations\n\n"
        "- Cross-level relationships remain unvalidated.\n"
        "- Candidate identifiers and MLT are retained but no relationship or uniqueness claim is made.\n"
        "- L09, L15, and financial levels are deferred.\n"
    )
    REPORT_PATH.write_text(report, encoding="utf-8")

    print(f"Input size: {source_size} bytes")
    print(f"Output size: {output_size} bytes")
    print(f"Reduction: {reduction:.2f}%")
    print(f"Rows: {input_rows}")
    print(f"Columns: {len(SELECTED_HEADERS)}")
    print(f"Processing time: {elapsed:.2f} seconds")
    print(f"Computer codes: {computer_text}")
    print(f"Internet codes: {internet_text}")
    print(f"Output: {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
