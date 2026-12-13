import csv
from collections import Counter
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent
INVENTORY_PATH = PROJECT_ROOT / "documentation" / "02_Data_Understanding" / "level_inventory.csv"
OUTPUT_DIR = PROJECT_ROOT / "documentation" / "03_Data_Processing" / "v1"
MANIFEST_PATH = OUTPUT_DIR / "lean_column_manifest.csv"
DATA_DICTIONARY_PATH = OUTPUT_DIR / "v1_data_dictionary.csv"

COMMON_LINKAGE_AND_DESIGN = {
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
    "mlt",
}

L2_CORE = {
    "b2i201",
    "b2i202a",
    "b2i202b",
    "b2i204",
    "b2i213",
    "b2i216",
    "b2i222",
    "b2i223",
}

L2_SUPPORTING = {
    "b2i209",
    "b2i214",
    "b2i215",
    "b2i217",
    "b2i218",
    "b2i219",
    "b2i227",
}

L9_SUPPORTING = {
    "b8c2",
    "b8c3",
    "b8c4",
    "b8c5",
    "b8c6",
    "b8c7",
    "b8c8",
    "b8c9",
}

L15_SUPPORTING = {
    "b13i1301",
    "b13i1302",
    "b13i1303",
    "b13i1304",
    "b13i1325",
    "b13i1326",
}


def classify(level: int, header: str) -> tuple[str, str, str]:
    if header in COMMON_LINKAGE_AND_DESIGN:
        if header in {"mlt", "fsu", "sec", "nssreg", "estno"}:
            return (
                "CORE",
                "Mandatory research, candidate-linkage, geography, or weight field.",
                "Candidate linkage and weight retained; no cross-level key is declared.",
            )
        return (
            "SUPPORTING",
            "Preserve survey geography/design context and candidate linkage validation.",
            "Not an identifier on its own.",
        )

    if level == 2 and header in L2_CORE:
        return (
            "CORE",
            "Directly documented V1 industry, establishment, or digital-adoption variable.",
            "Officially mapped field used in the initial research scope.",
        )

    if level == 2 and header in L2_SUPPORTING:
        return (
            "SUPPORTING",
            "Establishment characteristic or GVA-context field supporting V1 interpretation.",
            "Included because it is documented but not required by every V1 question.",
        )

    if level == 9 and header in L9_SUPPORTING:
        return (
            "SUPPORTING",
            "Worker-count variable for workforce descriptions and future V1/V2 validation.",
            "Item 789/780x discrepancy remains unresolved; b8c9 is not declared a validated denominator.",
        )

    if level == 15 and header in L15_SUPPORTING:
        return (
            "SUPPORTING",
            "Minimal detailed ICT indicator supporting the initial digital-adoption scope.",
            "Reference periods differ and must remain item-specific.",
        )

    if level in {4, 5, 6, 7, 8, 10}:
        return (
            "DEFERRED_V2",
            "Financial item/value field deferred until GVA formula and item 939 are validated.",
            "The Volume I subtraction direction conflicts with Volume II and README.",
        )

    if level in {11, 12, 13, 14, 16}:
        return (
            "DEFERRED_V2",
            "Potentially useful later asset, liability, inventory, or net-surplus field.",
            "No established minimum-V1 role.",
        )

    if level in {1, 3}:
        return (
            "DEFERRED_V2",
            "Survey or reference-period field not necessary for the lean V1 extraction.",
            "Retain through source mapping documentation rather than V1 Parquet.",
        )

    if level == 2:
        return (
            "EXCLUDED",
            "No established V1 research role from the official descriptions or codebook review.",
            "Deferred only where names and codes lack evidence for V1 use.",
        )

    if level == 15:
        return (
            "DEFERRED_V2",
            "Detailed digital indicator potentially useful later, but not required for the V1 core.",
            "Keeps the V1 extract lean while preserving reference-period distinctions.",
        )

    return (
        "DEFERRED_V2",
        "Potential future analysis field outside V1.",
        "No evidence-supported minimum-V1 role.",
    )


def main() -> None:
    if not INVENTORY_PATH.is_file():
        raise FileNotFoundError(f"Missing inventory: {INVENTORY_PATH}")

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    if MANIFEST_PATH.exists() or DATA_DICTIONARY_PATH.exists():
        raise FileExistsError("Refusing to overwrite existing V1 planning outputs.")

    with INVENTORY_PATH.open("r", encoding="utf-8-sig", newline="") as source:
        reader = csv.DictReader(source)
        required = {
            "level",
            "csv_filename",
            "csv_header",
            "official_layout_variable",
            "official_description",
            "mapping_status",
            "evidence_source",
            "evidence_location",
        }
        missing = required.difference(reader.fieldnames or [])
        if missing:
            raise ValueError(f"Inventory missing fields: {sorted(missing)}")
        inventory_rows = list(reader)

    keys = [(row["level"], row["csv_header"]) for row in inventory_rows]
    if len(keys) != len(set(keys)):
        raise ValueError("Duplicate level/header pair found in inventory.")
    if {int(row["level"]) for row in inventory_rows} != set(range(1, 17)):
        raise ValueError("Inventory does not cover exactly levels 1-16.")

    manifest_fields = [
        "source_level",
        "source_filename",
        "original_csv_column",
        "official_variable_name",
        "official_description",
        "research_purpose",
        "retention_classification",
        "mapping_confidence",
        "evidence_source",
        "evidence_location",
        "limitations",
    ]
    manifest_rows = []

    for row in inventory_rows:
        level = int(row["level"])
        header = row["csv_header"]
        classification, purpose, limitations = classify(level, header)
        manifest_rows.append(
            {
                "source_level": level,
                "source_filename": row["csv_filename"],
                "original_csv_column": header,
                "official_variable_name": row["official_layout_variable"],
                "official_description": row["official_description"],
                "research_purpose": purpose,
                "retention_classification": classification,
                "mapping_confidence": row["mapping_status"],
                "evidence_source": row["evidence_source"],
                "evidence_location": row["evidence_location"],
                "limitations": limitations,
            }
        )

    with MANIFEST_PATH.open("w", encoding="utf-8-sig", newline="") as target:
        writer = csv.DictWriter(target, fieldnames=manifest_fields)
        writer.writeheader()
        writer.writerows(manifest_rows)

    dictionary_fields = [
        "source_level",
        "source_filename",
        "original_csv_column",
        "official_variable_name",
        "official_description",
        "retention_classification",
        "research_purpose",
        "evidence_location",
        "data_type_plan",
    ]
    with DATA_DICTIONARY_PATH.open("w", encoding="utf-8-sig", newline="") as target:
        writer = csv.DictWriter(target, fieldnames=dictionary_fields)
        writer.writeheader()
        for row in manifest_rows:
            if int(row["source_level"]) not in {1, 2, 9, 15}:
                continue
            if row["retention_classification"] not in {"CORE", "SUPPORTING"}:
                continue
            writer.writerow(
                {
                    "source_level": row["source_level"],
                    "source_filename": row["source_filename"],
                    "original_csv_column": row["original_csv_column"],
                    "official_variable_name": row["official_variable_name"],
                    "official_description": row["official_description"],
                    "retention_classification": row["retention_classification"],
                    "research_purpose": row["research_purpose"],
                    "evidence_location": row["evidence_location"],
                    "data_type_plan": "String in V1 to preserve codes and leading zeros.",
                }
            )

    counts = Counter(row["retention_classification"] for row in manifest_rows)
    included_levels = [1, 2, 9, 15]
    print(f"Created {MANIFEST_PATH}")
    print(f"Created {DATA_DICTIONARY_PATH}")
    print("Classification counts:", dict(sorted(counts.items())))
    print("V1 candidate levels:", included_levels)


if __name__ == "__main__":
    main()
