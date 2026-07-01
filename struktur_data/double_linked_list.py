# double_linked_list.py
# Struktur data Double Linked List, dipakai untuk menyimpan Riwayat Aktivitas.
# Bisa ditelusuri dua arah: maju (next) dan mundur (prev)

from struktur_data.node import NodeDouble


class DoubleLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.jumlah = 0

    def tambah(self, data):
        """Tambah riwayat baru di akhir (paling baru selalu di tail)"""
        node_baru = NodeDouble(data)
        if self.head is None:
            self.head = node_baru
            self.tail = node_baru
        else:
            node_baru.prev = self.tail
            self.tail.next = node_baru
            self.tail = node_baru
        self.jumlah += 1

    def ke_list(self):
        """Konversi riwayat menjadi list biasa untuk disimpan ke JSON."""
        hasil = []
        current = self.head
        while current is not None:
            hasil.append(current.data)
            current = current.next
        return hasil

    def tampilkan_maju(self, batas=None):
        """Tampilkan riwayat dari yang paling lama ke paling baru"""
        if self.head is None:
            print("Belum ada riwayat aktivitas.")
            return
        current = self.head
        no = 1
        while current is not None:
            if batas and no > batas:
                break
            print(f"{no}. {current.data}")
            current = current.next
            no += 1

    def tampilkan_mundur(self, batas=None):
        """Tampilkan riwayat dari yang paling baru ke paling lama (kebalik, manfaatin prev)"""
        if self.tail is None:
            print("Belum ada riwayat aktivitas.")
            return
        current = self.tail
        no = 1
        while current is not None:
            if batas and no > batas:
                break
            print(f"{no}. {current.data}")
            current = current.prev
            no += 1
