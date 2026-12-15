# Naive String Matching: Iteratif vs Rekursif

Tugas Besar **Analisis Kompleksitas Algoritma** (topik 131), kelas IF-05-04, Telkom University Surabaya.

Studi kasus: mencari judul berita yang memuat kata kunci tertentu (misalnya `corona`) di **Indonesian News Title Dataset** (91.017 judul), lalu membandingkan running time algoritma Naive String Matching versi **iteratif** dan **rekursif**, baik secara teori (best, average, worst case) maupun lewat pengukuran nyata.

## Anggota Kelompok

| Nama | NIM |
|---|---|
| I Made Diksatya Wilwadarma | 108072500069 |
| Razan Mahardhika | 108072500084 |
| Ilman Baruna | 108072500147 |

## Struktur Repositori

```
.
├── pseudocode/
│   ├── iteratif.txt            # NaiveSearchIterative
│   └── rekursif.txt            # MatchAt + NaiveSearchRecursive
├── benchmark/
│   ├── naive_search.py         # implementasi iteratif & rekursif
│   ├── benchmark.py            # skrip pengukuran running time
│   ├── hasil_corona.csv        # hasil kasus rata-rata (kata kunci "corona")
│   └── hasil_skenario.csv      # hasil skenario terbaik & terburuk
├── web/                        # aplikasi web perbandingan (Flask + Tailwind + Chart.js)
│   ├── api/                    # backend Python (algoritma, rumus C(n), pengukuran)
│   ├── data/                   # salinan dataset untuk aplikasi web
│   ├── index.html              # tampilan aplikasi
│   ├── requirements.txt
│   └── vercel.json             # konfigurasi deploy Vercel
└── indonesian-news-title.csv   # dataset judul berita (Kaggle)
```

## Algoritma

**Iteratif**: untuk setiap posisi `i = 0..(n − m)`, bandingkan karakter `text[i + j]` dengan `pattern[j]` satu per satu, lalu berhenti di karakter pertama yang tidak cocok.

**Rekursif**: logika yang sama, tetapi perulangan diganti pemanggilan fungsi.
- `MatchAt(text, pattern, i, j)` mencocokkan karakter ke-`j` lalu memanggil dirinya sendiri untuk `j + 1`.
- `NaiveSearchRecursive(text, pattern, i)` mencoba posisi `i`, lalu memanggil dirinya sendiri untuk `i + 1`.

Operasi dasar yang dihitung adalah **satu perbandingan karakter**, dan jumlah totalnya ditulis `C(n)`.

| Kasus (per judul sepanjang L, pattern sepanjang m) | Jumlah perbandingan | Kompleksitas |
|---|---|---|
| Best: pattern cocok di posisi pertama | `m` | O(m) |
| Average: pattern cocok di tengah judul | `⌈(L − m + 1) / 2⌉ · m` | O(L · m) |
| Worst: semua posisi gagal di karakter terakhir | `(L − m + 1) · m` | O(L · m) |

Kedua versi punya jumlah perbandingan yang sama. Versi rekursif lebih lambat karena tambahan biaya pemanggilan fungsi.

## Menjalankan Benchmark

Butuh Python 3, tanpa library tambahan.

```bash
cd benchmark
python benchmark.py
```

Hasil tersimpan sebagai `hasil_corona.csv` dan `hasil_skenario.csv` di folder `benchmark`. Setiap pengukuran diulang 15 kali, lalu diambil mediannya.

### Ringkasan Hasil (N = 91.017 judul, Python 3.10.12)

| Skenario | Iteratif | Rekursif | Rekursif / Iteratif |
|---|---|---|---|
| Terbaik | 43,7 ms | 65,6 ms | 1,5× |
| Rata-rata (`corona`, 17.275 judul cocok) | 275,6 ms | 846,4 ms | 3,1× |
| Terburuk | 1.480,1 ms | 3.150,3 ms | 2,1× |

Running time kedua versi tumbuh linear terhadap jumlah judul N, dan versi iteratif selalu lebih cepat.

## Aplikasi Web

Aplikasi web untuk membandingkan kedua algoritma secara interaktif, lengkap dengan grafik.

**Benchmark Kompleksitas (Best / Average / Worst)**
- Pilih skenario kasus, jumlah judul berita **N**, dan panjang pattern **m**.
- Jumlah operasi `C(n)` dihitung tepat dari panjang setiap judul di dataset.
- Waktu diukur langsung di server Python, lalu ditampilkan bersama kecepatan CPU (juta operasi/detik, ns/operasi, ns/pemanggilan fungsi).
- Grafik running time terhadap N dapat ditampilkan dengan interval linier atau eksponen.

**Mode Search Asli (Dataset CSV Berita)**
- Cari kata kunci sungguhan pada judul berita (tidak membedakan huruf besar/kecil).
- Menampilkan jumlah judul yang cocok, waktu iteratif dan rekursif, `C(n)`, jumlah pemanggilan rekursif, serta daftar judul yang ditemukan.

### Menjalankan di Lokal

```bash
cd web
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

pip install -r requirements.txt
python api/index.py
```

Buka **http://127.0.0.1:5000** di browser.

> Di Windows, hasil waktu bisa sedikit lebih lambat kalau jendela terminal server berada di belakang aplikasi lain, karena Windows menurunkan prioritas proses di latar belakang. Untuk mengambil data, colok charger dan pilih Power mode **Best performance**.

### Endpoint API

| Method | Endpoint | Fungsi |
|---|---|---|
| GET | `/api/health` | Status server dan jumlah judul dataset |
| POST | `/api/run-single` | Hitung 1 titik (`case_id`, `n`, `m`, `mode`) |
| POST | `/api/run-batch` | Hitung beberapa titik N sekaligus untuk grafik (`max_n`, `step_mode`) |
| POST | `/api/search-csv` | Pencarian nyata pada dataset (`keyword`, `n_titles`) |

### Deploy

Folder `web` sudah berisi `vercel.json`, jadi bisa langsung di-deploy ke **Vercel** sebagai Python Serverless Function. Atur *Root Directory* proyek ke `web`.

## Dataset

**Indonesian News Title** dari Kaggle: 91.017 judul berita berbahasa Indonesia. Rata-rata panjang judul 60,4 karakter (terpendek 4, terpanjang 107). Kolom yang dipakai adalah `title`, dan semua judul diubah ke huruf kecil sebelum pencarian.
