"""Day 6: 二分查找 (binary search).

在有序列表中用二分查找定位目标值，并实现 bisect 风格的左边界查找。
"""


def binary_search(values: list[int], target: int) -> int:
    """返回 target 在有序列表 values 中的下标；不存在返回 -1。"""
    lo, hi = 0, len(values) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if values[mid] == target:
            return mid
        if values[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1


def lower_bound(values: list[int], target: int) -> int:
    """返回第一个 >= target 的位置（不存在时返回 len(values)）。"""
    lo, hi = 0, len(values)
    while lo < hi:
        mid = (lo + hi) // 2
        if values[mid] < target:
            lo = mid + 1
        else:
            hi = mid
    return lo


def main() -> None:
    data = [1, 3, 5, 7, 9, 11, 13]
    for target in [1, 7, 13, 4, 0, 20]:
        print(f"{target}: index={binary_search(data, target)}")
    print("lower_bound 6:", lower_bound(data, 6))


if __name__ == "__main__":
    main()


# 自测
assert binary_search([1, 3, 5, 7, 9], 1) == 0
assert binary_search([1, 3, 5, 7, 9], 9) == 4
assert binary_search([1, 3, 5, 7, 9], 5) == 2
assert binary_search([1, 3, 5, 7, 9], 4) == -1
assert binary_search([], 1) == -1
assert binary_search([42], 42) == 0
assert binary_search([42], 1) == -1
assert lower_bound([1, 3, 5, 7, 9], 5) == 2
assert lower_bound([1, 3, 5, 7, 9], 4) == 2
assert lower_bound([1, 3, 5, 7, 9], 10) == 5
assert lower_bound([], 1) == 0
