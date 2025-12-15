class Node:
    def __init__(self, key):
        self.left: Node | None = None
        self.right: Node | None = None
        self.val: int = key