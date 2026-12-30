"""Day 30: 合并区间 (merge intervals, 贪心).

给定一组区间 [start, end], 把所有重叠的区间合并成不重叠的区间.

做法: 先按起点排序, 再从左往右扫一遍, 维护当前合并中的区间:
下一个区间的起点 <= 当前区间的终点, 说明重叠, 把终点取两者的
最大值; 否则当前区间已经定型, 收进结果, 从下一个区间重新开始.

这个思路的关键是排序之后 \"重叠\" 只需要看相邻的区间:
排好序以后, 如果一个区间和当前区间不重叠, 它和后面所有的
区间也不会和当前区间重叠 (后面的起点只会更大).

`merge_intervals` 不修改输入, 返回新的区间列表.
"""

from typing import List, Tuple


def merge_intervals(intervals: List[Tuple[int, int]]) -> List[Tuple[int, int]]:
    """合并所有重叠区间, 返回排序后互不重叠的区间列表 (O(n log n) 时间)."""
    if not intervals:
        return []
    ordered = sorted(intervals)
    merged = [list(ordered[0])]
    for start, end in ordered[1:]:
        if start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return [tuple(pair) for pair in merged]


def _brute_force(intervals: List[Tuple[int, int]]) -> List[Tuple[int, int]]:
    """暴力对照: 不排序, 反复两两合并所有重叠区间直到不动点, 再按起点排序."""
    merged = [list(pair) for pair in intervals]
    changed = True
    while changed:
        changed = False
        for i in range(len(merged)):
            for j in range(i + 1, len(merged)):
                a, b = merged[i], merged[j]
                if a[0] <= b[1] and b[0] <= a[1]:  # 重叠 (含端点相接)
                    merged[i] = [min(a[0], b[0]), max(a[1], b[1])]
                    del merged[j]
                    changed = True
                    break
            if changed:
                break
    return sorted(tuple(pair) for pair in merged)


def _self_tests() -> None:
    assert merge_intervals([]) == []
    assert merge_intervals([(1, 3)]) == [(1, 3)]
    assert merge_intervals([(1, 3), (2, 6), (8, 10), (15, 18)]) == [
        (1, 6),
        (8, 10),
        (15, 18),
    ]
    assert merge_intervals([(1, 4), (4, 5)]) == [(1, 5)]  # 端点相接也算重叠
    assert merge_intervals([(1, 4), (0, 0)]) == [(0, 0), (1, 4)]
    assert merge_intervals([(1, 4), (2, 3)]) == [(1, 4)]  # 被完全包含
    assert merge_intervals([(5, 7), (1, 3), (2, 4)]) == [(1, 4), (5, 7)]
    assert merge_intervals([(1, 10), (2, 3), (4, 5)]) == [(1, 10)]
    # 输入不被修改
    original = [(3, 5), (1, 2)]
    merge_intervals(original)
    assert original == [(3, 5), (1, 2)]

    # 随机交叉验证: 200 组随机区间, 与不排序的两两合并暴力法对照
    import random

    random.seed(30)
    for _ in range(200):
        intervals = [
            (a, a + random.randint(0, 6))
            for a in (random.randint(0, 20) for _ in range(random.randint(0, 8)))
        ]
        assert merge_intervals(intervals) == _brute_force(intervals), intervals


if __name__ == "__main__":
    _self_tests()
    print("All merge-intervals self-tests passed.")
