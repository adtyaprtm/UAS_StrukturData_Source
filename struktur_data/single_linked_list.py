# single_linked_list.py
# Struktur data Single Linked List, dipakai untuk menyimpan data Inventaris Buku.
# Operasi dasar: tambah, hapus, cari, ubah, dan tampilkan semua data (traverse).

from struktur_data.node import Node


class SingleLinkedList:
    def __init__(self):
        self.head = None
        self.jumlah = 0  # menghitung total node biar gampang dipakai di laporan

    def tambah(self, data):
        """Tambah buku baru di akhir list (append)"""
        node_baru = Node(data)
        if self.head is None:
            self.head = node_baru
        else:
            current = self.head
            while current.next is not None:
                current = current.next
            current.next = node_baru
        self.jumlah += 1

    def cari_by_kode(self, kode_buku):
        """Cari node buku berdasarkan kode buku, return node atau None"""
        current = self.head
        while current is not None:
            if current.data["kode"] == kode_buku:
                return current
            current = current.next
        return None

    def hapus(self, kode_buku):
        """Hapus buku berdasarkan kode buku"""
        current = self.head
        prev = None

        while current is not None:
            if current.data["kode"] == kode_buku:
                if prev is None:
                    # node yang dihapus adalah head
                    self.head = current.next
                else:
                    prev.next = current.next
                self.jumlah -= 1
                return True
            prev = current
            current = current.next
        return False

    def ke_list(self):
        """Konversi semua isi linked list menjadi python list biasa (untuk searching/sorting)"""
        hasil = []
        current = self.head
        while current is not None:
            hasil.append(current.data)
            current = current.next
        return hasil

    def tampilkan(self):
        """Cetak semua data buku ke layar"""
        if self.head is None:
            print("Belum ada data buku.")
            return

        current = self.head
        no = 1
        print(f"{'No':<4}{'Kode':<8}{'Judul':<25}{'Penulis':<20}{'Tahun':<7}{'Stok':<6}")
        print("-" * 70)
        while current is not None:
            b = current.data
            print(f"{no:<4}{b['kode']:<8}{b['judul']:<25}{b['penulis']:<20}{b['tahun']:<7}{b['stok']:<6}")
            current = current.next
            no += 1
