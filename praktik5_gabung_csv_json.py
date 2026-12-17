"""Praktik 5: menggabungkan dua file CSV berdasarkan NIM menjadi JSON.

data_mahasiswa.csv berisi data mahasiswa, data_nilai.csv berisi nilai
per mata kuliah. Keduanya digabung berdasarkan NIM lalu disimpan ke
gabungan_mahasiswa_nilai.json.

Validasi yang diterapkan:
- nilai harus berupa angka pada rentang 0 sampai 100,
- NIM pada data nilai yang tidak ada di data mahasiswa dilewati
  dengan peringatan,
- mahasiswa tanpa nilai tetap tampil dengan daftar nilai kosong
  dan rata-rata null,
- file yang tidak ditemukan ditangani tanpa crash.
"""

import csv
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
FILE_MAHASISWA = BASE / "data_mahasiswa.csv"
FILE_NILAI = BASE / "data_nilai.csv"
FILE_HASIL = BASE / "gabungan_mahasiswa_nilai.json"


def baca_mahasiswa(path: Path) -> dict[str, dict]:
    """Baca data mahasiswa menjadi dict dengan NIM sebagai key."""
    mahasiswa: dict[str, dict] = {}
    with open(path, mode="r", encoding="utf-8", newline="") as f:
        for baris in csv.DictReader(f):
            nim = baris["NIM"].strip()
            try:
                semester = int(baris["Semester"])
            except (TypeError, ValueError):
                print(f"Peringatan: semester tidak valid untuk NIM {nim}, dilewati.")
                continue
            mahasiswa[nim] = {
                "nim": nim,
                "nama": baris["Nama"].strip(),
                "prodi": baris["Prodi"].strip(),
                "semester": semester,
                "nilai": [],
                "rata_rata_nilai": None,
            }
    return mahasiswa


def gabungkan_nilai(mahasiswa: dict[str, dict], path: Path) -> tuple[int, int]:
    """Masukkan nilai ke data mahasiswa. Kembalikan (diterima, dilewati)."""
    diterima = 0
    dilewati = 0
    with open(path, mode="r", encoding="utf-8", newline="") as f:
        for baris in csv.DictReader(f):
            nim = baris["NIM"].strip()
            mata_kuliah = baris["MataKuliah"].strip()
            try:
                nilai = float(baris["Nilai"])
            except (TypeError, ValueError):
                print(f"Peringatan: nilai bukan angka untuk NIM {nim}, dilewati.")
                dilewati += 1
                continue
            if not 0 <= nilai <= 100:
                print(
                    f"Peringatan: nilai {nilai:g} untuk NIM {nim} "
                    f"({mata_kuliah}) di luar rentang 0 sampai 100, dilewati."
                )
                dilewati += 1
                continue
            if nim not in mahasiswa:
                print(
                    f"Peringatan: NIM {nim} tidak ada di data mahasiswa, "
                    f"nilai {mata_kuliah} dilewati."
                )
                dilewati += 1
                continue
            mahasiswa[nim]["nilai"].append(
                {"mata_kuliah": mata_kuliah, "nilai": nilai}
            )
            diterima += 1
    return diterima, dilewati


def main() -> None:
    print("=== Gabung Data Mahasiswa dan Nilai ===")
    try:
        mahasiswa = baca_mahasiswa(FILE_MAHASISWA)
        diterima, dilewati = gabungkan_nilai(mahasiswa, FILE_NILAI)
    except FileNotFoundError as e:
        print(f"Error: file tidak ditemukan: {e.filename}")
        return

    hasil = list(mahasiswa.values())
    for data in hasil:
        if data["nilai"]:
            total = sum(item["nilai"] for item in data["nilai"])
            data["rata_rata_nilai"] = round(total / len(data["nilai"]), 2)

    with open(FILE_HASIL, mode="w", encoding="utf-8") as f:
        json.dump(hasil, f, ensure_ascii=False, indent=2)
        f.write("\n")

    print()
    print(f"Mahasiswa terbaca : {len(hasil)}")
    print(f"Nilai diterima    : {diterima}")
    print(f"Nilai dilewati    : {dilewati}")
    print(f"Hasil disimpan ke : {FILE_HASIL.name}")
    print()
    for data in hasil:
        rata = data["rata_rata_nilai"]
        rata_teks = f"{rata:.2f}" if rata is not None else "belum ada nilai"
        print(
            f"- {data['nim']} {data['nama']}: "
            f"{len(data['nilai'])} nilai, rata-rata {rata_teks}"
        )


if __name__ == "__main__":
    main()
