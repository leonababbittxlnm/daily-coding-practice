# Day 14: 广度优先搜索 (breadth-first search, BFS)

## 做法

- `bfs(graph, start)`：用 `collections.deque` 作队列，起点入队；每次取出队首访问，把未访问过的邻居入队。先访问的节点离起点更近，所以访问顺序按层展开。
- `bfs_distances(graph, start)`：同一趟遍历顺带记录每个节点首次被发现时的层数，即到起点的最短边数（无权图）。
- 时间复杂度 O(V + E)，空间复杂度 O(V)。

## 运行方法

```bash
python3 day-14/bfs.py
```

脚本内置 assert 自测，运行无报错即全部通过。
