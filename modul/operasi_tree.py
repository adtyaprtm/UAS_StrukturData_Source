# operasi_tree.py
# Modul Operasi Tree, memanfaatkan Binary Search Tree yang sudah dibangun di state.tree_buku
# Juga menampilkan fitur Buku Favorit (Circular Singly) & Rekomendasi (Circular Doubly)

from utils.helper import clear_screen, jeda


def menu_operasi_tree(state):
    while True:
        clear_screen()
        print("=== OPERASI TREE & FITUR LANJUTAN ===")
        print("[1] Cari Buku via BST (berdasarkan Kode)")
        print("[2] Tampilkan Traversal Inorder (terurut)")
        print("[3] Tampilkan Traversal Preorder")
        print("[4] Tampilkan Traversal Postorder")
        print("[5] Lihat Buku Favorit (Circular Singly Linked List)")
        print("[6] Lihat Rekomendasi (Circular Doubly Linked List)")
        print("[0] Kembali ke Menu Utama")
        pilihan = input(">> Pilihan: ")

        if pilihan == "1":
            cari_bst(state)
        elif pilihan == "2":
            tampil_traversal(state.tree_buku.inorder(), "Inorder")
        elif pilihan == "3":
            tampil_traversal(state.tree_buku.preorder(), "Preorder")
        elif pilihan == "4":
            tampil_traversal(state.tree_buku.postorder(), "Postorder")
        elif pilihan == "5":
            print("\n--- Buku Favorit ---")
            state.favorit.tampilkan()
            jeda()
        elif pilihan == "6":
            lihat_rekomendasi(state)
        elif pilihan == "0":
            break
        else:
            print("Pilihan tidak valid.")
            jeda()


def cari_bst(state):
    kode = input("Masukkan kode buku: ")
    hasil = state.tree_buku.cari(kode)
    if hasil:
        print(f"\nDitemukan: {hasil['judul']} oleh {hasil['penulis']} ({hasil['tahun']})")
    else:
        print("\nBuku tidak ditemukan di tree.")
    jeda()


def tampil_traversal(hasil, nama_traversal):
    print(f"\n--- Hasil Traversal {nama_traversal} ---")
    if not hasil:
        print("Tree masih kosong.")
    for b in hasil:
        print(f"- {b['kode']} | {b['judul']}")
    jeda()


def lihat_rekomendasi(state):
    print("\n--- Rekomendasi Buku ---")
    print("[1] Urutan Searah Jarum Jam")
    print("[2] Urutan Berlawanan Jarum Jam")
    sub = input(">> Pilihan: ")
    if sub == "1":
        state.rekomendasi.tampilkan_searah_jarum_jam()
    elif sub == "2":
        state.rekomendasi.tampilkan_berlawanan_jarum_jam()
    else:
        print("Pilihan tidak valid.")
    jeda()
