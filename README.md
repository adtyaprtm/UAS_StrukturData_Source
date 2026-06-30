# UAS Struktur Data - Sistem Perpustakaan Digital

README ini berisi panduan lengkap untuk menggunakan aplikasi perpustakaan sederhana yang dibuat dengan Python.

## Tujuan Aplikasi

Aplikasi ini dibuat sebagai tugas UAS Struktur Data. Tujuannya adalah menunjukkan implementasi struktur data dasar melalui program yang bisa:
- menyimpan data buku,
- mengelola antrean peminjaman,
- memproses peminjaman dan pengembalian,
- mencari dan mengurutkan data buku,
- menampilkan laporan dan riwayat aktivitas.

## Fitur yang tersedia

1. **Kelola Buku**
   - Tambah buku baru dengan kode, judul, penulis, tahun terbit, dan stok.
   - Lihat daftar semua buku yang tersimpan.
   - Ubah judul atau stok buku.
   - Hapus buku yang tidak perlu.
   - Tandai buku sebagai favorit.

2. **Peminjaman**
   - Masukkan nama peminjam dan kode buku.
   - Data peminjaman akan menunggu di antrean (FIFO).
   - Proses peminjaman satu per satu sesuai urutan antrean.
   - Stok buku otomatis berkurang saat peminjaman berhasil.

3. **Pengembalian**
   - Kembalikan buku dengan memasukkan kode buku dan nama pengembali.
   - Stok buku akan kembali bertambah.

4. **Searching**
   - Cari buku berdasarkan judul menggunakan linear search.
   - Cari buku berdasarkan kode menggunakan binary search (kode buku diurutkan dulu).

5. **Sorting**
   - Urutkan daftar buku berdasarkan kriteria tertentu.

6. **Operasi Tree**
   - Tampilkan traversal BST (binary search tree) dari data buku.
   - Pilih inorder, preorder, dan postorder.

7. **Laporan**
   - Lihat total buku, total peminjaman, antrean, favorit, dan tinggi tree.
   - Tampilkan riwayat aktivitas.

## Struktur Folder

- `main.py` : file utama, program mulai dari sini.
- `state.py` : tempat semua data disimpan dan diorganisir.
- `modul/` : berisi logika menu dan fitur-fitur aplikasi.
- `struktur_data/` : implementasi struktur data sendiri (single linked list, queue, BST, dll.).
- `utils/` : fungsi bantu untuk membersihkan layar, jeda, dan validasi input.

## Persiapan sebelum menjalankan

1. Pastikan Python 3 sudah terpasang di komputer.
2. Buka terminal di folder `UAS_StrukturData_Source`.
3. Pastikan semua file `.py` sudah ada di dalam folder.

## Cara menjalankan aplikasi

1. Buka terminal atau PowerShell.
2. Masuk ke folder `UAS_StrukturData_Source`.
3. Ketik perintah ini dan tekan Enter:

```bash
python UAS_StrukturData/main.py
```

4. Aplikasi akan menampilkan menu utama.
5. Pilih nomor menu yang diinginkan.

## Menu utama dan fungsi

### 1. Kelola Buku
- Pilih menu ini untuk menambah, melihat, mengubah, atau menghapus buku.
- Jika ingin tambah buku, masukkan data yang diminta.
- Untuk lihat daftar, pilih `Lihat Semua Buku`.

### 2. Peminjaman
- Untuk membuat antrean peminjaman, pilih `Antre Pinjam Buku`.
- Masukkan nama peminjam dan kode buku.
- Setelah antrean terisi, pilih `Proses Antrean Peminjaman Berikutnya` untuk memproses peminjaman.
- Pilih `Lihat Antrean Saat Ini` untuk melihat daftar peminjam yang sedang menunggu.

### 3. Pengembalian
- Masukkan kode buku yang dikembalikan dan nama pengembali.
- Sistem akan menambah stok buku otomatis.

### 4. Searching Engine
- Pilih `Linear Search` untuk mencari berdasarkan judul.
- Pilih `Binary Search` untuk mencari berdasarkan kode buku.

### 5. Sorting Engine
- Menu ini akan menampilkan daftar buku yang diurutkan.

### 6. Operasi Tree
- Gunakan menu ini untuk melihat traversal BST.

### 7. Laporan Sistem
- Lihat statistik umum seperti total buku, total peminjaman, dan antrean.
- Lihat riwayat aktivitas untuk catatan perubahan.

## Contoh alur penggunaan

1. Jalankan program.
2. Pilih `1` untuk `Kelola Buku`.
3. Tambah buku baru atau lihat daftar buku.
4. Kembali ke menu utama.
5. Pilih `2` untuk `Peminjaman`.
6. Antre peminjam dan proses peminjaman.
7. Kembali ke menu utama.
8. Pilih `7` untuk melihat laporan dan riwayat.

## Catatan tambahan

- Program sudah memuat data buku contoh saat pertama dijalankan.
- Kamu bisa langsung mengecek daftar buku tanpa input data dari awal.
- Jika kode buku tidak ada atau stok habis, sistem akan menampilkan pesan error.

## Lisensi

Ditujukan untuk tugas kuliah atau penggunaan pendidikan saja.
