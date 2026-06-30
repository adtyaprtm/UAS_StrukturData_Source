# node.py
# Berisi class Node yang dipakai berbagai struktur data (linked list, queue, dll)
# Dibuat dari nol (tidak pakai library bawaan seperti collections)


class Node:
    """Node untuk Single Linked List & Queue (hanya punya 1 arah: next)"""

    def __init__(self, data):
        self.data = data
        self.next = None


class NodeDouble:
    """Node untuk Double Linked List & Circular Doubly Linked List (2 arah: next & prev)"""

    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None


class NodeTree:
    """Node untuk Binary Search Tree (punya anak kiri & kanan)"""

    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None
