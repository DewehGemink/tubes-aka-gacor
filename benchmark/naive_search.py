"""Naive String Matching versi iteratif dan rekursif.
Tugas Besar AKA, topik 131: pencarian kata kunci pada judul berita.
Terjemahan langsung pseudocode iteratif.txt dan rekursif.txt (Bagian B laporan).
"""
import sys

sys.setrecursionlimit(10000)


def naive_search_iterative(text, pattern):
    n, m = len(text), len(pattern)
    if m == 0:
        return True
    if m > n:
        return False
    for i in range(n - m + 1):              # geser posisi pola
        j = 0
        while j < m and text[i + j] == pattern[j]:
            j += 1                          # huruf cocok, cek huruf berikutnya
        if j == m:
            return True                     # semua huruf cocok
    return False


def match_at(text, pattern, i, j):
    if j == len(pattern):                   # semua huruf cocok
        return True
    if text[i + j] != pattern[j]:           # ada huruf yang beda
        return False
    return match_at(text, pattern, i, j + 1)


def naive_search_recursive(text, pattern, i=0):
    n, m = len(text), len(pattern)
    if m == 0:
        return True
    if i > n - m:                           # semua posisi sudah dicoba
        return False
    if match_at(text, pattern, i, 0):
        return True
    return naive_search_recursive(text, pattern, i + 1)


if __name__ == "__main__":
    # contoh singkat: python naive_search.py
    judul = "kasus corona di surabaya bertambah"
    print(naive_search_iterative(judul, "corona"), naive_search_recursive(judul, "corona"))  # True True
    print(naive_search_iterative(judul, "banjir"), naive_search_recursive(judul, "banjir"))  # False False
