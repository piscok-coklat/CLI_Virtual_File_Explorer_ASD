NODE = "dir"
NODE_FILE = "file"
NODE_SYMLINK = "symlink"

class FSNode:
    def __init__(self, node_id, name, node_type, size=0, parent=None, target_path=None):
        self.node_id = node_id

        self.name = name
        self.node_type = node_type
        self.size = size
        self.parent = parent
        self.target_path = target_path
        self.is_deleted = False

        self.bst = None

        def get_full_path(self):
            if self.parent is None:
                return "/"
            parts = []
            current_node = self
            while current_node is not None and current_node.parent is not None:
                parts.append(current_node.name)
                current_node = current_node.parent
                parts.reverse()
                return "/" + "/".join(parts)
