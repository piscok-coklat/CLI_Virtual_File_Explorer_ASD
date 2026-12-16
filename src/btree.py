class BTreeEntry:
    def __init__(self, key, value):
        self.key = key          
        self.value = value      
        self.deleted = False    


class BTreeNode:
    def __init__(self, is_leaf=True):
        self.is_leaf = is_leaf
        self.entries = []       
        self.children = []      


class BTree:

    def __init__(self, order=3):
        if order < 3:
            raise ValueError("Order B-Tree minimal harus 3.")
        self.order = order
        self.max_keys = order - 1
        self.root = BTreeNode(is_leaf=True)

    def insert(self, key, value):
        entry = BTreeEntry(key, value)
        promoted = self._insert_recursive(self.root, entry)
        if promoted is not None:
            median_entry, left_child, right_child = promoted
            new_root = BTreeNode(is_leaf=False)
            new_root.entries = [median_entry]
            new_root.children = [left_child, right_child]
            self.root = new_root

    def _insert_recursive(self, node, entry):
        idx = 0
        while idx < len(node.entries) and entry.key > node.entries[idx].key:
            idx += 1

        if idx < len(node.entries) and entry.key == node.entries[idx].key:
            node.entries[idx] = entry
            return None

        if node.is_leaf:
            node.entries.insert(idx, entry)
        else:
            promoted = self._insert_recursive(node.children[idx], entry)
            if promoted is not None:
                median_entry, left_child, right_child = promoted
                node.entries.insert(idx, median_entry)
                node.children[idx] = left_child
                node.children.insert(idx + 1, right_child)

        if len(node.entries) > self.max_keys:
            return self._split_node(node)
        return None

    def _split_node(self, node):
        mid = len(node.entries) // 2
        median_entry = node.entries[mid]

        left_node = BTreeNode(is_leaf=node.is_leaf)
        left_node.entries = node.entries[:mid]

        right_node = BTreeNode(is_leaf=node.is_leaf)
        right_node.entries = node.entries[mid + 1:]

        if not node.is_leaf:
            left_node.children = node.children[:mid + 1]
            right_node.children = node.children[mid + 1:]

        return median_entry, left_node, right_node

    def get(self, key):
        curr = self.root
        while curr is not None:
            idx = 0
            while idx < len(curr.entries) and key > curr.entries[idx].key:
                idx += 1
            if idx < len(curr.entries) and key == curr.entries[idx].key:
                if curr.entries[idx].deleted:
                    return None
                return curr.entries[idx].value
            if curr.is_leaf:
                return None
            curr = curr.children[idx]
        return None

    def lazy_delete(self, size, node_id):
        target_key = (size, node_id)
        curr = self.root
        while curr is not None:
            idx = 0
            while idx < len(curr.entries) and target_key > curr.entries[idx].key:
                idx += 1
            if idx < len(curr.entries) and target_key == curr.entries[idx].key:
                curr.entries[idx].deleted = True
                return True
            if curr.is_leaf:
                return False
            curr = curr.children[idx]
        return False

    def range_search(self, min_size, max_size):
        """Mencari seluruh file aktif dengan min_size <= size <= max_size.

        Mengembalikan tuple (list_hasil_node, jumlah_node_btree_dikunjungi).
        """
        results = []
        visited = [0]
        self._range_search_node(self.root, min_size, max_size, results, visited)
        return results, visited[0]

    def _range_search_node(self, node, min_size, max_size, results, visited):
        if node is None:
            return
        visited[0] += 1
        n = len(node.entries)

        for i in range(n):
            if not node.is_leaf:
                can_go_left = (i == 0 or node.entries[i - 1].key[0] <= max_size)
                can_go_right = (node.entries[i].key[0] >= min_size)
                if can_go_left and can_go_right:
                    self._range_search_node(node.children[i], min_size, max_size, results, visited)

            entry = node.entries[i]
            entry_size = entry.key[0]
            if min_size <= entry_size <= max_size and not entry.deleted:
                results.append(entry.value)

        if not node.is_leaf and n > 0 and node.entries[n - 1].key[0] <= max_size:
            self._range_search_node(node.children[n], min_size, max_size, results, visited)

    def height(self):
        h = 0
        curr = self.root
        while curr is not None:
            h += 1
            if curr.is_leaf:
                break
            curr = curr.children[0]
        return h
