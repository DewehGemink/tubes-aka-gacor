"""Pengukuran running time Naive String Matching iteratif vs rekursif.
Tugas Besar AKA, topik 131: pencarian kata kunci pada judul berita.
Algoritmanya ada di naive_search.py (folder yang sama).

Jalankan dari dalam folder benchmark:   python benchmark.py
Hasil:
  hasil_corona.csv   -> kasus rata-rata, kata kunci "corona" pada judul asli (Tabel D.1 dan Gambar 1)
  hasil_skenario.csv -> skenario terbaik dan terburuk (Tabel D.3)
"""
import csv
import statistics
import time

from naive_search import naive_search_iterative, naive_search_recursive

# ======================================================================
# PENGUKURAN RUNNING TIME
# ======================================================================

KATA_KUNCI = "corona"
ULANGAN = 15                                # setiap pengukuran diulang 15 kali, diambil median

# Baca semua judul berita dari dataset (bagian ini TIDAK ikut diukur waktunya)
with open("../indonesian-news-title.csv", encoding="utf-8") as f:
    semua_judul = [baris["title"].lower() for baris in csv.DictReader(f) if baris["title"]]

# N = jumlah judul; titik terakhir = seluruh dataset
UKURAN_INPUT = [1, 10, 100, 500, 1000, 2000, 5000, 10000, 20000, 50000, len(semua_judul)]


def ukur(algoritma, data):
    """Jalankan algoritma pada semua judul, ulang 15 kali, ambil waktu tengahnya (median)."""
    semua_waktu = []
    for _ in range(ULANGAN):
        mulai = time.perf_counter()                                            # stopwatch mulai
        ketemu = sum(1 for judul in data if algoritma(judul, KATA_KUNCI))      # hitung judul yang cocok
        semua_waktu.append(time.perf_counter() - mulai)                        # stopwatch berhenti
    return statistics.median(semua_waktu) * 1000, ketemu                       # dalam milidetik


# ======================================================================
# SKENARIO TERBAIK DAN TERBURUK
# ======================================================================
# Terbaik : kata kunci = 6 huruf pertama setiap judul, jadi langsung cocok di posisi i = 0 (m perbandingan).
# Terburuk: setiap judul diganti huruf "a" sepanjang judul aslinya, kata kunci "aaaaab".
#           Di setiap posisi 5 huruf pertama cocok lalu gagal di huruf terakhir: (n - m + 1) * m perbandingan.
#           Total karakter sama persis dengan judul asli.
UKURAN_SKENARIO = [1000, 10000, 50000, len(semua_judul)]


def ukur_skenario(algoritma, data, pola):
    """Seperti ukur(), tetapi setiap judul boleh punya kata kunci sendiri (pola[k] untuk data[k])."""
    semua_waktu = []
    for _ in range(ULANGAN):
        mulai = time.perf_counter()
        ketemu = sum(1 for judul, p in zip(data, pola) if algoritma(judul, p))
        semua_waktu.append(time.perf_counter() - mulai)
    return statistics.median(semua_waktu) * 1000, ketemu


def jalankan_rata_rata():
    with open("hasil_corona.csv", "w", newline="") as f:
        tulis = csv.writer(f)
        tulis.writerow(["n_judul", "total_karakter", "iteratif_ms", "rekursif_ms", "ditemukan"])
        print("KASUS RATA-RATA (corona): N, total karakter, iteratif (ms), rekursif (ms), judul ditemukan")

        for N in UKURAN_INPUT:
            data = semua_judul[:N]                          # ambil N judul pertama
            waktu_iteratif, ketemu = ukur(naive_search_iterative, data)
            waktu_rekursif, _ = ukur(naive_search_recursive, data)
            total_karakter = sum(len(judul) for judul in data)

            tulis.writerow([N, total_karakter, round(waktu_iteratif, 4), round(waktu_rekursif, 4), ketemu])
            print(N, total_karakter, round(waktu_iteratif, 3), round(waktu_rekursif, 3), ketemu)


def jalankan_skenario():
    with open("hasil_skenario.csv", "w", newline="") as f:
        tulis = csv.writer(f)
        tulis.writerow(["skenario", "n_judul", "total_karakter", "iteratif_ms", "rekursif_ms", "ditemukan"])
        print("SKENARIO: skenario, N, total karakter, iteratif (ms), rekursif (ms), judul ditemukan")

        for N in UKURAN_SKENARIO:
            asli = semua_judul[:N]
            kasus = {
                "terbaik": (asli, [judul[:6] for judul in asli]),
                "terburuk": (["a" * len(judul) for judul in asli], ["aaaaab"] * N),
            }
            for nama, (data, pola) in kasus.items():
                waktu_iteratif, ketemu = ukur_skenario(naive_search_iterative, data, pola)
                waktu_rekursif, _ = ukur_skenario(naive_search_recursive, data, pola)
                total_karakter = sum(len(judul) for judul in data)

                tulis.writerow([nama, N, total_karakter, round(waktu_iteratif, 4), round(waktu_rekursif, 4), ketemu])
                print(nama, N, total_karakter, round(waktu_iteratif, 3), round(waktu_rekursif, 3), ketemu)


if __name__ == "__main__":
    jalankan_rata_rata()
    jalankan_skenario()
