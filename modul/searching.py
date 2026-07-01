# searching.py
# Modul Searching Engine, berisi implementasi Linear Search dan Binary Search.
# Data diambil dari Single Linked List, dikonversi ke list biasa untuk diproses.

from utils.helper import clear_screen, jeda


def menu_searching(state):
    clear_screen()
    print("=== SEARCHING ENGINE ===")
    print("[1] Linear Search (berdasarkan Judul)")
    print("[2] Binary Search (berdasarkan Kode Buku, data harus terurut)")
    pilihan = input(">> Pilihan: ")

    daftar = state.daftar_buku.ke_list()
    if not daftar:
        print("Belum ada data buku.")
        jeda()
        return

    if pilihan == "1":
        kata_kunci = input("Masukkan judul buku yang dicari: ")
        hasil, jumlah_langkah = linear_search(daftar, kata_kunci)
        if hasil:
            print(f"\nDitemukan: {hasil['judul']} (Kode: {hasil['kode']})")
        else:
            print("\nBuku tidak ditemukan.")
        print(f"Jumlah langkah pencarian: {jumlah_langkah}")

    elif pilihan == "2":
        kode_dicari = input("Masukkan kode buku yang dicari: ")
        # binary search butuh data terurut dulu berdasarkan kode
        daftar_terurut = sorted(daftar, key=lambda x: x["kode"])
        hasil, jumlah_langkah = binary_search(daftar_terurut, kode_dicari)
        if hasil:
            print(f"\nDitemukan: {hasil['judul']} (Kode: {hasil['kode']})")
        else:
            print("\nBuku tidak ditemukan.")
        print(f"Jumlah langkah pencarian: {jumlah_langkah}")
    else:
        print("Pilihan tidak valid.")

    jeda()


def linear_search(daftar, kata_kunci):
    """
    Linear Search: O(n)
    Mengecek satu per satu data dari awal sampai ketemu (judul mengandung kata kunci)
    """
    langkah = 0
    for buku in daftar:
        langkah += 1
        if kata_kunci.lower() in buku["judul"].lower():
            return buku, langkah
    return None, langkah


def binary_search(daftar_terurut, kode_dicari):
    """
    Binary Search: O(log n)
    Data WAJIB sudah terurut. Membagi pencarian menjadi setengah terus-menerus.
    """
    kiri = 0
    kanan = len(daftar_terurut) - 1
    langkah = 0

    while kiri <= kanan:
        langkah += 1
        tengah = (kiri + kanan) // 2
        if daftar_terurut[tengah]["kode"] == kode_dicari:
            return daftar_terurut[tengah], langkah
        elif daftar_terurut[tengah]["kode"] < kode_dicari:
            kiri = tengah + 1
        else:
            kanan = tengah - 1

    return None, langkah
