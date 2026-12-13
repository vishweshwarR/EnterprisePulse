import csv
import importlib.util
import io
import zlib
from collections import defaultdict
from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data" / "raw" / "CSV_ASUSE2025" / "CSV_ASUSE2025"
MANIFEST_PATH = (
    PROJECT_ROOT
    / "documentation"
    / "03_Data_Processing"
    / "v1"
    / "lean_column_manifest.csv"
)
OUTPUT_PATH = (
    PROJECT_ROOT
    / "documentation"
    / "03_Data_Processing"
    / "v1"
    / "v1_size_estimate.md"
)
CHUNK_SIZE = 25_000


def load_selected_columns() -> dict[int, list[str]]:
    with MANIFEST_PATH.open("r", encoding="utf-8-sig", newline="") as source:
        rows = list(csv.DictReader(source))
    selected = defaultdict(list)
    for row in rows:
        if (
            int(row["source_level"]) in {1, 2, 9, 15}
            and row["retention_classification"] in {"CORE", "SUPPORTING"}
        ):
            selected[int(row["source_level"])].append(row["original_csv_column"])
    return dict(selected)


def main() -> None:
    if not MANIFEST_PATH.is_file():
        raise FileNotFoundError(f"Missing V1 manifest: {MANIFEST_PATH}")
    if importlib.util.find_spec("pyarrow") is None:
        print("PyArrow is not installed; exact Parquet estimate remains pending.")

    selected = load_selected_columns()
    lines = [
        "# V1 Compressed Parquet Size Estimate",
        "",
        "## Method",
        "",
        "This is a planning estimate, not a converted-dataset measurement.",
        "A first representative chunk of 25,000 rows was read from each candidate",
        "V1 level using only manifest CORE/SUPPORTING fields.",
        "",
        "No full source file was scanned for this estimate.",
        "",
        "The raw source bytes and Zlib-compressed CSV-projection bytes below are",
        "proxies. Zlib is not an actual Parquet/Zstandard measurement.",
        "",
        "| Level | Selected fields | Representative rows | Projected raw CSV bytes | Zlib proxy bytes |",
        "|---:|---:|---:|---:|---:|",
    ]

    for level in sorted(selected):
        path = DATA_DIR / f"asuseL{level}.csv"
        if not path.is_file():
            raise FileNotFoundError(f"Missing source: {path}")
        chunk = pd.read_csv(
            path,
            nrows=CHUNK_SIZE,
            dtype=str,
            keep_default_na=False,
            encoding="utf-8-sig",
            usecols=selected[level],
        )
        csv_buffer = io.StringIO()
        chunk.to_csv(csv_buffer, index=False)
        csv_bytes = csv_buffer.getvalue().encode("utf-8")
        proxy_bytes = len(zlib.compress(csv_bytes, level=9))
        lines.append(
            f"| {level} | {len(selected[level])} | {len(chunk)} | {len(csv_bytes)} | {proxy_bytes} |"
        )

    lines.extend(
        [
            "",
            "## Target assessment",
            "",
            "The 100–200 MB total target is **UNCONFIRMED** until PyArrow and Zstandard",
            "Parquet conversion are available. The source is approximately 1.7 GB,",
            "and V1 projection is expected to reduce columns substantially in some",
            "levels. This estimate does not claim an exact Parquet size.",
            "",
            "## PyArrow",
            "",
            "PyArrow is missing from the current `.venv`. The exact approved",
            "installation command is:",
            "",
            "```powershell",
            ".\\.venv\\Scripts\\python.exe -m pip install pyarrow",
            "```",
            "",
            "No package was installed and no full conversion was started.",
        ]
    )
    OUTPUT_PATH.write_text("\n".join(lines), encoding="utf-8")
    print(f"Created {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
