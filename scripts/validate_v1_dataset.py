import csv
import hashlib
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data" / "raw" / "CSV_ASUSE2025" / "CSV_ASUSE2025"
OUTPUT_DIR = PROJECT_ROOT / "data" / "processed" / "enterprisepulse" / "v1"
MANIFEST_PATH = (
    PROJECT_ROOT
    / "documentation"
    / "03_Data_Processing"
    / "v1"
    / "lean_column_manifest.csv"
)
HASH_PATH = (
    PROJECT_ROOT
    / "documentation"
    / "03_Data_Processing"
    / "v1"
    / "raw_source_hashes.csv"
)


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as source:
        for chunk in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def validate_source_hashes() -> None:
    if not HASH_PATH.is_file():
        raise FileNotFoundError(f"Missing source hash baseline: {HASH_PATH}")
    with HASH_PATH.open("r", encoding="utf-8-sig", newline="") as source:
        rows = list(csv.DictReader(source))
    for row in rows:
        path = DATA_DIR / row["filename"]
        if not path.is_file():
            raise FileNotFoundError(f"Missing source CSV: {path}")
        if sha256(path) != row["sha256"]:
            raise ValueError(f"Source hash changed: {row['filename']}")
        if path.stat().st_size != int(row["size_bytes"]):
            raise ValueError(f"Source size changed: {row['filename']}")


def main() -> None:
    import pyarrow.parquet as pq

    validate_source_hashes()
    if not MANIFEST_PATH.is_file():
        raise FileNotFoundError(f"Missing V1 manifest: {MANIFEST_PATH}")

    with MANIFEST_PATH.open("r", encoding="utf-8-sig", newline="") as source:
        rows = list(csv.DictReader(source))

    for level in (1, 2, 9, 15):
        selected = [
            row["original_csv_column"]
            for row in rows
            if int(row["source_level"]) == level
            and row["retention_classification"] in {"CORE", "SUPPORTING"}
        ]
        output_path = OUTPUT_DIR / f"asuseL{level}.parquet"
        if not output_path.is_file():
            raise FileNotFoundError(f"Missing V1 output: {output_path}")

        parquet_file = pq.ParquetFile(output_path)
        output_columns = parquet_file.schema_arrow.names
        if output_columns != selected:
            raise ValueError(f"Output column order/content differs for Level {level}.")
        print(
            f"L{level:02d}: rows={parquet_file.metadata.num_rows}, "
            f"columns={len(output_columns)} "
            f"size_bytes={output_path.stat().st_size}"
        )

    print("Source hashes unchanged. V1 files are readable.")


if __name__ == "__main__":
    main()
