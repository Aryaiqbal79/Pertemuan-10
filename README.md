# Pertemuan 10 - File Processing dan Serialisasi Data (CSV, JSON)

**Mata kuliah:** Pemrograman Python (Program Studi Sistem Informasi)
**Nama:** Arya Adi Muhammad Iqbal
**NPM:** 20241320018

Repositori ini berisi jawaban soal teori (Bagian A) dan program soal praktik
(Bagian B) dari Modul Bahan Ajar Python Pertemuan 10, dengan topik file
processing dan serialisasi data memakai format CSV dan JSON.

---

## Bagian A - Jawaban Soal Teori

### A.1. Perbedaan mode r, w, dan a

Ketiga mode ini menentukan apa yang terjadi pada isi file yang sudah ada
sebelumnya:

- **Mode `r` (read)** membuka file hanya untuk dibaca. Isi file tidak berubah
  sama sekali. Jika file tidak ada, Python melempar `FileNotFoundError`.
- **Mode `w` (write)** membuka file untuk ditulis, dan isi lama langsung
  dihapus (dikosongkan) begitu file dibuka, sebelum kita menulis apa pun.
  Jika file belum ada, file baru dibuat. Mode ini berbahaya bila salah
  sasaran, karena data lama hilang walaupun program kemudian gagal di tengah
  jalan.
- **Mode `a` (append)** membuka file untuk ditulis dengan posisi penulisan di
  akhir file, sehingga isi lama tetap utuh dan data baru ditambahkan di
  bawahnya. Jika file belum ada, file baru dibuat. Mode ini yang dipakai
  untuk file log.

Singkatnya, `r` tidak mengubah apa pun, `w` menimpa dari nol, dan `a`
menambah di akhir. Untuk file konfigurasi yang memang ingin diganti isinya
dipakai `w`, sedangkan untuk log yang riwayatnya harus dipertahankan dipakai
`a`.

### A.2. Mengapa `with` lebih direkomendasikan daripada `open()` dan `close()` manual

Pernyataan `with` adalah context manager: file yang dibuka di dalamnya
otomatis ditutup begitu blok selesai, baik selesai secara normal maupun karena
exception di tengah blok. Dengan cara manual, penutupan bergantung pada
programmer yang ingat memanggil `close()` di semua jalur keluar program,
termasuk jalur error dan `return` di tengah fungsi. Itu mudah terlewat.

Contoh skenario masalahnya: program membuka file laporan dengan mode `w`,
lalu di tengah penulisan terjadi exception, misalnya data yang akan ditulis
ternyata `None`. Karena `close()` tidak pernah tercapai, buffer tulisan belum
sempat di-flush ke disk, sehingga file laporan bisa kosong atau terpotong
walaupun sebagian data sebenarnya sudah "ditulis". Pada sistem yang berjalan
lama, file yang tidak ditutup juga menahan file handle dan kunci file, sampai
akhirnya sistem kehabisan handle ("Too many open files") atau file tidak bisa
dibuka proses lain. Dengan `with`, semua risiko itu hilang karena penutupan
dijamin oleh bahasa, bukan oleh ingatan programmer.

```python
# Cara yang direkomendasikan
with open("data.csv", encoding="utf-8") as f:
    isi = f.read()
# di titik ini file pasti sudah tertutup
```

### A.3. Perbedaan `read()`, `readline()`, dan `readlines()`

- **`read()`** membaca seluruh isi file sekaligus menjadi satu string.
- **`readline()`** membaca satu baris saja setiap kali dipanggil, lalu
  pemanggilan berikutnya melanjutkan ke baris setelahnya.
- **`readlines()`** membaca seluruh isi file menjadi list, dengan satu elemen
  untuk setiap baris.

Untuk file yang sangat besar, yang paling direkomendasikan adalah membaca
baris per baris dengan iterasi langsung pada objek file, misalnya
`for baris in f:`. Cara ini hanya memuat satu baris ke memori pada satu waktu,
sehingga file berukuran ratusan MB sampai beberapa GB tetap bisa diproses di
komputer biasa. Sebaliknya, `read()` dan `readlines()` memuat seluruh file ke
RAM sekaligus, yang untuk file besar bisa membuat program sangat lambat atau
kehabisan memori. `readline()` juga hemat memori, tetapi iterasi `for` lebih
sederhana dan sama hematnya.

### A.4. Perbedaan `csv.reader` dan `csv.DictReader`

`csv.reader` menghasilkan setiap baris sebagai list, sehingga kolom diakses
dengan indeks angka, misalnya `baris[1]` untuk kolom kedua. Cara ini ringkas,
tetapi rapuh: kalau urutan kolom di file berubah, kode langsung salah membaca
tanpa ada peringatan, dan pembaca kode harus menghafal arti tiap indeks.

`csv.DictReader` memakai baris pertama sebagai header dan menghasilkan setiap
baris sebagai dict, sehingga kolom diakses dengan namanya, misalnya
`baris["Nama"]` dan `baris["Gaji"]`. DictReader lebih menguntungkan ketika
file punya header yang jelas dan kolomnya banyak, karena kode menjadi mudah
dibaca, tidak bergantung pada urutan kolom, dan lebih aman bila suatu saat ada
kolom baru disisipkan di tengah. Kekurangannya hanya sedikit lebih lambat dan
membutuhkan header, jadi untuk file tanpa header atau pemrosesan yang sangat
sederhana, `csv.reader` masih cukup.

### A.5. Fungsi `ensure_ascii` pada `json.dumps()`

Parameter `ensure_ascii` mengatur apakah karakter non-ASCII ditulis apa adanya
atau di-escape menjadi bentuk `\uXXXX`. Secara default nilainya `True`,
sehingga teks seperti "Kopi énak" akan ditulis sebagai `"Kopi \u00e9nak"`.
Hasilnya tetap JSON yang valid dan akan terbaca kembali dengan benar, tetapi
sulit dibaca manusia saat file dibuka langsung.

Untuk teks berbahasa Indonesia, `ensure_ascii=False` lebih baik karena
karakter seperti é, tanda baca khusus, atau nama daerah dan nama orang yang
mengandung karakter non-ASCII tetap tampil apa adanya di file, sehingga file
JSON mudah diperiksa dan diedit manual. Syaratnya, file harus ditulis dengan
encoding UTF-8 agar karakter tersebut tersimpan dengan benar, dan di program
praktik ini keduanya selalu dipakai bersamaan.

### A.6. Perbandingan keamanan CSV, JSON, dan Pickle

CSV dan JSON adalah format data murni: isinya hanya teks, angka, dan struktur
sederhana (list dan dict). Membaca file CSV atau JSON dari sumber lain tidak
menjalankan kode apa pun, risikonya paling sebatas data yang tidak sesuai
format atau nilai yang tidak masuk akal, dan itu bisa ditangani dengan
validasi.

Pickle berbeda jauh. Pickle adalah format serialisasi objek Python, dan proses
`pickle.load()` pada dasarnya merekonstruksi objek dengan menjalankan
instruksi yang tersimpan di dalam file. Artinya, file pickle berbahaya yang
dibuat orang lain bisa menjalankan kode sembarang di komputer kita begitu
di-load, misalnya menghapus file atau membuka koneksi jaringan, tanpa kita
sadari. Karena itu `pickle.load()` hanya boleh dipakai untuk file yang kita
buat sendiri dan kita percayai sepenuhnya, tidak pernah untuk data dari
internet, unggahan pengguna, atau sumber tak terpercaya lainnya. Untuk
pertukaran data antar sistem, JSON adalah pilihan yang aman dan juga bisa
dibaca bahasa pemrograman lain, sedangkan pickle hanya untuk Python.

### A.7. Empat exception umum pada file processing

1. **`FileNotFoundError`**: file yang akan dibuka tidak ada. Contohnya program
   membaca `config_sistem.json`, tetapi file itu terhapus atau program
   dijalankan dari folder yang salah.
2. **`PermissionError`**: program tidak punya izin mengakses file. Contohnya
   mencoba menulis ke folder sistem yang hanya boleh ditulis administrator,
   atau file sedang dikunci proses lain.
3. **`json.JSONDecodeError`**: isi file JSON tidak valid. Contohnya file
   konfigurasi diedit manual lalu ada koma yang hilang atau tanda kutip yang
   tidak ditutup, sehingga `json.load()` gagal mem-parsing isinya.
4. **`UnicodeDecodeError`**: isi file tidak cocok dengan encoding yang dipakai
   untuk membacanya. Contohnya file CSV hasil ekspor Excel yang tersimpan
   dengan encoding Windows-1252 dibaca sebagai UTF-8, lalu muncul karakter
   khusus yang tidak bisa diterjemahkan.

Selain itu masih ada `IsADirectoryError` (path ternyata folder, bukan file)
dan `ValueError` saat konversi tipe gagal, misalnya kolom gaji berisi teks
"lima juta" lalu dipaksa menjadi `float`.

### A.8. Keuntungan `pathlib` dibandingkan `os.path`

Modul `pathlib` memperlakukan path sebagai objek (`Path`), bukan sekadar
string. Keuntungannya: operasi path menjadi lebih mudah dibaca, pemisah folder
ditangani otomatis sesuai sistem operasi, dan banyak operasi umum tersedia
sebagai atribut atau metode yang jelas, tanpa perlu menghafal fungsi-fungsi
`os.path` yang panjang.

Contoh perbandingan:

```python
import os
path = os.path.join("data", "karyawan.csv")
nama = os.path.basename(path)
folder = os.path.dirname(path)
ada = os.path.exists(path)
```

```python
from pathlib import Path
path = Path("data") / "karyawan.csv"   # operator / untuk menggabung path
nama = path.name                       # "karyawan.csv"
folder = path.parent                   # Path("data")
ada = path.exists()
```

Di semua program praktik pertemuan ini, lokasi file ditentukan dengan
`Path(__file__).resolve().parent`, sehingga program tetap menemukan file
datanya walaupun dijalankan dari folder mana pun.

### A.9. Mengapa encoding UTF-8 perlu ditulis eksplisit

Jika encoding tidak disebutkan, Python memakai encoding default sistem operasi,
yang berbeda-beda antar komputer: umumnya UTF-8 di Linux dan macOS, tetapi
sering Windows-1252 atau cp1252 di Windows. Akibatnya program yang berjalan
baik di laptop pembuatnya bisa error atau menghasilkan teks rusak (mojibake,
misalnya "é" berubah menjadi "Ã©") saat dijalankan di komputer lain, dan
kerusakan seperti itu sering baru ketahuan jauh setelah data tersimpan.

Menulis `encoding="utf-8"` secara eksplisit membuat perilaku program sama di
semua komputer, dan UTF-8 sendiri mampu menampung hampir semua karakter
bahasa di dunia, termasuk karakter khusus pada nama dan teks Indonesia. Karena
itu di seluruh program praktik ini setiap `open()` selalu menyebutkan
`encoding="utf-8"`.

### A.10. Prinsip fail-fast pada validasi deserialisasi

Fail-fast artinya kesalahan data dideteksi dan dilaporkan sedini mungkin, tepat
di titik data masuk ke sistem, bukan dibiarkan mengalir dan baru meledak di
tempat lain yang jauh. Saat deserialisasi (membaca CSV atau JSON menjadi data
di program), validasi dilakukan segera: apakah kolom wajib ada, apakah tipe
datanya benar, apakah nilainya masuk akal, misalnya nilai mahasiswa harus pada
rentang 0 sampai 100 dan NIM pada data nilai harus terdaftar di data
mahasiswa.

Tanpa validasi di awal, terjadilah silent failure: program tampak berjalan
normal padahal datanya salah. Contohnya nilai 105 yang lolos begitu saja akan
mengacaukan rata-rata dan transkrip mahasiswa, atau gaji yang terbaca sebagai
teks kosong membuat laporan keuangan diam-diam tidak akurat, dan kesalahan
baru disadari berminggu-minggu kemudian saat data sudah menyebar ke laporan
lain. Di Sistem Informasi, data yang salah tetapi terlihat benar jauh lebih
berbahaya daripada program yang berhenti dengan pesan error yang jelas, karena
keputusan organisasi diambil berdasarkan data tersebut. Dengan fail-fast,
sumber masalah langsung ketahuan, data yang rusak bisa diperbaiki di sumbernya,
dan data yang masuk ke sistem berikutnya bisa dipercaya.

---

## Bagian B - Jawaban Soal Praktik

Semua program dijalankan dari folder ini dengan perintah
`python3 nama_program.py`. Setiap program menentukan lokasi file datanya
relatif terhadap lokasi skrip memakai `pathlib`, selalu memakai `with`,
encoding UTF-8 secara eksplisit, `newline=""` untuk CSV, serta
`ensure_ascii=False` dan `indent=2` untuk JSON.

### B.1. Rata-rata gaji per jabatan (`praktik1_rata_gaji.py`)

Program membaca `data_karyawan.csv` (10 karyawan, 4 jabatan) dengan
`csv.DictReader`, mengelompokkan gaji berdasarkan jabatan, lalu menampilkan
jumlah karyawan dan rata-rata gaji tiap jabatan dalam format Rupiah. Hasilnya:
Manager 2 orang dengan rata-rata Rp14.250.000, Staff Administrasi 3 orang
dengan rata-rata Rp5.500.000, Supervisor 3 orang dengan rata-rata Rp9.000.000,
dan Teknisi 2 orang dengan rata-rata Rp6.750.000.

![Hasil praktik 1](ss_hasil/ss_praktik1_rata_gaji.png)

### B.2. Baca dan modifikasi konfigurasi JSON (`praktik2_config_json.py`)

Program mendemokan dua kasus error lebih dulu, yaitu file tidak ditemukan
(`FileNotFoundError`) dan file JSON rusak (`json.JSONDecodeError`), keduanya
ditangani tanpa membuat program crash. Setelah itu program membaca
`config_sistem.json`, mengubah `pajak_rate` dari 0.11 menjadi 0.12, lalu
menyimpannya kembali. Nilai targetnya tetap, jadi menjalankan program lagi
tidak mengubah apa pun (idempoten) dan program akan melaporkan bahwa
`pajak_rate` sudah 0.12.

![Hasil praktik 2](ss_hasil/ss_praktik2_config_json.png)

### B.3. Konversi CSV ke JSON (`praktik3_convert_csv_json.py`)

Fungsi `convert_csv_to_json()` membaca file CSV, memakai header sebagai key,
mengubah tiap baris menjadi dict di dalam list, lalu menuliskannya ke file
JSON. Demonya mengonversi `data_karyawan.csv` menjadi `karyawan.json` berisi
10 data dengan key NIP, Nama, Jabatan, dan Gaji, dan program menampilkan
ringkasan beserta cuplikan 2 data pertama.

![Hasil praktik 3](ss_hasil/ss_praktik3_convert_csv_json.png)

### B.4. Logging dengan rotasi harian (`praktik4_logging_harian.py`)

Program menulis log dengan format `[timestamp] [LEVEL] pesan` ke file
`logs/app_YYYY-MM-DD.log`, dengan tanggal diambil dari `datetime.now()`
sehingga file log berganti sendiri setiap hari. Demo menulis 5 baris log
dengan level INFO, WARNING, dan ERROR memakai mode append, lalu menampilkan
isi file log hari itu, contohnya `logs/app_2026-12-17.log` pada hasil run di
bawah ini.

![Hasil praktik 4](ss_hasil/ss_praktik4_logging_harian.png)

### B.5. Gabung data mahasiswa dan nilai (`praktik5_gabung_csv_json.py`)

Program membaca `data_mahasiswa.csv` (5 mahasiswa) dan `data_nilai.csv`,
menggabungkannya berdasarkan NIM, lalu menyimpan hasilnya ke
`gabungan_mahasiswa_nilai.json`. Validasi yang terbukti pada output: nilai 105
ditolak karena di luar rentang 0 sampai 100, nilai untuk NIM 20241320999
dilewati karena NIM tersebut tidak ada di data mahasiswa, dan mahasiswa Eko
Prasetyo yang belum punya nilai tetap tampil dengan daftar nilai kosong dan
rata-rata null. Dari 12 baris nilai, 10 diterima dan 2 dilewati. Rata-rata
tertinggi adalah Citra Lestari dengan 92.67, diikuti Arya Adi Muhammad Iqbal
dengan 88.33, Budi Santoso 80.00, dan Dewi Anggraini 72.50.

![Hasil praktik 5](ss_hasil/ss_praktik5_gabung_csv_json.png)

### B.6. Kelas FileManager (`praktik6_file_manager.py`)

Kelas `FileManager` berbasis `pathlib` menyediakan metode `read_csv()`,
`write_csv()`, `read_json()`, `write_json()`, `backup()`, dan `restore()`
dengan best practice modul ini. Demo menulis `demo_produk.csv` dan
`demo_produk.json`, membacanya kembali, membuat backup ke folder `backup/`
dengan penanda waktu pada nama file, mengubah file asli dari 3 menjadi 4
baris, lalu me-restore-nya dan membuktikan isinya kembali persis seperti
semula (3 baris, hasil perbandingan `True`).

![Hasil praktik 6](ss_hasil/ss_praktik6_file_manager.png)

---

## Struktur File

- `README.md`: jawaban teori Bagian A dan dokumentasi praktik Bagian B.
- `praktik1_rata_gaji.py` sampai `praktik6_file_manager.py`: enam program
  praktik.
- `data_karyawan.csv`, `data_mahasiswa.csv`, `data_nilai.csv`: data contoh.
- `config_sistem.json`: konfigurasi setelah dimodifikasi praktik 2.
- `karyawan.json`: hasil konversi praktik 3.
- `gabungan_mahasiswa_nilai.json`: hasil penggabungan praktik 5.
- `demo_produk.csv` dan `demo_produk.json`: file demo FileManager praktik 6.
- `logs/`: file log harian hasil praktik 4.
- `backup/`: file backup demo hasil praktik 6.
- `ss_hasil/`: tangkapan layar hasil menjalankan keenam program.
