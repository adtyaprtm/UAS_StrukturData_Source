# sorting.py
# Modul Sorting Engine, berisi 6 algoritma sorting:
# Keluarga O(n^2): Bubble, Insertion, Selection
# Keluarga O(n log n): Quick, Merge, Shell

from utils.helper import clear_screen, jeda


def menu_sorting(state):
    clear_screen()
    print("=== SORTING ENGINE ===")
    print("[1] Bubble Sort")
    print("[2] Insertion Sort")
    print("[3] Selection Sort")
    print("[4] Quick Sort")
    print("[5] Merge Sort")
    print("[6] Shell Sort")
    pilihan = input(">> Pilihan: ")

    daftar = state.daftar_buku.ke_list()
    if not daftar:
        print("Belum ada data buku untuk diurutkan.")
        jeda()
        return

    # urutkan berdasarkan tahun terbit, copy list dulu biar data asli tidak ikut berubah
    data = daftar.copy()

    if pilihan == "1":
        hasil = bubble_sort(data)
    elif pilihan == "2":
        hasil = insertion_sort(data)
    elif pilihan == "3":
        hasil = selection_sort(data)
    elif pilihan == "4":
        hasil = quick_sort(data)
    elif pilihan == "5":
        hasil = merge_sort(data)
    elif pilihan == "6":
        hasil = shell_sort(data)
    else:
        print("Pilihan tidak valid.")
        jeda()
        return

    print("\nHasil pengurutan buku berdasarkan Tahun Terbit:")
    for b in hasil:
        print(f"- {b['judul']} ({b['tahun']})")

    jeda()


def bubble_sort(data):
    """O(n^2). Bandingkan elemen bersebelahan, tukar jika urutan salah, ulangi sampai stabil."""
    n = len(data)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if data[j]["tahun"] > data[j + 1]["tahun"]:
                data[j], data[j + 1] = data[j + 1], data[j]
    return data


def insertion_sort(data):
    """O(n^2). Ambil satu elemen, sisipkan ke posisi yang benar di bagian yang sudah terurut."""
    for i in range(1, len(data)):
        kunci = data[i]
        j = i - 1
        while j >= 0 and data[j]["tahun"] > kunci["tahun"]:
            data[j + 1] = data[j]
            j -= 1
        data[j + 1] = kunci
    return data


def selection_sort(data):
    """O(n^2). Cari elemen terkecil, tukar ke posisi depan, ulangi untuk sisa data."""
    n = len(data)
    for i in range(n - 1):
        idx_min = i
        for j in range(i + 1, n):
            if data[j]["tahun"] < data[idx_min]["tahun"]:
                idx_min = j
        data[i], data[idx_min] = data[idx_min], data[i]
    return data


def quick_sort(data):
    """O(n log n). Divide & conquer, pilih pivot, pisahkan yang lebih kecil & lebih besar."""
    if len(data) <= 1:
        return data
    pivot = data[len(data) // 2]
    lebih_kecil = [x for x in data if x["tahun"] < pivot["tahun"]]
    sama = [x for x in data if x["tahun"] == pivot["tahun"]]
    lebih_besar = [x for x in data if x["tahun"] > pivot["tahun"]]
    return quick_sort(lebih_kecil) + sama + quick_sort(lebih_besar)


def merge_sort(data):
    """O(n log n). Bagi data jadi dua, urutkan masing-masing, lalu gabungkan (merge)."""
    if len(data) <= 1:
        return data

    tengah = len(data) // 2
    kiri = merge_sort(data[:tengah])
    kanan = merge_sort(data[tengah:])

    return _merge(kiri, kanan)


def _merge(kiri, kanan):
    hasil = []
    i = j = 0
    while i < len(kiri) and j < len(kanan):
        if kiri[i]["tahun"] <= kanan[j]["tahun"]:
            hasil.append(kiri[i])
            i += 1
        else:
            hasil.append(kanan[j])
            j += 1
    hasil.extend(kiri[i:])
    hasil.extend(kanan[j:])
    return hasil


def shell_sort(data):
    """O(n log n). Seperti insertion sort, tapi membandingkan elemen dengan jarak (gap) tertentu dulu."""
    n = len(data)
    gap = n // 2

    while gap > 0:
        for i in range(gap, n):
            kunci = data[i]
            j = i
            while j >= gap and data[j - gap]["tahun"] > kunci["tahun"]:
                data[j] = data[j - gap]
                j -= gap
            data[j] = kunci
        gap //= 2
    return data
