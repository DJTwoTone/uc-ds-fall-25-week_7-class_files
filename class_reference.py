from collections import deque

class BSTNode:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None

class BST:
    def __init__(self):
        self.root = None

    def find(self, key):
        cur = self.root
        while cur is not None:
            if key == cur.key:
                return True
            cur = cur.left if key < cur.key else cur.right
        return False

    def insert(self, key):
        if self.root is None:
            self.root = BSTNode(key)
            return True
        cur, parent = self.root, None
        while cur is not None:
            parent = cur
            if key == cur.key:
                return False  # reject duplicates
            cur = cur.left if key < cur.key else cur.right
        if key < parent.key:
            parent.left = BSTNode(key)
        else:
            parent.right = BSTNode(key)
        return True

    def _replace(self, parent, old_child, new_child):
        if parent is None:
            self.root = new_child
        elif parent.left is old_child:
            parent.left = new_child
        else:
            parent.right = new_child

    def delete(self, key):
        parent, cur = None, self.root
        while cur and cur.key != key:
            parent = cur
            cur = cur.left if key < cur.key else cur.right
        if not cur:
            return False
        if not cur.left and not cur.right:
            self._replace(parent, cur, None)
            return True
        if not cur.left:
            self._replace(parent, cur, cur.right)
            return True
        if not cur.right:
            self._replace(parent, cur, cur.left)
            return True
        sp, s = cur, cur.right
        while s.left:
            sp, s = s, s.left
        cur.key = s.key
        if sp.left is s:
            sp.left = s.right
        else:
            sp.right = s.right
        return True

    def preorder(self):
        res = []
        def _pre(n):
            if not n:
                return
            res.append(n.key)
            _pre(n.left)
            _pre(n.right)
        _pre(self.root)
        return res

    def inorder(self):
        res = []
        def _in(n):
            if not n:
                return
            _in(n.left)
            res.append(n.key)
            _in(n.right)
        _in(self.root)
        return res

    def postorder(self):
        res = []
        def _post(n):
            if not n:
                return
            _post(n.left)
            _post(n.right)
            res.append(n.key)
        _post(self.root)
        return res

    def level_order(self):
        if not self.root:
            return []
        q, out = deque([self.root]), []
        while q:
            k, level = len(q), []
            for _ in range(k):
                u = q.popleft()
                level.append(u.key)
                if u.left:
                    q.append(u.left)
                if u.right:
                    q.append(u.right)
            out.append(level)
        return out

def build_demo_bst():
    b = BST()
    for x in [8, 3, 10, 1, 6, 14, 4, 7, 13]:
        b.insert(x)
    return b
