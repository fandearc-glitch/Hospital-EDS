
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"


def extract_hospitals():

    print("\n===== EXTRACT DATA RUMAH SAKIT =====")

    file_path = RAW_DIR / "rumah_sakit.json"

    if not file_path.exists():
        raise FileNotFoundError(
            f"File tidak ditemukan: {file_path}"
        )

    with open(file_path, "r", encoding="utf-8") as file:
        response = json.load(file)

    hospitals = response.get("data", [])
    metadata = response.get("meta", {})

    print(f"Jumlah data rumah sakit: {len(hospitals)}")
    print(f"Total menurut API: {metadata.get('total')}")
    print("Extract API berhasil!")

    return hospitals


if __name__ == "__main__":

    data = extract_hospitals()

    for hospital in data:
        print("\nNama Rumah Sakit:", hospital.get("name"))
        print("Provinsi:", hospital.get("province_name"))
        print("Kabupaten:", hospital.get("regency_name"))
