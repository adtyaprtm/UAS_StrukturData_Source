# pengembalian.py
# Modul untuk pengembalian buku.
# Stok buku di Single Linked List akan bertambah lagi, dan dicatat ke riwayat aktivitas.

from utils.helper import clear_screen, jeda


def menu_pengembalian(state):
    clear_screen()
    print("=== PENGEMBALIAN BUKU ===")
    kode = input("Masukkan kode buku yang dikembalikan: ")
    nama = input("Nama yang mengembalikan: ")

    node_buku = state.daftar_buku.cari_by_kode(kode)
    if node_buku is None:
        print("Buku tidak ditemukan dalam sistem.")
        jeda()
        return

    node_buku.data["stok"] += 1
    node_buku.data["status"] = "Tersedia"

    state.catat_riwayat(f"{nama} mengembalikan buku '{node_buku.data['judul']}' (Kode: {kode})")
    print("Pengembalian buku berhasil dicatat. Terima kasih!")
    jeda()
