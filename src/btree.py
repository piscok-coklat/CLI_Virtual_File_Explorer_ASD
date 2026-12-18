MIN_ORDER = 3

class BTreeEntry:
    def __init__(self, size, node_id, fs_node):
        self.key = (size, node_id)
        self.fs_node = fs_node
        self.deleted = False


class BTreeNode:
    def __init__(self, leaf=True):
        self.leaf = leaf
        self.entries = []
        self.children = []


class SizeBTree:
    def __init__(self, order=3):
        if order < MIN_ORDER:
            raise ValueError(f"{MIN_ORDER}")
        self.order = order
        self.root = BTreeNode(leaf=True)
        self.visited_nodes = 0

    def reset_metrics(self):
        self.visited_nodes = 0

    def insert(self, fs_node):
        entry = BTreeEntry(fs_node.size, fs_node.node_id, fs_node)
        self._insert_rec(self.root, entry)

        if len(self.root.entries) == self.order:
            new_root = BTreeNode(leaf=False)
            new_root.children.append(self.root)
            self._split_child(new_root, 0)
            self.root = new_root

    def _insert_rec(self, node, entry):
        idx = 0
        while idx < len(node.entries) and entry.key > node.entries[idx].key:
            idx += 1

        if node.leaf:
            node.entries.insert(idx, entry)
        else:
            self._insert_rec(node.children[idx], entry)
            if len(node.children[idx].entries) == self.order:
                self._split_child(node, idx)

    def _split_child(self, parent, child_idx):
        full_child = parent.children[child_idx]
        mid = len(full_child.entries) // 2
        median_entry = full_child.entries[mid]

        right_node = BTreeNode(leaf=full_child.leaf)
        right_node.entries = full_child.entries[mid + 1 :]
        full_child.entries = full_child.entries[:mid]

        if not full_child.leaf:
            right_node.children = full_child.children[mid + 1 :]
            full_child.children = full_child.children[: mid + 1]

        parent.entries.insert(child_idx, median_entry)
        parent.children.insert(child_idx + 1, right_node)

    def lazy_delete(self, size, node_id):
        entry = self.find_entry(size, node_id)
        if entry is None:
            return False
        entry.deleted = True
        return True

    def find_entry(self, size, node_id):
        target_key = (size, node_id)
        node = self.root
        while True:
            idx = 0
            while idx < len(node.entries) and target_key > node.entries[idx].key:
                idx += 1

            if idx < len(node.entries) and node.entries[idx].key == target_key:
                return node.entries[idx]
            if node.leaf:
                return None
            node = node.children[idx]

    def range_search(self, min_size, max_size):
        self.reset_metrics()
        results = []
        self._range_search_rec(self.root, min_size, max_size, results)
        return results

    def _range_search_rec(self, node, min_size, max_size, results):
        if node is None:
            return

        self.visited_nodes += 1
        n = len(node.entries)

        for i in range(n):
            entry = node.entries[i]
            curr_size = entry.key[0]

            if not node.leaf and curr_size >= min_size:
                self._range_search_rec(node.children[i], min_size, max_size, results)

            in_range = min_size <= curr_size <= max_size
            if in_range and not entry.deleted and not entry.fs_node.is_deleted:
                results.append(entry.fs_node)

            if curr_size > max_size:
                return

        if not node.leaf:
            self._range_search_rec(node.children[n], min_size, max_size, results)

    def height(self):
        levels = 1
        node = self.root
        while not node.leaf:
            node = node.children[0]
            levels += 1
        return levels

    def node_count(self):
        count = 0
        pending = [self.root]
        while len(pending) > 0:
            node = pending.pop()
            count += 1
            pending.extend(node.children)
        return count

    def all_entries_in_order(self):
        result = []
        pending = [self.root]
        while len(pending) > 0:
            item = pending.pop()
            if isinstance(item, BTreeEntry):
                result.append(item)
            elif item.leaf:
                pending.extend(reversed(item.entries))
            else:
                pending.append(item.children[-1])
                for i in range(len(item.entries) - 1, -1, -1):
                    pending.append(item.entries[i])
                    pending.append(item.children[i])
        return result

    def live_count(self):
        return sum(1 for e in self.all_entries_in_order() if not e.deleted)

    def validate(self):
        problems = []
        max_keys = self.order - 1
        min_keys = (self.order + 1) // 2 - 1
        leaf_depths = []

        pending = [(self.root, 1)]
        while len(pending) > 0:
            node, depth = pending.pop()
            key_count = len(node.entries)

            if key_count > max_keys:
                problems.append(f"({key_count} > {max_keys})")
            if node is not self.root and key_count < min_keys:
                problems.append(f"({key_count} < {min_keys})")

            if node.leaf:
                leaf_depths.append(depth)
                if len(node.children) != 0:
                    problems.append
            else:
                if len(node.children) != key_count + 1:
                    problems.append
                for child in node.children:
                    pending.append((child, depth + 1))

        if len(leaf_depths) > 0 and min(leaf_depths) != max(leaf_depths):
            problems.append

        keys = [e.key for e in self.all_entries_in_order()]
        for i in range(1, len(keys)):
            if keys[i - 1] >= keys[i]:
                problems.append
                break

        return problems