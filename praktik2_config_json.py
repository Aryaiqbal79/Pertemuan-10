"""Praktik 2: membaca, memodifikasi, dan menyimpan kembali file JSON.

Program membaca config_sistem.json, mengubah nilai pajak_rate menjadi
0.12 (nilai target tetap, jadi menjalankan program berulang kali tidak
mengubah hasil lagi), lalu menyimpan kembali ke file yang sama.
Dua kasus error didemokan lebih dulu: file tidak ditemukan dan file
JSON rusak. Keduanya ditangani tanpa membuat program crash.
"""

import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
FILE_CONFIG = BASE / "config_sistem.json"
PAJAK_RATE_TARGET = 0.12


def baca_config(path: Path) -> dict | None:
    """Baca file JSON. Kembalikan dict, atau None bila terjadi error."""
    try:
        with open(path, mode="r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"  [Error tertangani] File tidak ditemukan: {path.name}")
    except json.JSONDecodeError as e:
        print(f"  [Error tertangani] JSON tidak valid di {path.name}: {e}")
    return None


def simpan_config(path: Path, config: dict) -> None:
    """Tulis dict ke file JSON dengan indentasi 2 spasi."""
    with open(path, mode="w", encoding="utf-8") as f:
        json.dump(config, f, ensure_ascii=False, indent=2)
        f.write("\n")


def main() -> None:
    print("=== Demo 1: file tidak ditemukan ===")
    baca_config(BASE / "config_tidak_ada.json")

    print()
    print("=== Demo 2: file JSON rusak ===")
    file_rusak = BASE / "config_rusak.json"
    with open(file_rusak, mode="w", encoding="utf-8") as f:
        f.write('{"pajak_rate": 0.11, "mode_debug": tru}')
    baca_config(file_rusak)
    file_rusak.unlink()  # file demo dibersihkan lagi

    print()
    print("=== Demo 3: baca, modifikasi, simpan config_sistem.json ===")
    config = baca_config(FILE_CONFIG)
    if config is None:
        print("Konfigurasi gagal dibaca, program berhenti dengan aman.")
        return

    print(f"Isi awal     : {json.dumps(config, ensure_ascii=False)}")
    lama = config.get("pajak_rate")
    config["pajak_rate"] = PAJAK_RATE_TARGET
    simpan_config(FILE_CONFIG, config)
    if lama == PAJAK_RATE_TARGET:
        print(f"pajak_rate sudah {PAJAK_RATE_TARGET}, tidak ada perubahan.")
    else:
        print(f"pajak_rate diubah: {lama} menjadi {PAJAK_RATE_TARGET}")

    hasil = baca_config(FILE_CONFIG)
    print(f"Isi tersimpan: {json.dumps(hasil, ensure_ascii=False)}")
    print(f"File {FILE_CONFIG.name} berhasil diperbarui.")


if __name__ == "__main__":
    main()
