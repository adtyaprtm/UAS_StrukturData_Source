# laporan.py
# Modul Laporan Sistem, menampilkan ringkasan statistik dari seluruh struktur data
# dan riwayat aktivitas (Double Linked List)

from utils.helper import clear_screen, jeda


def menu_laporan(state):
    while True:
        clear_screen()
        print("=== LAPORAN SISTEM ===")
        print("[1] Statistik Umum")
        print("[2] Riwayat Aktivitas (Terlama -> Terbaru)")
        print("[3] Riwayat Aktivitas (Terbaru -> Terlama)")
        print("[0] Kembali ke Menu Utama")
        pilihan = input(">> Pilihan: ")

        if pilihan == "1":
            statistik_umum(state)
        elif pilihan == "2":
            print("\n--- Riwayat Aktivitas (Maju) ---")
            state.riwayat.tampilkan_maju()
            jeda()
        elif pilihan == "3":
            print("\n--- Riwayat Aktivitas (Mundur) ---")
            state.riwayat.tampilkan_mundur()
            jeda()
        elif pilihan == "0":
            break
        else:
            print("Pilihan tidak valid.")
            jeda()


def statistik_umum(state):
    print("\n--- Statistik Umum Perpustakaan ---")
    print(f"Total Judul Buku       : {state.daftar_buku.jumlah}")
    print(f"Total Buku Dipinjam    : {state.total_dipinjam}")
    print(f"Antrean Menunggu       : {state.antrean_pinjam.jumlah}")
    print(f"Total Buku Favorit     : {state.favorit.jumlah}")
    print(f"Total Riwayat Aktivitas: {state.riwayat.jumlah}")
    print(f"Tinggi Tree (BST)      : {state.tree_buku.tinggi()}")
    jeda()
