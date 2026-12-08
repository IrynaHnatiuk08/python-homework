class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def is_valid_bst(root, low=None, high=None):
    """ Each value must lie within the range low and high, which narrows as you move down the tree."""
    if root is None:
        return True
    if low is not None and root.val <= low:
        return False
    if high is not None and root.val >= high:
        return False
    return is_valid_bst(root.left, low, root.val) and is_valid_bst(root.right, root.val, high)


if __name__ == "__main__":
    valid_root = TreeNode(10, TreeNode(5), TreeNode(15))
    print("Чи є дерево коректним BST:", is_valid_bst(valid_root))

    invalid_root = TreeNode(10, TreeNode(5), TreeNode(15, TreeNode(6), TreeNode(20)))
    print("Чи є дерево коректним BST:", is_valid_bst(invalid_root))