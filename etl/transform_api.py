
import pandas as pd
from pathlib import Path
from etl.extract_api import extract_hospitals

BASE_DIR = Path(__file__).resolve().parent.parent
PROCESSED_DIR = BASE_DIR / "data" / "processed"


def transform_hospitals(data):

    print("\n===== TRANSFORM DATA RUMAH SAKIT =====")

    # Mengubah JSON menjadi DataFrame
    df = pd.DataFrame(data)

    print("Jumlah data awal:", len(df))

    # Membersihkan nama kolom
    df.columns = df.columns.str.strip()

    # Menghapus duplikat
    duplicate_count = df.duplicated(subset=["id"]).sum()
    df = df.drop_duplicates(subset=["id"])

    print("Duplikat ditemukan:", duplicate_count)

    # Membersihkan spasi pada kolom teks
    for column in df.select_dtypes(include=["object", "str"]).columns:
        df[column] = df[column].str.strip()

    # Memeriksa nilai kosong
    missing_count = df.isnull().sum().sum()

    print("Jumlah nilai kosong:", missing_count)

    # Validasi ID rumah sakit
    invalid_id = df["id"].isnull().sum()

    print("ID rumah sakit kosong:", invalid_id)

    # Menyimpan data hasil transformasi
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

    output_path = PROCESSED_DIR / "hospitals.csv"

    df.to_csv(output_path, index=False)

    print("Jumlah data setelah transformasi:", len(df))
    print("File hospitals.csv berhasil disimpan")
    print("\nTransform API berhasil!")

    return df


if __name__ == "__main__":

    raw_data = extract_hospitals()

    clean_data = transform_hospitals(raw_data)

    print("\n===== HASIL TRANSFORMASI =====")
    print(clean_data.head())
