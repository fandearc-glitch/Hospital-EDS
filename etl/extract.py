
import pandas as pd
from pathlib import Path

# Menentukan lokasi folder utama proyek
BASE_DIR = Path(__file__).resolve().parent.parent

# Lokasi folder data mentah
RAW_DIR = BASE_DIR / "data" / "raw"


def extract_patient_journey():

    print("\n===== EXTRACT PATIENT JOURNEY =====")

    # Daftar nama file CSV
    csv_files = [
        "patients",
        "admissions",
        "treatments",
        "billing",
        "appointments",
        "providers"
    ]

    data = {}

    for file_name in csv_files:

        file_path = RAW_DIR / f"{file_name}.csv"

        # Memeriksa keberadaan file
        if not file_path.exists():
            raise FileNotFoundError(
                f"File tidak ditemukan: {file_path}"
            )

        # Membaca CSV
        df = pd.read_csv(file_path)

        # Menyimpan DataFrame ke dictionary
        data[file_name] = df

        print(
            f"{file_name}: {len(df)} baris berhasil dibaca"
        )

    return data
#ekstrak
if __name__ == "__main__":

    patient_data = extract_patient_journey()

    print("\n===== RINGKASAN DATA =====")

    for name, df in patient_data.items():
        print(f"\nTabel: {name}")
        print(f"Jumlah baris: {len(df)}")
        print(f"Jumlah kolom: {len(df.columns)}")
        print(f"Kolom: {list(df.columns)}")

    print("\nProses Extract berhasil!")