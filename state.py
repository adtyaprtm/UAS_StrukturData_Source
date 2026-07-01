# state.py
# Wadah utama yang menyimpan semua instance struktur data dalam satu sistem.
# Dipakai supaya semua modul (kelola_buku, peminjaman, dll) bisa akses data yang sama.

import json
import os

from struktur_data.single_linked_list import SingleLinkedList
from struktur_data.queue_fifo import Queue
from struktur_data.double_linked_list import DoubleLinkedList
from struktur_data.circular_singly import CircularSinglyLinkedList
from struktur_data.circular_doubly import CircularDoublyLinkedList
from struktur_data.binary_search_tree import BinarySearchTree
from utils.helper import waktu_sekarang


class SistemPerpustakaan:
    def __init__(self):
        self.file_path = os.path.join(os.path.dirname(__file__), "data", "perpustakaan_data.json")
        self.daftar_buku = SingleLinkedList()          # Inventaris Buku
        self.antrean_pinjam = Queue()                   # Peminjaman (FIFO)
        self.riwayat = DoubleLinkedList()                # Riwayat Aktivitas
        self.favorit = CircularSinglyLinkedList()        # Buku Favorit
        self.rekomendasi = CircularDoublyLinkedList()     # Sistem Rekomendasi
        self.tree_buku = BinarySearchTree()               # Operasi Tree

        self.total_dipinjam = 0  # dipakai untuk laporan
        self._muat_data_atau_awal()

    def _muat_data_atau_awal(self):
        if os.path.exists(self.file_path):
            try:
                self._muat_dari_json()
                return
            except (json.JSONDecodeError, FileNotFoundError, KeyError, TypeError, ValueError):
                pass

        self.muat_data_awal()
        self.simpan_ke_json()

    def _muat_dari_json(self):
        with open(self.file_path, "r", encoding="utf-8") as file:
            data = json.load(file)

        self.daftar_buku = SingleLinkedList()
        self.antrean_pinjam = Queue()
        self.riwayat = DoubleLinkedList()
        self.favorit = CircularSinglyLinkedList()
        self.rekomendasi = CircularDoublyLinkedList()
        self.tree_buku = BinarySearchTree()
        self.total_dipinjam = data.get("total_dipinjam", 0)

        for buku in data.get("buku", []):
            self.daftar_buku.tambah(buku)
            self.tree_buku.insert(buku)

        for antrean in data.get("antrean_pinjam", []):
            self.antrean_pinjam.enqueue(antrean)

        for log in data.get("riwayat", []):
            self.riwayat.tambah(log)

        for buku in data.get("favorit", []):
            buku_normal = self._normalisasi_buku(buku)
            if buku_normal is not None:
                self.favorit.tambah(buku_normal)

        for buku in data.get("rekomendasi", []):
            buku_normal = self._normalisasi_buku(buku)
            if buku_normal is not None:
                self.rekomendasi.tambah(buku_normal)

    def _normalisasi_buku(self, buku):
        if isinstance(buku, dict):
            return buku

        if buku is None:
            return None

        if isinstance(buku, str):
            for item in self.daftar_buku.ke_list():
                if item.get("judul") == buku or item.get("kode") == buku:
                    return item
            return {
                "kode": "",
                "judul": buku,
                "penulis": "-",
                "tahun": 0,
                "stok": 0,
                "status": "Tidak diketahui",
            }

        return {
            "kode": "",
            "judul": str(buku),
            "penulis": "-",
            "tahun": 0,
            "stok": 0,
            "status": "Tidak diketahui",
        }

    def simpan_ke_json(self):
        """Simpan seluruh data program ke file JSON agar tetap ada setelah program ditutup."""
        os.makedirs(os.path.dirname(self.file_path), exist_ok=True)
        payload = {
            "buku": self.daftar_buku.ke_list(),
            "antrean_pinjam": self.antrean_pinjam.ke_list(),
            "riwayat": self.riwayat.ke_list(),
            "favorit": self.favorit.ke_list(),
            "rekomendasi": self.rekomendasi.ke_list(),
            "total_dipinjam": self.total_dipinjam,
        }
        with open(self.file_path, "w", encoding="utf-8") as file:
            json.dump(payload, file, indent=2, ensure_ascii=False)

    def catat_riwayat(self, aktivitas):
        """Setiap ada kegiatan penting, dicatat ke riwayat aktivitas (Double Linked List)"""
        log = f"[{waktu_sekarang()}] {aktivitas}"
        self.riwayat.tambah(log)
        self.simpan_ke_json()

    def muat_data_awal(self):
        """Muat data buku dan contoh antrean peminjaman saat program dimulai."""
        self.daftar_buku = SingleLinkedList()
        self.antrean_pinjam = Queue()
        self.riwayat = DoubleLinkedList()
        self.favorit = CircularSinglyLinkedList()
        self.rekomendasi = CircularDoublyLinkedList()
        self.tree_buku = BinarySearchTree()
        self.total_dipinjam = 0

        contoh_buku = [
            {
                "kode": "B001",
                "judul": "Algoritma dan Struktur Data",
                "penulis": "Budi Santoso",
                "tahun": 2021,
                "stok": 5,
                "status": "Tersedia",
            },
            {
                "kode": "B002",
                "judul": "Pemrograman Python",
                "penulis": "Siti Aisyah",
                "tahun": 2020,
                "stok": 3,
                "status": "Tersedia",
            },
            {
                "kode": "B003",
                "judul": "Basis Data Relasional",
                "penulis": "Rina Hapsari",
                "tahun": 2019,
                "stok": 0,
                "status": "Habis",
            },
            {
                "kode": "B004",
                "judul": "Struktur Data Lanjut",
                "penulis": "Dewi Lestari",
                "tahun": 2022,
                "stok": 2,
                "status": "Tersedia",
            },
            {
                "kode": "B005",
                "judul": "Pemrograman Java",
                "penulis": "Andi Pratama",
                "tahun": 2023,
                "stok": 4,
                "status": "Tersedia",
            },
        ]

        for buku in contoh_buku:
            self.daftar_buku.tambah(buku)
            self.tree_buku.insert(buku)

        contoh_antrean = [
            {"nama_peminjam": "Adi", "kode_buku": "B001"},
            {"nama_peminjam": "Rina", "kode_buku": "B002"},
            {"nama_peminjam": "Budi", "kode_buku": "B004"},
        ]

        for antrean in contoh_antrean:
            self.antrean_pinjam.enqueue(antrean)

        contoh_peminjaman_aktif = [
            {"nama": "Sinta", "kode_buku": "B002"},
            {"nama": "Rudi", "kode_buku": "B001"},
        ]

        for pem in contoh_peminjaman_aktif:
            node_buku = self.daftar_buku.cari_by_kode(pem["kode_buku"])
            if node_buku is not None and node_buku.data["stok"] > 0:
                node_buku.data["stok"] -= 1
                node_buku.data["status"] = "Tersedia" if node_buku.data["stok"] > 0 else "Habis"
                self.total_dipinjam += 1
                self.catat_riwayat(
                    f"{pem['nama']} meminjam buku '{node_buku.data['judul']}' (Kode: {pem['kode_buku']})"
                )

        self.catat_riwayat("Memuat data awal buku dan antrean peminjaman.")
