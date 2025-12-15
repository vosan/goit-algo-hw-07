from node import Node


def print_tree(root: Node | None) -> None:
    """
    Print a binary tree sideways (right branch up, left branch down).
    """
    def _print(node: Node | None, prefix: str, is_left: bool) -> None:
        if node is None:
            return

        if node.right is not None:
            _print(node.right, prefix + ("│   " if is_left else "    "), False)

        connector = "└── " if is_left else "┌── "
        print(prefix + connector + str(node.val))

        if node.left is not None:
            _print(node.left, prefix + ("    " if is_left else "│   "), True)

    if root is None:
        print("(empty)")
        return

    _print(root, "", True)