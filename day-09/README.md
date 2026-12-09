# Day 9: 栈与队列 (stack and queue)

## 做法

- `Stack`：用 list 实现后进先出（LIFO），`push` / `pop` / `peek` 均为 O(1) 摊还。
- `Queue`：用 `collections.deque` 实现先进先出（FIFO），`popleft` 为 O(1)，避免 list 头部删除的 O(n)。
- `is_balanced(text)`：用栈检查 `() [] {}` 是否正确配对，左括号入栈，右括号须与栈顶配对。

## 运行方法

```bash
python3 day-09/stack_queue.py
```

脚本内置 assert 自测，运行无报错即全部通过。
