class BSTNode:
    def __init__(self, fs_node):
        self.data = fs_node
        self.left = None
        self.right = None


class FolderBST:

    def __init__(self):
        self.root = None
        self.count = 0
        self.visited_count = 0

    def reset_metrics(self):
        self.visited_count = 0

    def insert(self, fs_node):
        if self.root is None:
            self.visited_count += 1
            self.root = BSTNode(fs_node)
            self.count += 1
            return True

        curr = self.root
        while curr is not None:
            self.visited_count += 1
            if fs_node.name == curr.data.name:
                return False  # Tolak duplikat
            elif fs_node.name < curr.data.name:
                if curr.left is None:
                    curr.left = BSTNode(fs_node)
                    self.count += 1
                    return True
                curr = curr.left
            else:
                if curr.right is None:
                    curr.right = BSTNode(fs_node)
                    self.count += 1
                    return True
                curr = curr.right
        return False

    def search(self, name):
        curr = self.root
        while curr is not None:
            self.visited_count += 1
            if name == curr.data.name:
                return curr.data
            elif name < curr.data.name:
                curr = curr.left
            else:
                curr = curr.right
        return None

    def delete(self, name):
        parent = None
        curr = self.root

        while curr is not None and curr.data.name != name:
            parent = curr
            if name < curr.data.name:
                curr = curr.left
            else:
                curr = curr.right

        if curr is None:
            return False

        if curr.left is not None and curr.right is not None:
            succ_parent = curr
            succ = curr.right
            while succ.left is not None:
                succ_parent = succ
                succ = succ.left

            curr.data = succ.data
            parent = succ_parent
            curr = succ

        child = curr.left if curr.left is not None else curr.right

        if parent is None:
            self.root = child
        elif parent.left == curr:
            parent.left = child
        else:
            parent.right = child

        self.count -= 1
        return True

    def inorder(self):
        result = []
        stack = []
        curr = self.root

        while curr is not None or len(stack) > 0:
            while curr is not None:
                stack.append(curr)
                curr = curr.left
            curr = stack.pop()
            result.append(curr.data)
            curr = curr.right

        return result

    def get_height(self):
        if self.root is None:
            return 0

        height = 0
        queue = [self.root]
        head = 0

        while head < len(queue):
            level_end = len(queue)
            height += 1
            while head < level_end:
                curr = queue[head]
                head += 1
                if curr.left is not None:
                    queue.append(curr.left)
                if curr.right is not None:
                    queue.append(curr.right)

        return height
