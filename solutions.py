from print_tree import print_tree
from tree_samples import *


def find_max_value(root: Node) -> int | None:
    """
    Find the highest (maximum) value in a binary tree.

    :param root: The root node of the binary tree
    :return: The maximum value found in the tree, or None if the tree is empty
    """
    if root is None:
        return None

    left_max = find_max_value(root.left)
    right_max = find_max_value(root.right)

    current_max = root.val
    if left_max is not None and left_max > current_max:
        current_max = left_max
    if right_max is not None and right_max > current_max:
        current_max = right_max
    return current_max


def find_min_value(root: Node) -> int | None:
    """
    Find the minimum value in a binary tree.

    :param root: The root node of the binary tree
    :return: The minimum value found in the tree, or None if the tree is empty
    """
    if root is None:
        return None

    left_min = find_min_value(root.left)
    right_min = find_min_value(root.right)

    current_min = root.val
    if left_min is not None and left_min < root.val:
        current_min = left_min
    if right_min is not None and right_min < root.val:
        current_min = right_min
    return current_min


def calculate_sum(root: Node):
    """
    Calculate the sum of all values in a binary tree.

    :param root: The root node of the binary tree
    :return: The total (sum) of all node values in the binary tree, or None if the tree is empty
    """
    if root is None:
        return 0

    node_value = 0 if root.val is None else root.val

    left_sum = calculate_sum(root.left)
    right_sum = calculate_sum(root.right)
    return node_value + left_sum + right_sum


if __name__ == "__main__":
    trees = {
        "single_node_tree": single_node_tree,
        "left_skewed_tree": left_skewed_tree,
        "right_skewed_tree": right_skewed_tree,
        "irregular_tree": irregular_tree,
        "negative_tree": negative_tree,
        "duplicate_values_tree": duplicate_values_tree,
        "none_node_tree": none_node_tree
    }
    for tree in trees:
        print(f"Tree: {tree}")
        print("(right branch up, left branch down)")
        print_tree(trees[tree])
        print(f"Max Value: {find_max_value(trees[tree])}")
        print(f"Min Value: {find_min_value(trees[tree])}")
        print(f"Sum Value: {calculate_sum(trees[tree])}")
        print(f"{'='*50}")
