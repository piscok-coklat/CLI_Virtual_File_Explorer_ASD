# BAGIAN ZAIDAN ALFAIZ

from bst import FolderBST
from btree import SizeBTree
from graph import EDGE_CONTAINS, EDGE_SYMLINK, DirectedGraph
from hash_table import HashTable
from class_node import NODE_DIR, NODE_FILE, NODE_SYMLINK, FSNode

DEFAULT_BTREE_ORDER = 16
ROOT_PATH = "/"
RESERVED_NAMES = ("", ".", "..")


class VirtualFileSystem:
    def __init__(self, btree_order=DEFAULT_BTREE_ORDER):
        self.hash_table = HashTable()
        self.btree = SizeBTree(order=btree_order)
        self.graph = DirectedGraph()

        self.nodes_by_id = []

        self.root = self._new_node(ROOT_PATH, NODE_DIR)
        self.hash_table.insert(ROOT_PATH, self.root)

        self.cwd = self.root

    def _new_node(self, name, node_type, size=0, parent=None, target_path=None):
        node_id = len(self.nodes_by_id)
        node = FSNode(node_id, name, node_type, size, parent, target_path)
        if node_type == NODE_DIR:
            node.bst = FolderBST()
        self.nodes_by_id.append(node)
        self.graph.add_node(node_id)
        return node

    def _register_child(self, node):
        self.cwd.bst.insert(node)
        self.hash_table.insert(node.get_full_path(), node)
        self.graph.add_edge(self.cwd.node_id, node.node_id, EDGE_CONTAINS)
        if node.node_type == NODE_FILE:
            self.btree.insert(node)

    def _validate_new_name(self, name, kind):
        if "/" in name or name in RESERVED_NAMES:
            return f"Error: nama {kind} tidak valid."
        if self.cwd.bst.search(name) is not None:
            return f"Error: '{name}' sudah ada di folder ini."
        return None

    def _normalize_path(self, raw_path):
        if raw_path == ROOT_PATH:
            return ROOT_PATH

        if raw_path.startswith("/"):
            combined = raw_path
        else:
            base = self.cwd.get_full_path()
            combined = ("/" + raw_path) if base == ROOT_PATH else (base + "/" + raw_path)

        raw_parts = combined.split("/")
        stack = []
        for part in raw_parts:
            if part == "" or part == ".":
                continue
            elif part == "..":
                if len(stack) > 0:
                    stack.pop()
            else:
                stack.append(part)

        return ROOT_PATH if len(stack) == 0 else "/" + "/".join(stack)

    def _resolve_symlink_target(self, symlink_node):
        curr = symlink_node
        while curr.node_type == NODE_SYMLINK:
            edges = self.graph.get_outgoing(curr.node_id, EDGE_SYMLINK)
            if len(edges) == 0:
                return None, True  
            curr = self.nodes_by_id[edges[0].dst_id]
        return curr, False

    def _describe(self, node):
        if node.node_type == NODE_DIR:
            return f"{node.name}/"
        if node.node_type == NODE_FILE:
            return f"{node.name} ({node.size} B)"
        _, broken = self._resolve_symlink_target(node)
        suffix = " [BROKEN]" if broken else ""
        return f"{node.name}@ -> {node.target_path}{suffix}"

    def mkdir(self, name):
        error = self._validate_new_name(name, "folder")
        if error is not None:
            return error

        folder = self._new_node(name, NODE_DIR, parent=self.cwd)
        self._register_child(folder)
        return f"Folder '{name}' dibuat."

    def touch(self, name, size):
        if size < 0:
            return f"error: ukuran file tidak valid."
        error = self._validate_new_name(name, "file")
        if error is not None:
            return error

        file_node = self._new_node(name, NODE_FILE, size=size, parent=self.cwd)
        self._register_child(file_node)
        return f"'{name}' {size}"

    def ln(self, target_raw, name):
        error = self._validate_new_name(name, "symlink")
        if error is not None:
            return error

        target_abs = self._normalize_path(target_raw)
        target_node = self.hash_table.get(target_abs)

        link_node = self._new_node(name, NODE_SYMLINK, parent=self.cwd, target_path=target_abs)
        self._register_child(link_node)

        if target_node is not None:
            self.graph.add_edge(link_node.node_id, target_node.node_id, EDGE_SYMLINK)

        status = "" if target_node is not None else "[BROKEN]"
        return f"'{name}' '{target_abs}' {status}."

    def cd(self, path):
        norm = self._normalize_path(path)
        node = self.hash_table.get(norm)
        if node is None:
            return f"'{path}'"

        if node.node_type == NODE_SYMLINK:
            resolved, broken = self._resolve_symlink_target(node)
            if broken:
                return f"error'{path}'"
            node = resolved

        if node.node_type != NODE_DIR:
            return f"error'{path}'"

        self.cwd = node
        return f"{self.cwd.get_full_path()}"

    def ls(self):
        items = self.cwd.bst.inorder()
        if len(items) == 0:
            return "(kosong)"
        return "\n".join(self._describe(item) for item in items)

    def stat(self, path):
        norm = self._normalize_path(path)
        node = self.hash_table.get(norm)
        if node is None:
            return f"error'{path}'"

        info = [
            f"{node.get_full_path()}",
            f"node{node.node_id}",
            f"{node.node_type}",
            f"{node.size} B",
        ]
        if node.node_type == NODE_SYMLINK:
            _, broken = self._resolve_symlink_target(node)
            status = "BROKEN" if broken else "VALID"
            info.append(f"Target  : {node.target_path} [{status}]")
        return "\n".join(info)

    def rm(self, name):
        node = self.cwd.bst.search(name)
        if node is None:
            return f"error: '{name}' tidak ditemukan di folder ini."

        if (
            node.node_type == NODE_DIR
            and len(self.graph.get_outgoing(node.node_id, EDGE_CONTAINS)) > 0
        ):
            return f"error: '{name}'"

        full_path = node.get_full_path()

        self.cwd.bst.delete(name)
        self.hash_table.delete(full_path)
        self.graph.remove_edges_involving(node.node_id)
        if node.node_type == NODE_FILE:
            self.btree.lazy_delete(node.size, node.node_id)

        node.is_deleted = True
        self.nodes_by_id[node.node_id] = None
        return f"'{name}'"

    def tree(self, follow_links=False):
        lines = [self.cwd.get_full_path()]

        pending = [("dir", self.cwd, "", [self.cwd.node_id])]
        while len(pending) > 0:
            item = pending.pop()
            if item[0] == "line":
                lines.append(item[1])
            else:
                _, dir_node, prefix, path_ids = item
                work = self._tree_items_for_dir(dir_node, prefix, path_ids, follow_links)
                pending.extend(reversed(work)) 
        return "\n".join(lines)

    def _tree_items_for_dir(self, dir_node, prefix, path_ids, follow_links):
        children = dir_node.bst.inorder()
        total = len(children)
        work = []

        for i in range(total):
            child = children[i]
            is_last = i == total - 1
            connector = "└── " if is_last else "├── "
            child_prefix = prefix + ("    " if is_last else "│   ")

            work.append(("line", prefix + connector + self._describe(child)))

            folder_to_open = self._folder_to_open(child, follow_links)
            if folder_to_open is None:
                continue
            if folder_to_open.node_id in path_ids:
                cycle_line = (
                    f"{child_prefix}└── [cycle detected -> {folder_to_open.get_full_path()}]"
                )
                work.append(("line", cycle_line))
            else:
                work.append(
                    ("dir", folder_to_open, child_prefix, path_ids + [folder_to_open.node_id])
                )
        return work

    def _folder_to_open(self, child, follow_links):
        if child.node_type == NODE_DIR:
            return child
        if child.node_type == NODE_SYMLINK and follow_links:
            target, broken = self._resolve_symlink_target(child)
            if not broken and target.node_type == NODE_DIR:
                return target
        return None

    def find_by_size(self, min_size, max_size):
        if min_size > max_size:
            return "error"

        matches = self.btree.range_search(min_size, max_size)
        visited = self.btree.visited_nodes
        if len(matches) == 0:
            return f"{min_size}..{max_size} {visited}"

        lines = [f"{len(matches)} {visited}"]
        for f in matches:
            lines.append(f"- {f.get_full_path()} ({f.size} B)")
        return "\n".join(lines)

    def check_consistency(self):
        problems = []
        live_nodes = [n for n in self.nodes_by_id if n is not None]
        file_count = 0

        for node in live_nodes:
            where = node.get_full_path()

            if self.hash_table.get(where) is not node:
                problems.append(f"{where}")

            if node.node_type == NODE_DIR:
                bst_size = len(node.bst.inorder())
                edge_count = len(self.graph.get_outgoing(node.node_id, EDGE_CONTAINS))
                if bst_size != edge_count:
                    problems.append(f"{where}: {bst_size} {edge_count}")

            if node.parent is not None:
                if node.parent.bst.search(node.name) is not node:
                    problems.append(f"{where}")
                parents = [e.src_id for e in self.graph.get_incoming(node.node_id, EDGE_CONTAINS)]
                if parents != [node.parent.node_id]:
                    problems.append(f"{where}")

            if node.node_type == NODE_FILE:
                file_count += 1
                entry = self.btree.find_entry(node.size, node.node_id)
                if entry is None or entry.deleted:
                    problems.append(
                        f"{where}"
                    )

            if node.node_type == NODE_SYMLINK:
                problems.extend(self._check_symlink(node, where))

        if self.hash_table.size != len(live_nodes):
            problems.append(
                f"{self.hash_table.size} {len(live_nodes)}"
            )
        if self.btree.live_count() != file_count:
            problems.append(
                f"{self.btree.live_count()} {file_count}"
            )

        problems.extend(self.btree.validate())
        return problems

    def _check_symlink(self, link, where):
        edges = self.graph.get_outgoing(link.node_id, EDGE_SYMLINK)
        if len(edges) > 1:
            return [f"{where}"]
        if len(edges) == 1:
            target = self.nodes_by_id[edges[0].dst_id]
            if target is None or target.get_full_path() != link.target_path:
                return [f"{where}"]
        return []