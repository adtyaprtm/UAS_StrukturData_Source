# peminjaman.py
# Modul untuk peminjaman buku.
# Struktur data utama: Queue (FIFO) -> peminjam diproses sesuai urutan datang (siapa antre duluan, dilayani duluan)

from utils.helper import clear_screen, jeda


def menu_peminjaman(state):
    while True:
        clear_screen()
        print("=== PEMINJAMAN BUKU ===")
        print("[1] Antre Pinjam Buku (Masuk Antrean)")
        print("[2] Proses Antrean Peminjaman Berikutnya")
        print("[3] Lihat Antrean Saat Ini")
        print("[0] Kembali ke Menu Utama")
        pilihan = input(">> Pilihan: ")

        if pilihan == "1":
            antre_pinjam(state)
        elif pilihan == "2":
            proses_peminjaman(state)
        elif pilihan == "3":
            lihat_antrean(state)
        elif pilihan == "0":
            break
        else:
            print("Pilihan tidak valid.")
            jeda()


def antre_pinjam(state):
    print("\n--- Antre Pinjam Buku ---")
    nama = input("Nama Peminjam : ")
    kode = input("Kode Buku     : ")

    node_buku = state.daftar_buku.cari_by_kode(kode)
    if node_buku is None:
        print("Buku tidak ditemukan.")
        jeda()
        return

    if node_buku.data["stok"] <= 0:
        print("Maaf, stok buku sedang habis.")
        jeda()
        return

    data_pinjam = {"nama_peminjam": nama, "kode_buku": kode}
    state.antrean_pinjam.enqueue(data_pinjam)
    state.catat_riwayat(f"{nama} masuk antrean pinjam buku Kode: {kode}")
    print("Berhasil masuk antrean peminjaman.")
    jeda()


def proses_peminjaman(state):
    print("\n--- Proses Antrean Peminjaman ---")
    if state.antrean_pinjam.is_empty():
        print("Tidak ada antrean yang perlu diproses.")
        jeda()
        return

    data = state.antrean_pinjam.dequeue()  # ambil yang paling depan (FIFO)
    node_buku = state.daftar_buku.cari_by_kode(data["kode_buku"])

    if node_buku is None or node_buku.data["stok"] <= 0:
        print(f"Gagal memproses peminjaman {data['nama_peminjam']}, buku tidak tersedia.")
        jeda()
        return

    node_buku.data["stok"] -= 1
    if node_buku.data["stok"] == 0:
        node_buku.data["status"] = "Habis"

    state.total_dipinjam += 1
    state.catat_riwayat(
        f"{data['nama_peminjam']} meminjam buku '{node_buku.data['judul']}' (Kode: {data['kode_buku']})"
    )
    print(f"Peminjaman berhasil diproses untuk {data['nama_peminjam']}.")
    jeda()


def lihat_antrean(state):
    print("\n--- Antrean Peminjaman ---")
    state.antrean_pinjam.tampilkan()
    jeda()
