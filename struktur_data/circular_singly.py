# circular_singly.py
# Struktur data Circular Singly Linked List, dipakai untuk fitur Buku Favorit.
# Node terakhir terhubung kembali ke node pertama (siklus tunggal).

from struktur_data.node import Node


class CircularSinglyLinkedList:
    def __init__(self):
        self.head = None
        self.jumlah = 0

    def tambah(self, data):
        """Tambah buku favorit baru, list tetap melingkar (node terakhir -> head)"""
        node_baru = Node(self._normalisasi_data(data))
        if self.head is None:
            self.head = node_baru
            node_baru.next = self.head  # nunjuk ke diri sendiri (siklus 1 elemen)
        else:
            current = self.head
            while current.next != self.head:
                current = current.next
            current.next = node_baru
            node_baru.next = self.head
        self.jumlah += 1

    @staticmethod
    def _normalisasi_data(data):
        if isinstance(data, dict):
            return data
        if data is None:
            return {"kode": "", "judul": "-", "penulis": "-", "tahun": 0, "stok": 0, "status": "Tidak diketahui"}
        return {"kode": "", "judul": str(data), "penulis": "-", "tahun": 0, "stok": 0, "status": "Tidak diketahui"}

    def hapus(self, kode_buku):
        """Hapus buku favorit berdasarkan kode, tetap menjaga siklus"""
        if self.head is None:
            return False

        current = self.head
        prev = None

        for _ in range(self.jumlah):
            if current.data["kode"] == kode_buku:
                if current == self.head:
                    if current.next == self.head:
                        # hanya ada 1 elemen
                        self.head = None
                    else:
                        # cari node terakhir untuk diarahkan ke head baru
                        last = self.head
                        while last.next != self.head:
                            last = last.next
                        self.head = current.next
                        last.next = self.head
                else:
                    prev.next = current.next
                self.jumlah -= 1
                return True
            prev = current
            current = current.next
        return False

    def ke_list(self):
        """Konversi daftar favorit menjadi list biasa untuk disimpan ke JSON."""
        hasil = []
        if self.head is None:
            return hasil
        current = self.head
        for _ in range(self.jumlah):
            hasil.append(current.data)
            current = current.next
        return hasil

    def tampilkan(self):
        """Tampilkan semua buku favorit, berputar sebanyak jumlah node (bukan infinite loop)"""
        if self.head is None:
            print("Belum ada buku favorit.")
            return
        current = self.head
        for i in range(self.jumlah):
            b = current.data
            if isinstance(b, dict):
                judul = b.get("judul", str(b))
                kode = b.get("kode", "-")
                print(f"{i + 1}. {judul} (Kode: {kode})")
            else:
                print(f"{i + 1}. {b}")
            current = current.next
