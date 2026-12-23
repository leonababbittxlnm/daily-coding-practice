# Day 23: Dijkstra's Shortest Path

Dijkstra 算法求带权有向图的单源最短路径：维护每个节点到起点的当前
最短距离，用最小堆每次取出距离最小的未处理节点，再用它去松弛所有
出边（尝试经由该节点到达邻居是否更短）。前提是所有边权非负；有负
权边时算法不再正确，需要改用 Bellman-Ford。时间复杂度 O((V + E) log V)。

`dijkstra(graph, start)` 返回 `(dist, prev)`：`dist` 是起点到各节点
的最短距离（不可达为 `inf`），`prev` 记录最短路径上的前驱节点；
`shortest_path(graph, start, goal)` 在此基础上重建出完整的最短路径。

## Run

```bash
python3 day-23/dijkstra.py
```

## Self-test

脚本内置少量 `assert` 自测：经典六节点图的各点最短距离与 A→F
最短路径、起点到自身、不可达节点、单节点图、起点不在图中、负权边
报错，以及确认输入图不被修改。运行通过会打印
`All Dijkstra self-tests passed.`。
