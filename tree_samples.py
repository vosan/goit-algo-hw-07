from node import Node

# A tree with a single node
single_node_tree = Node(1)

# Left-skewed tree
left_skewed_tree = Node(1)
left_skewed_tree.left = Node(2)
left_skewed_tree.left.left = Node(3)

# Right-skewed tree
right_skewed_tree = Node(1)
right_skewed_tree.right = Node(2)
right_skewed_tree.right.right = Node(3)

# Irregular tree (mixed missing children)
irregular_tree = Node(1)
irregular_tree.left = Node(2)
irregular_tree.right = Node(3)
irregular_tree.left.right = Node(4)
irregular_tree.right.right = Node(4)
irregular_tree.left.right.left = Node(5)

# Negative values tree
negative_tree = Node(-1)
negative_tree.left = Node(-2)
negative_tree.right = Node(-3)
negative_tree.left.left = Node(-4)
negative_tree.left.right = Node(-5)

# Duplicate values tree
duplicate_values_tree = Node(1)
duplicate_values_tree.left = Node(2)
duplicate_values_tree.right = Node(3)
duplicate_values_tree.left.left = Node(2)
duplicate_values_tree.left.right = Node(3)

# A tree with node == None
none_node_tree = None
