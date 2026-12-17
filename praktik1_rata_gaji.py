"""Praktik 1: rata-rata gaji per jabatan dari file CSV.

Membaca data_karyawan.csv dengan csv.DictReader, mengelompokkan gaji
berdasarkan jabatan, lalu menampilkan jumlah karyawan dan rata-rata
gaji tiap jabatan dalam format Rupiah.
"""

import csv
from collections import defaultdict
from pathlib import Path

BASE = Path(__file__).resolve().parent
FILE_CSV = BASE / "data_karyawan.csv"


def format_rupiah(nilai: float) -> str:
    """Format angka menjadi Rupiah, contoh: 14250000 menjadi Rp14.250.000."""
    return "Rp" + f"{nilai:,.0f}".replace(",", ".")


def main() -> None:
    gaji_per_jabatan: dict[str, list[float]] = defaultdict(list)
    total_karyawan = 0

    try:
        with open(FILE_CSV, mode="r", encoding="utf-8", newline="") as f:
            reader = csv.DictReader(f)
            for baris in reader:
                try:
                    gaji = float(baris["Gaji"])
                except (TypeError, ValueError):
                    print(f"Peringatan: gaji tidak valid, baris dilewati: {baris}")
                    continue
                gaji_per_jabatan[baris["Jabatan"]].append(gaji)
                total_karyawan += 1
    except FileNotFoundError:
        print(f"Error: file {FILE_CSV.name} tidak ditemukan.")
        return

    print("=== Rata-rata Gaji per Jabatan ===")
    print(f"Sumber data: {FILE_CSV.name} ({total_karyawan} karyawan)")
    print()
    print(f"{'Jabatan':<20} {'Jumlah':>6}  {'Rata-rata Gaji':>16}")
    print("-" * 46)
    for jabatan in sorted(gaji_per_jabatan):
        daftar_gaji = gaji_per_jabatan[jabatan]
        rata_rata = sum(daftar_gaji) / len(daftar_gaji)
        print(
            f"{jabatan:<20} {len(daftar_gaji):>6}  "
            f"{format_rupiah(rata_rata):>16}"
        )


if __name__ == "__main__":
    main()
