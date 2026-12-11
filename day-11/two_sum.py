"""Day 11: 两数之和 / 哈希表 (two sum).

用哈希表一遍扫描，在列表中找两个数使其和等于 target。
"""


def two_sum(values: list[int], target: int) -> tuple[int, int] | None:
    """返回下标对 (i, j)，满足 i < j 且 values[i] + values[j] == target；无解返回 None。"""
    seen: dict[int, int] = {}
    for j, value in enumerate(values):
        need = target - value
        if need in seen:
            return (seen[need], j)
        seen[value] = j
    return None


def main() -> None:
    print(two_sum([2, 7, 11, 15], 9))
    print(two_sum([3, 2, 4], 6))
    print(two_sum([1, 2, 3], 100))


if __name__ == "__main__":
    main()


# 自测
assert two_sum([2, 7, 11, 15], 9) == (0, 1)
assert two_sum([3, 2, 4], 6) == (1, 2)
assert two_sum([3, 3], 6) == (0, 1)
assert two_sum([1, 2, 3], 100) is None
assert two_sum([], 0) is None
assert two_sum([-1, 5, 4], 4) == (0, 1)
