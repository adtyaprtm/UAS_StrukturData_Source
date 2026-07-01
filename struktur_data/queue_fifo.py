# queue_fifo.py
# Struktur data Queue (FIFO - First In First Out), dipakai untuk antrean Peminjaman buku.
# Dibangun dari Node sendiri, bukan pakai collections.deque

from struktur_data.node import Node


class Queue:
    def __init__(self):
        self.front = None  # depan antrean (yang akan diproses duluan)
        self.rear = None   # belakang antrean (tempat masuk antrean baru)
        self.jumlah = 0

    def is_empty(self):
        return self.front is None

    def enqueue(self, data):
        """Masukkan data baru ke akhir antrean (orang baru mengantre pinjam buku)"""
        node_baru = Node(data)
        if self.is_empty():
            self.front = node_baru
            self.rear = node_baru
        else:
            self.rear.next = node_baru
            self.rear = node_baru
        self.jumlah += 1

    def dequeue(self):
        """Keluarkan data paling depan (yang paling duluan antre diproses duluan)"""
        if self.is_empty():
            return None
        data = self.front.data
        self.front = self.front.next
        if self.front is None:
            self.rear = None
        self.jumlah -= 1
        return data

    def ke_list(self):
        """Konversi antrean menjadi list biasa untuk disimpan ke JSON."""
        hasil = []
        current = self.front
        while current is not None:
            hasil.append(current.data)
            current = current.next
        return hasil

    def tampilkan(self):
        """Tampilkan semua antrean peminjaman yang masih menunggu diproses"""
        if self.is_empty():
            print("Tidak ada antrean peminjaman.")
            return
        current = self.front
        no = 1
        print("Daftar Antrean Peminjaman:")
        while current is not None:
            p = current.data
            print(f"{no}. {p['nama_peminjam']} -> Buku: {p['kode_buku']}")
            current = current.next
            no += 1
