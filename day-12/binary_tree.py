"""Day 12: 二叉树中序遍历 (binary tree inorder traversal).

用递归实现二叉树的中序遍历（左子树 -> 根 -> 右子树），
并给出迭代版（显式栈）作为对照。
"""


class TreeNode:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def inorder_recursive(root):
    """递归中序遍历，返回值的列表。"""
    if root is None:
        return []
    return inorder_recursive(root.left) + [root.value] + inorder_recursive(root.right)


def inorder_iterative(root):
    """迭代中序遍历，用显式栈模拟递归。"""
    out, stack, cur = [], [], root
    while stack or cur is not None:
        while cur is not None:
            stack.append(cur)
            cur = cur.left
        cur = stack.pop()
        out.append(cur.value)
        cur = cur.right
    return out


def build_sample():
    #       4
    #      / \
    #     2   6
    #    / \ / \
    #   1  3 5  7
    return TreeNode(4,
                    TreeNode(2, TreeNode(1), TreeNode(3)),
                    TreeNode(6, TreeNode(5), TreeNode(7)))


def main():
    tree = build_sample()
    print("recursive:", inorder_recursive(tree))
    print("iterative:", inorder_iterative(tree))


if __name__ == "__main__":
    main()


# 自测
assert inorder_recursive(None) == [] and inorder_iterative(None) == []
assert inorder_recursive(TreeNode(42)) == [42]
assert inorder_iterative(TreeNode(42)) == [42]
assert inorder_recursive(build_sample()) == [1, 2, 3, 4, 5, 6, 7]
assert inorder_iterative(build_sample()) == [1, 2, 3, 4, 5, 6, 7]
_left = TreeNode(1, TreeNode(2, TreeNode(3)))
assert inorder_recursive(_left) == [3, 2, 1]
assert inorder_iterative(_left) == [3, 2, 1]
