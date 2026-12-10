# Day 10: 单链表 (singly linked list)

## 做法

- `Node`：保存 `value` 和指向下一个节点的 `next`。
- `LinkedList.append`：从头走到尾节点后挂上新节点，O(n)；`to_list` / `find` 均为一次遍历 O(n)。
- `delete(value)`：用 prev/cur 双指针删除第一个匹配节点，注意删除头节点的分支。
- `reverse()`：原地反转，只改指针方向，时间 O(n)、空间 O(1)。

## 运行方法

```bash
python3 day-10/linked_list.py
```

脚本内置 assert 自测，运行无报错即全部通过。
