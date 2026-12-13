import csv
import hashlib
import sqlite3
import tempfile
from collections import Counter
from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data" / "raw" / "CSV_ASUSE2025"
PHASE2_DIR = PROJECT_ROOT / "documentation" / "02_Data_Understanding"
INVENTORY_PATH = PHASE2_DIR / "level_inventory.csv"
GRAIN_REPORT_PATH = PHASE2_DIR / "record_grain_assessment.csv"
KEY_REPORT_PATH = PHASE2_DIR / "key_uniqueness_results.csv"
CHUNK_SIZE = 25_000

ESTABLISHMENT_KEY_FIELDS = (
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
)

DETAIL_FIELDS_BY_LEVEL = {
    4: ("b3c2", "b3c3"),
    5: ("b4c2",),
    6: ("b5c2", "b5c3"),
    7: ("b6c2",),
    8: ("b7pt1b7pt2c2",),
    10: ("b9c2",),
    13: ("b11pt1c2",),
    14: ("b12c2",),
    16: ("b14c2",),
}

GRAIN_REPORT_FIELDS = (
    "level",
    "csv_file",
    "file_size_bytes",
    "column_count",
    "record_count",
    "establishment_key_fields",
    "complete_establishment_key_rows",
    "incomplete_establishment_key_rows",
    "distinct_establishment_keys",
    "duplicate_establishment_key_values",
    "excess_rows_on_duplicate_establishment_keys",
    "record_candidate_key_fields",
    "complete_record_candidate_rows",
    "incomplete_record_candidate_rows",
    "distinct_record_candidate_keys",
    "duplicate_record_candidate_key_values",
    "excess_rows_on_duplicate_record_candidate_keys",
    "duplicate_full_row_fingerprints",
    "excess_exact_duplicate_rows",
    "level_value_mismatch_rows",
    "blank_candidate_key_field_rows",
    "grain_assessment",
    "confidence",
)

KEY_REPORT_FIELDS = (
    "level",
    "csv_file",
    "key_name",
    "key_fields",
    "record_count",
    "complete_key_rows",
    "incomplete_key_rows",
    "distinct_key_values",
    "duplicate_key_values",
    "excess_rows_on_duplicate_keys",
    "unique_among_complete_keys",
    "scope_note",
)


def load_inventory() -> dict[int, list[str]]:
    if not INVENTORY_PATH.is_file():
        raise FileNotFoundError(f"Level inventory not found: {INVENTORY_PATH}")

    headers_by_level: dict[int, list[str]] = {}
    with INVENTORY_PATH.open(encoding="utf-8-sig", newline="") as inventory_file:
        rows = csv.DictReader(inventory_file)
        required_fields = {"level", "csv_filename", "csv_header"}
        missing_fields = required_fields.difference(rows.fieldnames or [])
        if missing_fields:
            raise ValueError(
                f"Level inventory is missing fields: {sorted(missing_fields)}"
            )
        for row in rows:
            level = int(row["level"])
            headers_by_level.setdefault(level, []).append(row["csv_header"])

    if set(headers_by_level) != set(range(1, 17)):
        raise ValueError("Level inventory must contain exactly levels 1-16.")
    if any(len(headers) != len(set(headers)) for headers in headers_by_level.values()):
        raise ValueError("Level inventory contains duplicate headers within a level.")
    return headers_by_level


def discover_csv_files() -> dict[int, Path]:
    if not DATA_DIR.is_dir():
        raise FileNotFoundError(f"CSV data folder not found: {DATA_DIR}")

    expected_names = {f"asuseL{level}.csv": level for level in range(1, 17)}
    files_by_name: dict[str, list[Path]] = {}
    for path in DATA_DIR.rglob("*.csv"):
        if path.is_file():
            files_by_name.setdefault(path.name, []).append(path)

    missing = sorted(set(expected_names).difference(files_by_name))
    duplicates = {
        name: len(paths)
        for name, paths in files_by_name.items()
        if name in expected_names and len(paths) > 1
    }
    if missing or duplicates:
        raise ValueError(
            f"Expected one CSV per level; missing={missing}, duplicate_counts={duplicates}"
        )

    return {
        level: files_by_name[name][0]
        for name, level in expected_names.items()
    }


def digest_values(values: tuple[str, ...]) -> bytes:
    digest = hashlib.sha256()
    for value in values:
        encoded = value.encode("utf-8")
        digest.update(len(encoded).to_bytes(8, byteorder="big"))
        digest.update(encoded)
    return digest.digest()


def is_blank(value: str) -> bool:
    return value.strip() == ""


def summarize_fingerprints(
    connection: sqlite3.Connection, key_name: str
) -> tuple[int, int, int]:
    row = connection.execute(
        """
        SELECT
            COUNT(*),
            COALESCE(SUM(CASE WHEN frequency > 1 THEN 1 ELSE 0 END), 0),
            COALESCE(SUM(CASE WHEN frequency > 1 THEN frequency - 1 ELSE 0 END), 0)
        FROM key_counts
        WHERE key_name = ?
        """,
        (key_name,),
    ).fetchone()
    return int(row[0]), int(row[1]), int(row[2])


def write_report(path: Path, fieldnames: tuple[str, ...], rows: list[dict]) -> None:
    if path.exists():
        raise FileExistsError(
            f"Refusing to overwrite an existing report: {path}"
        )
    with path.open("w", encoding="utf-8-sig", newline="") as report_file:
        writer = csv.DictWriter(report_file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    headers_by_level = load_inventory()
    files_by_level = discover_csv_files()
    if GRAIN_REPORT_PATH.exists() or KEY_REPORT_PATH.exists():
        existing = [
            str(path)
            for path in (GRAIN_REPORT_PATH, KEY_REPORT_PATH)
            if path.exists()
        ]
        raise FileExistsError(
            "Refusing to overwrite existing Step 2 reports: " + ", ".join(existing)
        )

    grain_rows: list[dict] = []
    key_rows: list[dict] = []

    with tempfile.TemporaryDirectory(prefix="enterprise_pulse_grain_") as scratch:
        for level in range(1, 17):
            csv_path = files_by_level[level]
            expected_headers = headers_by_level[level]
            actual_headers = pd.read_csv(
                csv_path,
                nrows=0,
                dtype=str,
                encoding="utf-8-sig",
            ).columns.tolist()
            if actual_headers != expected_headers:
                raise ValueError(
                    f"Header order/content differs from inventory for {csv_path.name}."
                )

            required_fields = set(ESTABLISHMENT_KEY_FIELDS) | {"level", "mlt"}
            detail_fields = DETAIL_FIELDS_BY_LEVEL.get(level, ())
            required_fields.update(detail_fields)
            missing_fields = required_fields.difference(actual_headers)
            if missing_fields:
                raise ValueError(
                    f"Required diagnostic fields missing from {csv_path.name}: "
                    f"{sorted(missing_fields)}"
                )

            record_key_fields = ESTABLISHMENT_KEY_FIELDS + detail_fields
            field_indexes = {
                name: actual_headers.index(name)
                for name in set(ESTABLISHMENT_KEY_FIELDS)
                | set(record_key_fields)
                | {"level"}
            }
            establishment_indexes = tuple(
                field_indexes[name] for name in ESTABLISHMENT_KEY_FIELDS
            )
            record_key_indexes = tuple(
                field_indexes[name] for name in record_key_fields
            )
            level_index = field_indexes["level"]
            candidate_field_indexes = tuple(
                field_indexes[name] for name in record_key_fields
            )

            record_count = 0
            establishment_key_complete_rows = 0
            record_key_complete_rows = 0
            blank_candidate_fields = Counter()
            level_value_mismatch_rows = 0
            database_path = Path(scratch) / f"level_{level:02d}.sqlite"

            connection = sqlite3.connect(database_path)
            connection.execute("PRAGMA journal_mode = OFF")
            connection.execute("PRAGMA synchronous = OFF")
            connection.execute("PRAGMA temp_store = MEMORY")
            connection.execute("PRAGMA cache_size = -32768")
            connection.execute(
                """
                CREATE TABLE key_counts (
                    key_name TEXT NOT NULL,
                    digest BLOB NOT NULL,
                    frequency INTEGER NOT NULL,
                    PRIMARY KEY (key_name, digest)
                ) WITHOUT ROWID
                """
            )
            try:
                chunks = pd.read_csv(
                    csv_path,
                    dtype=str,
                    keep_default_na=False,
                    encoding="utf-8-sig",
                    chunksize=CHUNK_SIZE,
                    on_bad_lines="error",
                )
                for chunk in chunks:
                    chunk_counter = Counter()
                    for row in chunk.itertuples(index=False, name=None):
                        values = tuple(str(value) for value in row)
                        record_count += 1
                        establishment_values = tuple(
                            values[index] for index in establishment_indexes
                        )
                        record_key_values = tuple(
                            values[index] for index in record_key_indexes
                        )
                        full_row_digest = digest_values(values)
                        chunk_counter[("exact_row", full_row_digest)] += 1
                        for name, index in zip(
                            record_key_fields,
                            candidate_field_indexes,
                        ):
                            if is_blank(values[index]):
                                blank_candidate_fields[name] += 1

                        if all(not is_blank(value) for value in establishment_values):
                            establishment_key_complete_rows += 1
                            chunk_counter[
                                (
                                    "establishment_candidate",
                                    digest_values(establishment_values),
                                )
                            ] += 1

                        if all(not is_blank(value) for value in record_key_values):
                            record_key_complete_rows += 1
                            chunk_counter[
                                ("record_candidate", digest_values(record_key_values))
                            ] += 1

                        level_value = values[level_index].strip()
                        if not level_value.isdigit() or int(level_value) != level:
                            level_value_mismatch_rows += 1

                    connection.executemany(
                        """
                        INSERT INTO key_counts (key_name, digest, frequency)
                        VALUES (?, ?, ?)
                        ON CONFLICT (key_name, digest)
                        DO UPDATE SET frequency = frequency + excluded.frequency
                        """,
                        [
                            (key_name, digest, frequency)
                            for (key_name, digest), frequency in chunk_counter.items()
                        ],
                    )
                    connection.commit()

                (
                    distinct_establishment_keys,
                    duplicate_establishment_key_values,
                    excess_establishment_rows,
                ) = summarize_fingerprints(
                    connection, "establishment_candidate"
                )
                (
                    distinct_record_keys,
                    duplicate_record_key_values,
                    excess_record_rows,
                ) = summarize_fingerprints(connection, "record_candidate")
                (
                    distinct_full_rows,
                    duplicate_full_row_fingerprints,
                    excess_exact_duplicate_rows,
                ) = summarize_fingerprints(connection, "exact_row")
            finally:
                connection.close()

            establishment_incomplete = (
                record_count - establishment_key_complete_rows
            )
            record_key_incomplete = record_count - record_key_complete_rows
            blank_fields_summary = ";".join(
                f"{name}={count}"
                for name, count in sorted(blank_candidate_fields.items())
            )

            if (
                record_key_incomplete == 0
                and duplicate_record_key_values == 0
                and level_value_mismatch_rows == 0
            ):
                if detail_fields and excess_establishment_rows:
                    assessment = (
                        "Multiple rows per candidate establishment; configured "
                        "item/detail fields distinguish the observed records."
                    )
                elif detail_fields:
                    assessment = (
                        "One observed row per complete candidate establishment "
                        "key; item/detail fields did not multiply rows."
                    )
                else:
                    assessment = (
                        "One observed row per complete candidate establishment "
                        "key in this level."
                    )
                confidence = "HIGH_FOR_OBSERVED_GRAIN"
            else:
                assessment = (
                    "Candidate row key is incomplete or repeated; record grain "
                    "is unresolved with the current fields."
                )
                confidence = "LOW_OR_UNRESOLVED"

            relative_path = csv_path.relative_to(PROJECT_ROOT).as_posix()
            grain_rows.append(
                {
                    "level": level,
                    "csv_file": relative_path,
                    "file_size_bytes": csv_path.stat().st_size,
                    "column_count": len(actual_headers),
                    "record_count": record_count,
                    "establishment_key_fields": ";".join(
                        ESTABLISHMENT_KEY_FIELDS
                    ),
                    "complete_establishment_key_rows": (
                        establishment_key_complete_rows
                    ),
                    "incomplete_establishment_key_rows": establishment_incomplete,
                    "distinct_establishment_keys": distinct_establishment_keys,
                    "duplicate_establishment_key_values": (
                        duplicate_establishment_key_values
                    ),
                    "excess_rows_on_duplicate_establishment_keys": (
                        excess_establishment_rows
                    ),
                    "record_candidate_key_fields": ";".join(record_key_fields),
                    "complete_record_candidate_rows": record_key_complete_rows,
                    "incomplete_record_candidate_rows": record_key_incomplete,
                    "distinct_record_candidate_keys": distinct_record_keys,
                    "duplicate_record_candidate_key_values": (
                        duplicate_record_key_values
                    ),
                    "excess_rows_on_duplicate_record_candidate_keys": (
                        excess_record_rows
                    ),
                    "duplicate_full_row_fingerprints": (
                        duplicate_full_row_fingerprints
                    ),
                    "excess_exact_duplicate_rows": excess_exact_duplicate_rows,
                    "level_value_mismatch_rows": level_value_mismatch_rows,
                    "blank_candidate_key_field_rows": blank_fields_summary,
                    "grain_assessment": assessment,
                    "confidence": confidence,
                }
            )

            key_specs = (
                (
                    "establishment_candidate",
                    ESTABLISHMENT_KEY_FIELDS,
                    establishment_key_complete_rows,
                    establishment_incomplete,
                    distinct_establishment_keys,
                    duplicate_establishment_key_values,
                    excess_establishment_rows,
                    "Candidate sampled-establishment identifier; not officially declared "
                    "as a primary key. Excludes level and mlt.",
                ),
                (
                    "record_candidate",
                    record_key_fields,
                    record_key_complete_rows,
                    record_key_incomplete,
                    distinct_record_keys,
                    duplicate_record_key_values,
                    excess_record_rows,
                    "Candidate within-level record key; adds the mapped item/detail "
                    "fields when the level contains repeated item rows.",
                ),
                (
                    "exact_row_fingerprint",
                    ("ALL_COLUMNS_SHA256",),
                    record_count,
                    0,
                    distinct_full_rows,
                    duplicate_full_row_fingerprints,
                    excess_exact_duplicate_rows,
                    "SHA-256 fingerprint of all parsed string fields; aggregate-only "
                    "duplicate check with no row values retained.",
                ),
            )
            for (
                key_name,
                key_fields,
                complete_rows,
                incomplete_rows,
                distinct_keys,
                duplicate_keys,
                excess_rows,
                scope_note,
            ) in key_specs:
                key_rows.append(
                    {
                        "level": level,
                        "csv_file": relative_path,
                        "key_name": key_name,
                        "key_fields": ";".join(key_fields),
                        "record_count": record_count,
                        "complete_key_rows": complete_rows,
                        "incomplete_key_rows": incomplete_rows,
                        "distinct_key_values": distinct_keys,
                        "duplicate_key_values": duplicate_keys,
                        "excess_rows_on_duplicate_keys": excess_rows,
                        "unique_among_complete_keys": (
                            "YES"
                            if duplicate_keys == 0 and incomplete_rows == 0
                            else "NO"
                        ),
                        "scope_note": scope_note,
                    }
                )

            print(
                f"L{level:02d}: rows={record_count}, "
                f"establishment_key_excess={excess_establishment_rows}, "
                f"record_key_excess={excess_record_rows}, "
                f"exact_duplicate_excess={excess_exact_duplicate_rows}, "
                f"level_mismatches={level_value_mismatch_rows}"
            )

    write_report(GRAIN_REPORT_PATH, GRAIN_REPORT_FIELDS, grain_rows)
    write_report(KEY_REPORT_PATH, KEY_REPORT_FIELDS, key_rows)
    print(f"Created: {GRAIN_REPORT_PATH.relative_to(PROJECT_ROOT)}")
    print(f"Created: {KEY_REPORT_PATH.relative_to(PROJECT_ROOT)}")


if __name__ == "__main__":
    main()
