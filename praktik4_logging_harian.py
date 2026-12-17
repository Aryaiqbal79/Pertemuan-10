"""Praktik 4: logging sederhana dengan rotasi harian.

Setiap pesan log ditulis ke file logs/app_YYYY-MM-DD.log, dengan tanggal
diambil dari hari ini (datetime.now()), sehingga file log berganti
sendiri setiap hari. Format tiap baris: [timestamp] [LEVEL] pesan.
Mode append dipakai agar log lama di hari yang sama tidak tertimpa.
"""

from datetime import datetime
from pathlib import Path

BASE = Path(__file__).resolve().parent
FOLDER_LOG = BASE / "logs"


def file_log_hari_ini() -> Path:
    """Path file log untuk tanggal hari ini."""
    tanggal = datetime.now().strftime("%Y-%m-%d")
    return FOLDER_LOG / f"app_{tanggal}.log"


def tulis_log(level: str, pesan: str) -> None:
    """Tulis satu baris log ke file log hari ini."""
    FOLDER_LOG.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    baris = f"[{timestamp}] [{level}] {pesan}"
    with open(file_log_hari_ini(), mode="a", encoding="utf-8") as f:
        f.write(baris + "\n")
    print(baris)


def main() -> None:
    print("=== Logging Harian ===")
    print(f"File log hari ini: logs/{file_log_hari_ini().name}")
    print()
    print("Menulis log:")
    tulis_log("INFO", "Aplikasi dimulai")
    tulis_log("INFO", "Pengguna arya berhasil login")
    tulis_log("WARNING", "Percobaan login gagal 2 kali untuk pengguna tamu")
    tulis_log("ERROR", "Koneksi ke database gagal, mencoba ulang")
    tulis_log("INFO", "Koneksi ke database berhasil dipulihkan")

    print()
    print(f"Isi file logs/{file_log_hari_ini().name}:")
    with open(file_log_hari_ini(), mode="r", encoding="utf-8") as f:
        print(f.read(), end="")


if __name__ == "__main__":
    main()
