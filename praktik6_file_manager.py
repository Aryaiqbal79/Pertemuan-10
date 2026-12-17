"""Praktik 6: kelas FileManager berbasis pathlib.

FileManager menyediakan metode read_csv(), write_csv(), read_json(),
write_json(), backup(), dan restore() dengan best practice modul ini:
selalu memakai with, encoding utf-8 secara eksplisit, newline="" untuk
CSV, serta ensure_ascii=False dan indent=2 untuk JSON.
Backup disimpan ke folder backup/ dengan penanda waktu pada nama file.
"""

import csv
import json
import shutil
from datetime import datetime
from pathlib import Path

BASE = Path(__file__).resolve().parent


class FileManager:
    """Pengelola file CSV dan JSON dengan fitur backup dan restore."""

    def __init__(self, folder_backup: Path) -> None:
        self.folder_backup = Path(folder_backup)
        self.folder_backup.mkdir(parents=True, exist_ok=True)

    def read_csv(self, path: Path) -> list[dict]:
        """Baca CSV menjadi list of dict (header menjadi key)."""
        with open(path, mode="r", encoding="utf-8", newline="") as f:
            return [dict(baris) for baris in csv.DictReader(f)]

    def write_csv(self, path: Path, data: list[dict], fieldnames: list[str]) -> None:
        """Tulis list of dict ke CSV beserta header-nya."""
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, mode="w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(data)

    def read_json(self, path: Path):
        """Baca file JSON dan kembalikan isinya."""
        with open(path, mode="r", encoding="utf-8") as f:
            return json.load(f)

    def write_json(self, path: Path, data) -> None:
        """Tulis data ke file JSON dengan indentasi 2 spasi."""
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, mode="w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
            f.write("\n")

    def backup(self, path: Path) -> Path:
        """Salin file ke folder backup dengan penanda waktu. Kembalikan path backup."""
        path = Path(path)
        if not path.exists():
            raise FileNotFoundError(f"File tidak ditemukan: {path}")
        penanda = datetime.now().strftime("%Y%m%d_%H%M%S")
        tujuan = self.folder_backup / f"{path.stem}_{penanda}{path.suffix}"
        shutil.copy2(path, tujuan)
        return tujuan

    def restore(self, path_backup: Path, tujuan: Path) -> None:
        """Kembalikan file dari backup ke lokasi tujuan."""
        path_backup = Path(path_backup)
        if not path_backup.exists():
            raise FileNotFoundError(f"File backup tidak ditemukan: {path_backup}")
        tujuan = Path(tujuan)
        tujuan.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(path_backup, tujuan)


def main() -> None:
    fm = FileManager(BASE / "backup")
    file_csv = BASE / "demo_produk.csv"
    file_json = BASE / "demo_produk.json"

    produk = [
        {"kode": "P001", "nama": "Kopi Arabika 200 gram", "harga": "45000"},
        {"kode": "P002", "nama": "Teh Melati 100 gram", "harga": "28000"},
        {"kode": "P003", "nama": "Gula Aren 500 gram", "harga": "32000"},
    ]

    print("=== Demo FileManager ===")
    fm.write_csv(file_csv, produk, ["kode", "nama", "harga"])
    print(f"1. write_csv : {file_csv.name} ditulis ({len(produk)} baris)")
    fm.write_json(file_json, produk)
    print(f"2. write_json: {file_json.name} ditulis")

    dari_csv = fm.read_csv(file_csv)
    print(f"3. read_csv  : terbaca {len(dari_csv)} baris, baris pertama {dari_csv[0]}")
    dari_json = fm.read_json(file_json)
    print(f"4. read_json : terbaca {len(dari_json)} item, item pertama {dari_json[0]}")

    path_backup = fm.backup(file_csv)
    print(f"5. backup    : {file_csv.name} dicadangkan ke backup/{path_backup.name}")

    produk_diubah = produk + [
        {"kode": "P004", "nama": "Produk Tambahan Sementara", "harga": "99999"}
    ]
    fm.write_csv(file_csv, produk_diubah, ["kode", "nama", "harga"])
    print(f"6. File asli diubah, sekarang {len(fm.read_csv(file_csv))} baris")

    fm.restore(path_backup, file_csv)
    hasil_restore = fm.read_csv(file_csv)
    print(f"7. restore   : isi dikembalikan, sekarang {len(hasil_restore)} baris")
    print(f"   Isi sama seperti semula: {hasil_restore == produk}")


if __name__ == "__main__":
    main()
