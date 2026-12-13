
from pathlib import Path
from zipfile import ZipFile

PROJECT_ROOT = Path(__file__).resolve().parent.parent

ZIP_PATH = (
    PROJECT_ROOT
    / "data"
    / "raw"
    / "txt2csv_asuse_2025.zip"
)

print("ENTERPRISEPULSE - ASUSE 2025")
print("=" * 50)

if not ZIP_PATH.exists():
    print("ERROR: Dataset ZIP not found!")
    print("Expected:", ZIP_PATH)
    raise SystemExit(1)

with ZipFile(ZIP_PATH, "r") as archive:
    files = [
        file for file in archive.infolist()
        if not file.is_dir()
    ]

    print("Total files:", len(files))
    print("\nFiles inside the archive:\n")

    for file in files:
        size_mb = file.file_size / (1024 * 1024)
        print(f"{file.filename} | {size_mb:.2f} MB")

print("\nArchive inspection completed!")
