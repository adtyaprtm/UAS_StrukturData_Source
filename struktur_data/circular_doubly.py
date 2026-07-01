# circular_doubly.py
# Struktur data Circular Doubly Linked List, dipakai untuk fitur Sistem Rekomendasi.
# Bisa diputar 2 arah (next & prev) dan kembali melingkar ke awal.

from struktur_data.node import NodeDouble


class CircularDoublyLinkedList:
    def __init__(self):
        self.head = None
        self.jumlah = 0

    def tambah(self, data):
        """Tambah buku rekomendasi baru ke siklus ganda"""
        node_baru = NodeDouble(self._normalisasi_data(data))
        if self.head is None:
            self.head = node_baru
            node_baru.next = node_baru
            node_baru.prev = node_baru
        else:
            last = self.head.prev  # karena melingkar, head.prev = node terakhir
            last.next = node_baru
            node_baru.prev = last
            node_baru.next = self.head
            self.head.prev = node_baru
        self.jumlah += 1

    @staticmethod
    def _normalisasi_data(data):
        if isinstance(data, dict):
            return data
        if data is None:
            return {"kode": "", "judul": "-", "penulis": "-", "tahun": 0, "stok": 0, "status": "Tidak diketahui"}
        return {"kode": "", "judul": str(data), "penulis": "-", "tahun": 0, "stok": 0, "status": "Tidak diketahui"}

    def ke_list(self):
        """Konversi daftar rekomendasi menjadi list biasa untuk disimpan ke JSON."""
        hasil = []
        if self.head is None:
            return hasil
        current = self.head
        for _ in range(self.jumlah):
            hasil.append(current.data)
            current = current.next
        return hasil

    def tampilkan_searah_jarum_jam(self):
        """Tampilkan rekomendasi maju (next), berputar sesuai jumlah node"""
        if self.head is None:
            print("Belum ada rekomendasi.")
            return
        current = self.head
        for i in range(self.jumlah):
            b = current.data
            if isinstance(b, dict):
                print(f"{i + 1}. {b.get('judul', str(b))}")
            else:
                print(f"{i + 1}. {b}")
            current = current.next

    def tampilkan_berlawanan_jarum_jam(self):
        """Tampilkan rekomendasi mundur (prev), manfaatin keunggulan struktur doubly"""
        if self.head is None:
            print("Belum ada rekomendasi.")
            return
        current = self.head.prev  # mulai dari node terakhir
        for i in range(self.jumlah):
            b = current.data
            if isinstance(b, dict):
                print(f"{i + 1}. {b.get('judul', str(b))}")
            else:
                print(f"{i + 1}. {b}")
            current = current.prev
