import os
import sys
import time
from pathlib import Path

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
COMPLETION_REPORT_PATH = (
    PROJECT_ROOT
    / "documentation"
    / "06_ETL_Pipeline"
    / "etl_completion_report.md"
)
EXPECTED_ROW_COUNT = 712_651
BATCH_SIZE = 20_000
DATABASE_NAME = "enterprisepulse_v1"
TARGET_TABLE = "asuse_l02_v1"
LOADING_TABLE = "asuse_l02_v1_loading"

CANDIDATE_KEY = [
    "fsu", "sch", "sec", "nssreg", "dist", "strm", "sstrm",
    "subrnd", "sro", "segno", "sss", "estno", "level",
]

SOURCE_COLUMNS = CANDIDATE_KEY + [
    "b2i201", "b2i202a", "b2i202b", "b2i204", "b2i213",
    "b2i216", "b2i217", "b2i222", "b2i223", "mlt",
]

INSERT_SQL = (
    f"INSERT INTO {DATABASE_NAME}.{LOADING_TABLE} "
    "(fsu,sch,sec,nssreg,dist,strm,sstrm,subrnd,sro,segno,sss,estno,level,"
    "b2i201,b2i202a,b2i202b,b2i204,b2i213,b2i216,b2i217,b2i222,b2i223,mlt)"
    " VALUES (" + ",".join(["%s"] * 23) + ")"
)


def require_mysql_connector():
    try:
        import mysql.connector
    except ImportError as error:
        raise RuntimeError(
            "mysql-connector-python is not installed. Install with "
            ".\\.venv\\Scripts\\python.exe -m pip install mysql-connector-python"
        ) from error
    return mysql.connector


def connection_config():
    password = os.getenv("MYSQL_PASSWORD")
    if not password:
        raise RuntimeError(
            "MYSQL_PASSWORD is not set. Set it as an environment variable "
            "and do not pass it on the command line."
        )
    return {
        "host": os.getenv("MYSQL_HOST", "127.0.0.1"),
        "port": int(os.getenv("MYSQL_PORT", "3306")),
        "user": os.getenv("MYSQL_USER", "root"),
        "password": password,
        "charset": "utf8mb4",
    }


def prepare_source():
    if not PARQUET_PATH.is_file():
        raise FileNotFoundError(f"Missing V1 Parquet: {PARQUET_PATH}")
    frame = pd.read_parquet(PARQUET_PATH)
    if frame.columns.tolist() != SOURCE_COLUMNS:
        raise ValueError(
            f"Parquet schema mismatch: actual={frame.columns.tolist()}, "
            f"expected={SOURCE_COLUMNS}"
        )
    if len(frame) != EXPECTED_ROW_COUNT:
        raise ValueError(
            f"Unexpected row count: expected={EXPECTED_ROW_COUNT}, actual={len(frame)}"
        )
    duplicate_participants = int(
        frame.duplicated(subset=CANDIDATE_KEY, keep=False).sum()
    )
    if duplicate_participants:
        raise ValueError(
            f"Candidate business key repeats: {duplicate_participants} rows"
        )
    for column in CANDIDATE_KEY + ["mlt"]:
        if frame[column].isna().any():
            raise ValueError(f"Required column contains missing values: {column}")
    for column in ("b2i222", "b2i223"):
        unexpected = set(frame[column].dropna().astype(str).unique()).difference({"1", "2"})
        if unexpected:
            raise ValueError(f"Unexpected codes in {column}: {unexpected}")

    for column in SOURCE_COLUMNS:
        if column not in {"b2i217", "mlt"}:
            frame[column] = frame[column].where(frame[column].notna(), None)
    frame["b2i217"] = pd.to_numeric(frame["b2i217"], errors="coerce")
    frame["mlt"] = pd.to_numeric(frame["mlt"], errors="raise")
    return frame


def table_exists(cursor, table_name):
    cursor.execute(
        "SELECT COUNT(*) FROM information_schema.TABLES "
        "WHERE TABLE_SCHEMA=%s AND TABLE_NAME=%s",
        (DATABASE_NAME, table_name),
    )
    return cursor.fetchone()[0] == 1


def table_row_count(cursor, table_name):
    cursor.execute(
        f"SELECT COUNT(*) FROM {DATABASE_NAME}.{table_name}"
    )
    return cursor.fetchone()[0]


def create_database_and_loading_table(connection, cursor):
    cursor.execute(
        f"CREATE DATABASE IF NOT EXISTS {DATABASE_NAME} "
        "CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci"
    )
    connection.commit()
    cursor.execute(f"USE {DATABASE_NAME}")
    cursor.execute(
        f"""
        CREATE TABLE {LOADING_TABLE} (
            source_record_id BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
            fsu CHAR(5) NOT NULL,
            sch CHAR(3) NOT NULL,
            sec CHAR(1) NOT NULL,
            nssreg CHAR(3) NOT NULL,
            dist CHAR(2) NOT NULL,
            strm CHAR(2) NOT NULL,
            sstrm CHAR(2) NOT NULL,
            subrnd CHAR(1) NOT NULL,
            sro CHAR(4) NOT NULL,
            segno CHAR(1) NOT NULL,
            sss CHAR(2) NOT NULL,
            estno CHAR(3) NOT NULL,
            level CHAR(2) NOT NULL,
            b2i201 CHAR(1) NULL,
            b2i202a CHAR(2) NULL,
            b2i202b CHAR(5) NULL,
            b2i204 CHAR(1) NULL,
            b2i213 CHAR(1) NULL,
            b2i216 CHAR(1) NULL,
            b2i217 TINYINT UNSIGNED NULL,
            b2i222 CHAR(1) NULL,
            b2i223 CHAR(1) NULL,
            mlt DECIMAL(20,0) UNSIGNED NOT NULL,
            PRIMARY KEY (source_record_id)
        ) ENGINE=InnoDB
          DEFAULT CHARACTER SET utf8mb4
          COLLATE utf8mb4_0900_ai_ci
          ROW_FORMAT=Dynamic
        """
    )
    connection.commit()


def add_constraints_and_indexes(connection, cursor):
    cursor.execute(
        f"""
        ALTER TABLE {LOADING_TABLE}
        ADD CONSTRAINT uq_asuse_l02_candidate_business_key UNIQUE (
            fsu,sch,sec,nssreg,dist,strm,sstrm,subrnd,sro,segno,sss,estno,level
        ),
        ADD CONSTRAINT chk_l02_level CHECK (level='02'),
        ADD CONSTRAINT chk_l02_sector CHECK (sec IN ('1','2')),
        ADD CONSTRAINT chk_l02_mixed_activity CHECK (b2i201 IS NULL OR b2i201 IN ('1','2')),
        ADD CONSTRAINT chk_l02_ownership CHECK (
            b2i204 IS NULL OR b2i204 IN ('1','2','3','4','5','6','7','8','9')
        ),
        ADD CONSTRAINT chk_l02_establishment_type CHECK (
            b2i213 IS NULL OR b2i213 IN ('1','2')
        ),
        ADD CONSTRAINT chk_l02_nature_operation CHECK (
            b2i216 IS NULL OR b2i216 IN ('1','2','3')
        ),
        ADD CONSTRAINT chk_l02_operating_months CHECK (
            b2i217 IS NULL OR b2i217 BETWEEN 1 AND 12
        ),
        ADD CONSTRAINT chk_l02_computer_use CHECK (
            b2i222 IS NULL OR b2i222 IN ('1','2')
        ),
        ADD CONSTRAINT chk_l02_internet_use CHECK (
            b2i223 IS NULL OR b2i223 IN ('1','2')
        ),
        ADD CONSTRAINT chk_l02_mlt_positive CHECK (mlt>0),
        ADD INDEX idx_l02_sector (sec),
        ADD INDEX idx_l02_nss_region (nssreg),
        ADD INDEX idx_l02_industry (b2i202a,b2i202b),
        ADD INDEX idx_l02_digital (b2i222,b2i223),
        ADD INDEX idx_l02_sector_digital (sec,b2i222,b2i223),
        ADD INDEX idx_l02_region_digital (nssreg,b2i222,b2i223)
        """
    )
    connection.commit()


def write_completion_report(
    status,
    existing_target_rows=None,
    loaded_rows=None,
    batch_times=None,
    elapsed=None,
    duplicate_keys=None,
):
    lines = [
        "# EnterprisePulse Phase 6 ETL Completion Report",
        "",
        f"## Status: {status}",
        "",
        "- Source: `data/processed/enterprisepulse/v1/asuse_l02_v1.parquet`",
        "- Database: `enterprisepulse_v1`",
        "- Target: `asuse_l02_v1`",
        "- Loading table: `asuse_l02_v1_loading`",
        f"- Expected source rows: {EXPECTED_ROW_COUNT:,}",
        f"- Batch size: {BATCH_SIZE:,}",
        "",
    ]
    if existing_target_rows is not None:
        lines.append(f"- Existing target rows before load: {existing_target_rows:,}")
    if loaded_rows is not None:
        lines.append(f"- Loaded staging rows: {loaded_rows:,}")
    if duplicate_keys is not None:
        lines.append(f"- Duplicate candidate keys: {duplicate_keys}")
    if elapsed is not None:
        lines.append(f"- Total elapsed time: {elapsed:.2f} seconds")
    if batch_times:
        lines.append("")
        lines.append("## Batch timings")
        lines.append("")
        lines.append("| Batch | Rows | Seconds |")
        lines.append("|---:|---:|---:|")
        for number, (rows, seconds) in enumerate(batch_times, start=1):
            lines.append(f"| {number} | {rows:,} | {seconds:.2f} |")
    lines.extend(
        [
            "",
            "## Safety",
            "",
            "- Original raw CSV files were not read or modified.",
            "- The Parquet source was not modified.",
            "- No delete or truncate operation is used.",
            "- Existing target rows cause an immediate safe stop.",
            "- GVA and cross-level joins were not performed.",
        ]
    )
    COMPLETION_REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    COMPLETION_REPORT_PATH.write_text("\n".join(lines), encoding="utf-8")


def main():
    if "--execute" not in sys.argv:
        print("STOP: Loading was not started.")
        print("Set MYSQL_PASSWORD and run:")
        print(
            ".\\.venv\\Scripts\\python.exe "
            ".\\scripts\\load_v1_to_mysql.py --execute"
        )
        return

    started = time.perf_counter()
    mysql_connector = require_mysql_connector()
    frame = prepare_source()
    config = connection_config()
    connection = mysql_connector.connect(**config)
    cursor = connection.cursor()

    try:
        cursor.execute(
            f"CREATE DATABASE IF NOT EXISTS {DATABASE_NAME} "
            "CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci"
        )
        connection.commit()
        cursor.execute(f"USE {DATABASE_NAME}")

        target_exists = table_exists(cursor, TARGET_TABLE)
        if target_exists:
            target_rows = table_row_count(cursor, TARGET_TABLE)
            if target_rows:
                write_completion_report(
                    "SAFE STOP - existing target records found",
                    existing_target_rows=target_rows,
                )
                raise RuntimeError(
                    f"Safe stop: {TARGET_TABLE} already contains "
                    f"{target_rows:,} rows. No reload or append was performed."
                )

        loading_exists = table_exists(cursor, LOADING_TABLE)
        if loading_exists:
            loading_rows = table_row_count(cursor, LOADING_TABLE)
            if loading_rows:
                write_completion_report(
                    "SAFE STOP - existing loading-table records found",
                    existing_target_rows=target_rows if target_exists else 0,
                    loaded_rows=loading_rows,
                )
                raise RuntimeError(
                    f"Safe stop: {LOADING_TABLE} already contains "
                    f"{loading_rows:,} rows. Resume strategy required."
                )
        else:
            create_database_and_loading_table(connection, cursor)

        connection.start_transaction()
        batch_times = []
        loaded = 0
        try:
            for start in range(0, len(frame), BATCH_SIZE):
                batch_started = time.perf_counter()
                batch = frame.iloc[start:start + BATCH_SIZE]
                values = []
                for row in batch.itertuples(index=False, name=None):
                    converted = []
                    for value in row:
                        if pd.isna(value):
                            converted.append(None)
                        elif hasattr(value, "item"):
                            converted.append(value.item())
                        else:
                            converted.append(value)
                    values.append(tuple(converted))
                cursor.executemany(INSERT_SQL, values)
                batch_elapsed = time.perf_counter() - batch_started
                loaded += len(values)
                batch_times.append((len(values), batch_elapsed))
                elapsed = time.perf_counter() - started
                print(
                    f"Loaded {loaded:,}/{EXPECTED_ROW_COUNT:,} "
                    f"batch={batch_elapsed:.2f}s total={elapsed:.2f}s"
                )
            connection.commit()
        except Exception:
            connection.rollback()
            raise

        staging_rows = table_row_count(cursor, LOADING_TABLE)
        if staging_rows != EXPECTED_ROW_COUNT:
            raise RuntimeError(
                f"Staging row mismatch: expected={EXPECTED_ROW_COUNT}, "
                f"actual={staging_rows}"
            )

        cursor.execute(
            f"""
            SELECT COUNT(*) FROM (
                SELECT fsu,sch,sec,nssreg,dist,strm,sstrm,subrnd,sro,
                       segno,sss,estno,level
                FROM {DATABASE_NAME}.{LOADING_TABLE}
                GROUP BY fsu,sch,sec,nssreg,dist,strm,sstrm,subrnd,sro,
                         segno,sss,estno,level
                HAVING COUNT(*) > 1
            ) AS duplicate_keys
            """
        )
        duplicate_keys = cursor.fetchone()[0]
        if duplicate_keys:
            raise RuntimeError(
                f"Duplicate candidate keys found: {duplicate_keys}"
            )

        add_constraints_and_indexes(connection, cursor)

        if target_exists:
            cursor.execute(
                f"SELECT COUNT(*) FROM {DATABASE_NAME}.{TARGET_TABLE}"
            )
            final_target_rows = cursor.fetchone()[0]
            if final_target_rows:
                raise RuntimeError(
                    "Target gained records during loading; safe swap aborted."
                )
            cursor.execute(f"DROP TABLE {TARGET_TABLE}")
            connection.commit()

        cursor.execute(
            f"RENAME TABLE {LOADING_TABLE} TO {TARGET_TABLE}"
        )
        connection.commit()

        final_rows = table_row_count(cursor, TARGET_TABLE)
        if final_rows != EXPECTED_ROW_COUNT:
            raise RuntimeError(
                f"Final target row mismatch: expected={EXPECTED_ROW_COUNT}, "
                f"actual={final_rows}"
            )

        elapsed = time.perf_counter() - started
        write_completion_report(
            "COMPLETED",
            existing_target_rows=0,
            loaded_rows=final_rows,
            batch_times=batch_times,
            elapsed=elapsed,
            duplicate_keys=duplicate_keys,
        )
        print(f"Target rows: {final_rows:,}")
        print(f"Duplicate candidate keys: {duplicate_keys}")
        print(f"Total elapsed time: {elapsed:.2f} seconds")
    finally:
        cursor.close()
        connection.close()


if __name__ == "__main__":
    main()
