# helper.py
# Kumpulan fungsi bantu yang dipakai di berbagai modul

import os
import time


def clear_screen():
    """Bersihkan layar terminal (support Windows & Linux/Mac)"""
    os.system("cls" if os.name == "nt" else "clear")


def jeda(pesan="\nTekan ENTER untuk lanjut..."):
    """Jeda program sampai user menekan enter, biar user sempat baca output"""
    input(pesan)


def input_angka(teks):
    """Validasi input supaya hanya menerima angka"""
    while True:
        nilai = input(teks)
        if nilai.isdigit():
            return int(nilai)
        print("Input harus berupa angka! Coba lagi.")


def waktu_sekarang():
    """Ambil waktu sekarang dalam format string, dipakai untuk pencatatan riwayat"""
    return time.strftime("%Y-%m-%d %H:%M:%S")
