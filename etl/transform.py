
import pandas as pd
from pathlib import Path

from etl.extract import extract_patient_journey

# Menentukan folder proyek
BASE_DIR = Path(__file__).resolve().parent.parent

# Folder penyimpanan hasil transformasi
PROCESSED_DIR = BASE_DIR / "data" / "processed"


def transform_patient_journey(data):

    print("\n===== TRANSFORM PATIENT JOURNEY =====")

    transformed_data = {}

    for table_name, df in data.items():

        print(f"\nMemproses tabel: {table_name}")

        # Membuat salinan DataFrame
        df = df.copy()

        # Menghapus spasi pada nama kolom
        df.columns = df.columns.str.strip()

        # Menghapus baris duplikat
        duplicate_count = df.duplicated().sum()
        df = df.drop_duplicates()

        # Menghitung nilai kosong
        missing_count = df.isnull().sum().sum()

        print(f"Duplikat ditemukan: {duplicate_count}")
        print(f"Nilai kosong ditemukan: {missing_count}")

        # Membersihkan spasi pada kolom bertipe teks
        for column in df.select_dtypes(include=["object", "str"]).columns:
            df[column] = df[column].str.strip()

        # Menyimpan hasil transformasi
        transformed_data[table_name] = df

        print(f"Jumlah baris setelah transformasi: {len(df)}")

    # Memeriksa konsistensi relasi antar tabel
    print("\n===== VALIDASI RELASI DATA =====")

    print(
        "Patient ID tidak ditemukan:",
        (~transformed_data["admissions"]["patient_id"].isin(
            transformed_data["patients"]["id"]
        )).sum()
    )

    print(
        "Admission ID tidak ditemukan:",
        (~transformed_data["treatments"]["admission_id"].isin(
            transformed_data["admissions"]["id"]
        )).sum()
    )

    print(
        "Admission ID billing tidak ditemukan:",
        (~transformed_data["billing"]["admission_id"].isin(
            transformed_data["admissions"]["id"]
        )).sum()
    )

    # Membuat folder processed jika belum tersedia
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

    # Menyimpan hasil transformasi sebagai CSV
    for table_name, df in transformed_data.items():

        output_path = PROCESSED_DIR / f"{table_name}.csv"

        df.to_csv(output_path, index=False)

        print(f"{table_name}.csv berhasil disimpan")

    print("\nProses Transform berhasil!")

    return transformed_data


if __name__ == "__main__":

    # Mengambil data dari proses Extract
    raw_data = extract_patient_journey()

    # Menjalankan proses Transform
    clean_data = transform_patient_journey(raw_data)
