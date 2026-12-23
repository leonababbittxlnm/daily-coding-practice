"""Day 23: Dijkstra's shortest path.

带权有向图上的单源最短路径：用最小堆（优先队列）每次取出当前距离
最小的未处理节点，再用它去松弛所有出边。边权必须非负，否则算法
不再正确（负权图请用 Bellman-Ford）。

时间复杂度：O((V + E) log V)，V 是节点数，E 是边数。
"""

import heapq
from math import inf


def dijkstra(graph, start):
    """返回 (dist, prev)。

    dist[node] 是从 start 到 node 的最短距离，不可达为 inf；
    prev[node] 是最短路径上 node 的前驱节点，起点的前驱为 None。
    graph 是邻接表：{节点: {邻居: 边权, ...}}。
    """
    if start not in graph:
        raise ValueError(f"start node {start!r} is not in the graph")

    nodes = set(graph)
    for edges in graph.values():
        nodes.update(edges)
    dist = {node: inf for node in nodes}
    prev = {node: None for node in nodes}
    dist[start] = 0

    heap = [(0, start)]
    visited = set()
    while heap:
        d, node = heapq.heappop(heap)
        if node in visited or d != dist[node]:
            continue
        visited.add(node)
        for neighbour, weight in graph.get(node, {}).items():
            if weight < 0:
                raise ValueError("Dijkstra requires non-negative weights")
            new_dist = d + weight
            if new_dist < dist[neighbour]:
                dist[neighbour] = new_dist
                prev[neighbour] = node
                heapq.heappush(heap, (new_dist, neighbour))
    return dist, prev


def shortest_path(graph, start, goal):
    """返回从 start 到 goal 的最短路径节点列表；不可达返回 None。"""
    dist, prev = dijkstra(graph, start)
    if dist[goal] == inf:
        return None
    path = []
    node = goal
    while node is not None:
        path.append(node)
        node = prev[node]
    return path[::-1]


if __name__ == "__main__":
    # 经典小例子：A -> F 的最短路是 A-C-B-D-E-F，总长 13。
    graph = {
        "A": {"B": 4, "C": 2},
        "B": {"D": 5},
        "C": {"B": 1, "D": 8, "E": 10},
        "D": {"E": 2, "F": 6},
        "E": {"F": 3},
        "F": {},
        "G": {},  # 孤立节点，不可达
    }

    dist, _ = dijkstra(graph, "A")
    assert dist == {
        "A": 0, "B": 3, "C": 2, "D": 8, "E": 10, "F": 13, "G": inf,
    }, dist
    assert shortest_path(graph, "A", "F") == ["A", "C", "B", "D", "E", "F"]
    assert shortest_path(graph, "A", "A") == ["A"]
    assert shortest_path(graph, "A", "G") is None

    # 只有起点一个节点的图。
    single = {"A": {}}
    assert dijkstra(single, "A")[0] == {"A": 0}
    assert shortest_path(single, "A", "A") == ["A"]

    # 起点不在图中、负权边都应报错。
    try:
        dijkstra(graph, "Z")
    except ValueError:
        pass
    else:
        raise AssertionError("missing start node should raise ValueError")
    try:
        dijkstra({"A": {"B": -1}, "B": {}}, "A")
    except ValueError:
        pass
    else:
        raise AssertionError("negative weight should raise ValueError")

    # 输入图不被修改。
    snapshot = {k: dict(v) for k, v in graph.items()}
    dijkstra(graph, "A")
    assert graph == snapshot

    print("All Dijkstra self-tests passed.")
