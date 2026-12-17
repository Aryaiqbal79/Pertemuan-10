"""Praktik 3: konversi file CSV menjadi file JSON.

Fungsi convert_csv_to_json() membaca CSV, memakai baris header sebagai
key, mengubah tiap baris data menjadi dict, mengumpulkan semuanya dalam
list, lalu menuliskannya ke file JSON.
Demo: data_karyawan.csv dikonversi menjadi karyawan.json.
"""

import csv
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent


def convert_csv_to_json(csv_path: Path, json_path: Path) -> list[dict]:
    """Konversi CSV ke JSON. Kembalikan list dict hasil konversi."""
    with open(csv_path, mode="r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        data = [dict(baris) for baris in reader]

    with open(json_path, mode="w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")

    return data


def main() -> None:
    file_csv = BASE / "data_karyawan.csv"
    file_json = BASE / "karyawan.json"

    try:
        data = convert_csv_to_json(file_csv, file_json)
    except FileNotFoundError:
        print(f"Error: file {file_csv.name} tidak ditemukan.")
        return

    print("=== Konversi CSV ke JSON ===")
    print(f"Sumber : {file_csv.name}")
    print(f"Tujuan : {file_json.name}")
    print(f"Jumlah baris data: {len(data)}")
    if data:
        print(f"Key (dari header CSV): {', '.join(data[0].keys())}")
    print()
    print("Cuplikan 2 data pertama:")
    print(json.dumps(data[:2], ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
