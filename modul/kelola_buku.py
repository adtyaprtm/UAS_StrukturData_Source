# kelola_buku.py
# Modul untuk mengelola data buku (tambah, lihat, ubah, hapus)
# Struktur data utama: Single Linked List

from utils.helper import clear_screen, jeda, input_angka


def menu_kelola_buku(state):
    while True:
        clear_screen()
        print("=== KELOLA BUKU ===")
        print("[1] Tambah Buku")
        print("[2] Lihat Semua Buku")
        print("[3] Ubah Data Buku")
        print("[4] Hapus Buku")
        print("[5] Tandai Sebagai Favorit")
        print("[0] Kembali ke Menu Utama")
        pilihan = input(">> Pilihan: ")

        if pilihan == "1":
            tambah_buku(state)
        elif pilihan == "2":
            lihat_buku(state)
        elif pilihan == "3":
            ubah_buku(state)
        elif pilihan == "4":
            hapus_buku(state)
        elif pilihan == "5":
            tandai_favorit(state)
        elif pilihan == "0":
            break
        else:
            print("Pilihan tidak valid.")
            jeda()


def tambah_buku(state):
    print("\n--- Tambah Buku Baru ---")
    kode = input("Kode Buku   : ")

    # cek supaya kode tidak duplikat
    if state.daftar_buku.cari_by_kode(kode) is not None:
        print("Kode buku sudah ada! Gunakan kode lain.")
        jeda()
        return

    judul = input("Judul Buku  : ")
    penulis = input("Penulis     : ")
    tahun = input_angka("Tahun Terbit: ")
    stok = input_angka("Jumlah Stok : ")

    data_buku = {
        "kode": kode,
        "judul": judul,
        "penulis": penulis,
        "tahun": tahun,
        "stok": stok,
        "status": "Tersedia" if stok > 0 else "Habis",
    }

    state.daftar_buku.tambah(data_buku)
    state.tree_buku.insert(data_buku)  # ikut disimpan ke BST untuk operasi tree
    state.catat_riwayat(f"Menambahkan buku '{judul}' (Kode: {kode})")

    print("Buku berhasil ditambahkan!")
    jeda()


def lihat_buku(state):
    print("\n--- Daftar Semua Buku ---")
    state.daftar_buku.tampilkan()
    jeda()


def ubah_buku(state):
    print("\n--- Ubah Data Buku ---")
    kode = input("Masukkan kode buku yang akan diubah: ")
    node = state.daftar_buku.cari_by_kode(kode)

    if node is None:
        print("Buku tidak ditemukan.")
        jeda()
        return

    print(f"Data lama -> Judul: {node.data['judul']}, Penulis: {node.data['penulis']}, Stok: {node.data['stok']}")
    judul_baru = input("Judul baru (kosongkan jika tidak ganti): ")
    stok_baru = input("Stok baru (kosongkan jika tidak ganti): ")

    if judul_baru.strip() != "":
        node.data["judul"] = judul_baru
    if stok_baru.strip() != "":
        node.data["stok"] = int(stok_baru)
        node.data["status"] = "Tersedia" if int(stok_baru) > 0 else "Habis"

    state.catat_riwayat(f"Mengubah data buku Kode: {kode}")
    print("Data buku berhasil diperbarui.")
    jeda()


def hapus_buku(state):
    print("\n--- Hapus Buku ---")
    kode = input("Masukkan kode buku yang akan dihapus: ")
    berhasil = state.daftar_buku.hapus(kode)

    if berhasil:
        state.tree_buku.hapus(kode)
        state.catat_riwayat(f"Menghapus buku Kode: {kode}")
        print("Buku berhasil dihapus.")
    else:
        print("Buku tidak ditemukan.")
    jeda()


def tandai_favorit(state):
    print("\n--- Tandai Buku Favorit ---")
    kode = input("Masukkan kode buku: ")
    node = state.daftar_buku.cari_by_kode(kode)

    if node is None:
        print("Buku tidak ditemukan.")
        jeda()
        return

    state.favorit.tambah(node.data)
    state.rekomendasi.tambah(node.data)  # buku favorit otomatis ikut jadi bahan rekomendasi
    state.catat_riwayat(f"Menandai buku '{node.data['judul']}' sebagai favorit")
    print("Buku berhasil ditandai sebagai favorit!")
    jeda()
