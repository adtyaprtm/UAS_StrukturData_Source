# main.py
# Entry point program Sistem Manajemen Perpustakaan Digital
# Jalankan dengan: python main.py

from state import SistemPerpustakaan
from modul.kelola_buku import menu_kelola_buku
from modul.peminjaman import menu_peminjaman
from modul.pengembalian import menu_pengembalian
from modul.searching import menu_searching
from modul.sorting import menu_sorting
from modul.operasi_tree import menu_operasi_tree
from modul.laporan import menu_laporan
from utils.helper import clear_screen, jeda


def tampilkan_menu_utama():
    print("=== SISTEM PERPUSTAKAAN DIGITAL ===\n")
    print("[1] Kelola Buku")
    print("[2] Peminjaman")
    print("[3] Pengembalian")
    print("[4] Searching Engine")
    print("[5] Sorting Engine")
    print("[6] Operasi Tree")
    print("[7] Laporan Sistem")
    print("[0] Keluar\n")


def main():
    state = SistemPerpustakaan()  # satu wadah data yang dipakai sepanjang program berjalan

    # Program WAJIB tetap berjalan (loop) sampai user memilih keluar [0]
    while True:
        clear_screen()
        tampilkan_menu_utama()
        pilihan = input(">> Masukkan pilihan Anda: ")

        if pilihan == "1":
            menu_kelola_buku(state)
        elif pilihan == "2":
            menu_peminjaman(state)
        elif pilihan == "3":
            menu_pengembalian(state)
        elif pilihan == "4":
            menu_searching(state)
        elif pilihan == "5":
            menu_sorting(state)
        elif pilihan == "6":
            menu_operasi_tree(state)
        elif pilihan == "7":
            menu_laporan(state)
        elif pilihan == "0":
            print("\nTerima kasih telah menggunakan Sistem Perpustakaan Digital!")
            break
        else:
            print("Pilihan tidak valid, silakan coba lagi.")
            jeda()


if __name__ == "__main__":
    main()
