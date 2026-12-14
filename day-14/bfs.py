"""Day 14: 广度优先搜索 (breadth-first search, BFS).

用队列对无向图做广度优先遍历，返回从起点出发的访问顺序，
以及每个节点到起点的最短边数。
"""

from collections import deque


def bfs(graph, start):
    """返回访问顺序列表。graph 为邻接表 dict[str, list[str]]。"""
    visited = {start}
    order = []
    queue = deque([start])
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    return order


def bfs_distances(graph, start):
    """返回 {节点: 到起点的最短边数}。"""
    dist = {start: 0}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for neighbor in graph.get(node, []):
            if neighbor not in dist:
                dist[neighbor] = dist[node] + 1
                queue.append(neighbor)
    return dist


def main():
    graph = {
        "A": ["B", "C"],
        "B": ["A", "D", "E"],
        "C": ["A", "F"],
        "D": ["B"],
        "E": ["B", "F"],
        "F": ["C", "E"],
    }
    print("order:", bfs(graph, "A"))
    print("distances:", bfs_distances(graph, "A"))


if __name__ == "__main__":
    main()


# 自测
_g = {"A": ["B", "C"], "B": ["A", "D"], "C": ["A"], "D": ["B"]}
assert bfs(_g, "A") == ["A", "B", "C", "D"]
assert bfs_distances(_g, "A") == {"A": 0, "B": 1, "C": 1, "D": 2}
assert bfs({}, "X") == ["X"]
assert bfs_distances({}, "X") == {"X": 0}
assert bfs({"A": ["B"], "B": ["A", "C"], "C": ["B"]}, "C") == ["C", "B", "A"]
