# Day 15: 深度优先搜索 (depth-first search, DFS)

## 做法

- `dfs_recursive(graph, start)`：递归实现——访问当前节点后，沿第一个未访问的邻居一路深入，到底再回溯。
- `dfs_iterative(graph, start)`：用显式栈模拟递归；邻居按反序入栈，保证弹出顺序与递归版一致。
- 与 Day 14 的 BFS 对比：BFS 按层展开（队列），DFS 沿一条路走到底再回溯（栈/递归），两者时间复杂度均为 O(V + E)。

## 运行方法

```bash
python3 day-15/dfs.py
```

脚本内置 assert 自测，运行无报错即全部通过。
