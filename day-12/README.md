# Day 12: 二叉树中序遍历 (binary tree inorder traversal)

## 做法

- `TreeNode`：保存 `value`、`left`、`right`。
- 递归版 `inorder_recursive`：先左子树，再根节点，再右子树，天然得到升序（对二叉搜索树）。
- 迭代版 `inorder_iterative`：用显式栈模拟递归——沿左子树一路入栈，弹出后访问，再转右子树。
- 两个版本结果一致，时间复杂度均为 O(n)，递归版空间 O(h)（h 为树高），迭代版同样 O(h)。

## 运行方法

```bash
python3 day-12/binary_tree.py
```

脚本内置 assert 自测，运行无报错即全部通过。
