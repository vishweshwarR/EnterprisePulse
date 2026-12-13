import hashlib
import csv
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data" / "raw" / "CSV_ASUSE2025" / "CSV_ASUSE2025"
OUTPUT_DIR = PROJECT_ROOT / "documentation" / "03_Data_Processing" / "v1"
OUTPUT_PATH = OUTPUT_DIR / "raw_source_hashes.csv"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as source:
        for chunk in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> None:
    files = sorted(DATA_DIR.glob("asuseL*.csv"), key=lambda p: int(p.stem.removeprefix("asuseL")))
    if len(files) != 16:
        raise ValueError(f"Expected 16 source CSVs, found {len(files)}.")
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    if OUTPUT_PATH.exists():
        raise FileExistsError(f"Refusing to overwrite existing hash file: {OUTPUT_PATH}")

    with OUTPUT_PATH.open("w", encoding="utf-8-sig", newline="") as target:
        writer = csv.DictWriter(target, fieldnames=["filename", "size_bytes", "sha256"])
        writer.writeheader()
        for path in files:
            writer.writerow(
                {
                    "filename": path.name,
                    "size_bytes": path.stat().st_size,
                    "sha256": sha256(path),
                }
            )
            print(path.name)
    print(f"Created {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
