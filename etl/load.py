
import pandas as pd
import pymysql
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
PROCESSED_DIR = BASE_DIR / "data" / "processed"

DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "",
    "database": "hospital_eds",
    "port": 3306,
    "charset": "utf8mb4"
}
TABLES = [
    "patients",
    "admissions",
    "treatments",
    "billing",
    "appointments",
    "providers",
    "hospitals"
]


def get_mysql_type(series):
    if pd.api.types.is_integer_dtype(series):
        return "BIGINT"
    elif pd.api.types.is_float_dtype(series):
        return "DOUBLE"
    elif pd.api.types.is_bool_dtype(series):
        return "TINYINT(1)"
    else:
        return "TEXT"


def load_patient_journey():

    print("\n===== LOAD PATIENT JOURNEY =====")

    connection = pymysql.connect(**DB_CONFIG)

    try:
        with connection.cursor() as cursor:

            for table_name in TABLES:

                file_path = PROCESSED_DIR / f"{table_name}.csv"

                if not file_path.exists():
                    raise FileNotFoundError(
                        f"File tidak ditemukan: {file_path}"
                    )

                df = pd.read_csv(file_path)

                # Menentukan tipe data setiap kolom
                columns = [
                    f"`{column}` {get_mysql_type(df[column])}"
                    for column in df.columns
                ]

                # Membuat ulang tabel
                cursor.execute(
                    f"DROP TABLE IF EXISTS `{table_name}`"
                )

                cursor.execute(
                    f"CREATE TABLE `{table_name}` "
                    f"({', '.join(columns)})"
                )

                # Memasukkan data
                placeholders = ", ".join(
                    ["%s"] * len(df.columns)
                )

                column_names = ", ".join(
                    [f"`{column}`" for column in df.columns]
                )

                insert_query = (
                    f"INSERT INTO `{table_name}` "
                    f"({column_names}) VALUES ({placeholders})"
                )

                rows = [
                    tuple(
                        None if pd.isna(value)
                        else value.item() if hasattr(value, "item")
                        else value
                        for value in row
                    )
                    for row in df.itertuples(index=False, name=None)
                ]

                if rows:
                    cursor.executemany(insert_query, rows)

                connection.commit()

                print(
                    f"{table_name}: {len(rows)} baris berhasil dimasukkan"
                )

        print("\nProses Load berhasil!")

    finally:
        connection.close()


def verify_database():

    print("\n===== VERIFIKASI DATABASE =====")

    connection = pymysql.connect(**DB_CONFIG)

    try:
        with connection.cursor() as cursor:

            for table_name in TABLES:

                cursor.execute(
                    f"SELECT COUNT(*) FROM `{table_name}`"
                )

                total = cursor.fetchone()[0]

                print(f"{table_name}: {total} baris")

    finally:
        connection.close()


if __name__ == "__main__":
    load_patient_journey()
    verify_database()
