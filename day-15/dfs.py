"""Day 15: 深度优先搜索 (depth-first search, DFS).

用递归和显式栈两种方式对无向图做深度优先遍历，
返回从起点出发的访问顺序。
"""


def dfs_recursive(graph, start, visited=None, order=None):
    """递归 DFS。"""
    if visited is None:
        visited = set()
    if order is None:
        order = []
    visited.add(start)
    order.append(start)
    for neighbor in graph.get(start, []):
        if neighbor not in visited:
            dfs_recursive(graph, neighbor, visited, order)
    return order


def dfs_iterative(graph, start):
    """迭代 DFS，用显式栈模拟递归（先压入，后取出）。"""
    visited = {start}
    order = []
    stack = [start]
    while stack:
        node = stack.pop()
        order.append(node)
        for neighbor in reversed(graph.get(node, [])):
            if neighbor not in visited:
                visited.add(neighbor)
                stack.append(neighbor)
    return order


def main():
    graph = {
        "A": ["B", "C"],
        "B": ["A", "D", "E"],
        "C": ["A", "F"],
        "D": ["B"],
        "E": ["B", "F"],
        "F": ["C", "E"],
    }
    print("recursive:", dfs_recursive(graph, "A"))
    print("iterative:", dfs_iterative(graph, "A"))


if __name__ == "__main__":
    main()


# 自测
_g = {"A": ["B", "C"], "B": ["A", "D"], "C": ["A"], "D": ["B"]}
assert dfs_recursive(_g, "A") == ["A", "B", "D", "C"]
assert dfs_iterative(_g, "A") == ["A", "B", "D", "C"]
assert dfs_recursive({}, "X") == ["X"] and dfs_iterative({}, "X") == ["X"]
assert dfs_recursive({"A": ["B"], "B": ["A", "C"], "C": ["B"]}, "C") == ["C", "B", "A"]
# 两个版本在同一图上应给出相同顺序
_big = {"A": ["B", "C"], "B": ["D"], "C": ["E"], "D": [], "E": []}
assert dfs_recursive(_big, "A") == dfs_iterative(_big, "A") == ["A", "B", "D", "C", "E"]
