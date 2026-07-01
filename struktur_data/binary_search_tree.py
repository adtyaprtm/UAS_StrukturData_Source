# binary_search_tree.py
# Struktur data Binary Search Tree (BST), dipakai untuk fitur Operasi Tree.
# Disusun berdasarkan kode buku (key) agar pencarian/penyisipan efisien.

from struktur_data.node import NodeTree


class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, data):
        """Sisipkan buku baru ke BST berdasarkan kode buku"""
        if self.root is None:
            self.root = NodeTree(data)
        else:
            self._insert_rekursif(self.root, data)

    def _insert_rekursif(self, node, data):
        if data["kode"] < node.data["kode"]:
            if node.left is None:
                node.left = NodeTree(data)
            else:
                self._insert_rekursif(node.left, data)
        else:
            if node.right is None:
                node.right = NodeTree(data)
            else:
                self._insert_rekursif(node.right, data)

    def cari(self, kode_buku):
        """Cari buku di BST berdasarkan kode (logaritmik jika tree seimbang)"""
        return self._cari_rekursif(self.root, kode_buku)

    def _cari_rekursif(self, node, kode_buku):
        if node is None:
            return None
        if node.data["kode"] == kode_buku:
            return node.data
        elif kode_buku < node.data["kode"]:
            return self._cari_rekursif(node.left, kode_buku)
        else:
            return self._cari_rekursif(node.right, kode_buku)

    def hapus(self, kode_buku):
        """Hapus node dari BST berdasarkan kode buku"""
        self.root = self._hapus_rekursif(self.root, kode_buku)

    def _hapus_rekursif(self, node, kode_buku):
        if node is None:
            return None

        if kode_buku < node.data["kode"]:
            node.left = self._hapus_rekursif(node.left, kode_buku)
        elif kode_buku > node.data["kode"]:
            node.right = self._hapus_rekursif(node.right, kode_buku)
        else:
            # node ditemukan
            if node.left is None:
                return node.right
            elif node.right is None:
                return node.left
            else:
                # punya 2 anak -> cari pengganti dari subtree kanan (terkecil)
                pengganti = node.right
                while pengganti.left is not None:
                    pengganti = pengganti.left
                node.data = pengganti.data
                node.right = self._hapus_rekursif(node.right, pengganti.data["kode"])
        return node

    def inorder(self):
        """Traversal Inorder (kiri-akar-kanan) -> hasilnya kode buku terurut"""
        hasil = []
        self._inorder_rekursif(self.root, hasil)
        return hasil

    def _inorder_rekursif(self, node, hasil):
        if node is not None:
            self._inorder_rekursif(node.left, hasil)
            hasil.append(node.data)
            self._inorder_rekursif(node.right, hasil)

    def preorder(self):
        """Traversal Preorder (akar-kiri-kanan)"""
        hasil = []
        self._preorder_rekursif(self.root, hasil)
        return hasil

    def _preorder_rekursif(self, node, hasil):
        if node is not None:
            hasil.append(node.data)
            self._preorder_rekursif(node.left, hasil)
            self._preorder_rekursif(node.right, hasil)

    def postorder(self):
        """Traversal Postorder (kiri-kanan-akar)"""
        hasil = []
        self._postorder_rekursif(self.root, hasil)
        return hasil

    def _postorder_rekursif(self, node, hasil):
        if node is not None:
            self._postorder_rekursif(node.left, hasil)
            self._postorder_rekursif(node.right, hasil)
            hasil.append(node.data)

    def tinggi(self):
        """Hitung tinggi tree (berguna untuk laporan sistem)"""
        return self._tinggi_rekursif(self.root)

    def _tinggi_rekursif(self, node):
        if node is None:
            return 0
        return 1 + max(self._tinggi_rekursif(node.left), self._tinggi_rekursif(node.right))
