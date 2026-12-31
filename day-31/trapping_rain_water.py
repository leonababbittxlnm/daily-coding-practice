"""Day 31: 接雨水 (trapping rain water, 双指针).

给定 n 个非负整数表示柱子的高度, 宽度都为 1, 计算下雨之后
这些柱子之间能接住多少雨水.

做法: 左右双指针向中间收拢, 各维护一侧目前为止的最高柱子.
每次移动较矮那一侧的指针: 这一侧的最高柱子决定了该位置的
水位, 因为另一侧至少有一样高的柱子挡着 (指针还没走到的那
一侧, 最高柱子只会更高). 该位置能接的水就是水位减去自身高度
(若为负则为 0), 然后更新这一侧的最高柱子.

这个思路的关键是只看较矮的一侧: 水位由两边较矮的最高柱子
决定, 而较矮一侧的最高柱子已经确定, 另一侧再高也不影响水位.

`trap` 不修改输入, 返回能接住的雨水总量.
"""

from typing import List


def trap(height: List[int]) -> int:
    """返回能接住的雨水总量 (O(n) 时间, O(1) 额外空间)."""
    if len(height) < 3:
        return 0
    left, right = 0, len(height) - 1
    left_max = right_max = 0
    water = 0
    while left <= right:
        if height[left] <= height[right]:
            if height[left] >= left_max:
                left_max = height[left]
            else:
                water += left_max - height[left]
            left += 1
        else:
            if height[right] >= right_max:
                right_max = height[right]
            else:
                water += right_max - height[right]
            right -= 1
    return water


def _brute_force(height: List[int]) -> int:
    """暴力对照: 每个位置的水位 = 左右两侧最高柱子的较小值减去自身高度."""
    total = 0
    for i, h in enumerate(height):
        level = min(max(height[: i + 1]), max(height[i:]))
        total += max(0, level - h)
    return total


def _self_tests() -> None:
    assert trap([]) == 0
    assert trap([1]) == 0
    assert trap([1, 2]) == 0
    assert trap([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]) == 6  # 经典例子
    assert trap([4, 2, 0, 3, 2, 5]) == 9
    assert trap([3, 0, 2, 0, 4]) == 7
    assert trap([1, 2, 3, 4, 5]) == 0  # 单调上升, 无处存水
    assert trap([5, 4, 3, 2, 1]) == 0  # 单调下降, 无处存水
    assert trap([2, 0, 2]) == 2
    assert trap([5, 0, 5]) == 5
    assert trap([0, 0, 0]) == 0
    # 输入不被修改
    original = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]
    trap(original)
    assert original == [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]

    # 随机交叉验证: 200 组随机高度, 与逐位置算水位的暴力法对照
    import random

    random.seed(31)
    for _ in range(200):
        heights = [random.randint(0, 9) for _ in range(random.randint(0, 12))]
        assert trap(heights) == _brute_force(heights), heights


if __name__ == "__main__":
    _self_tests()
    print("All trapping-rain-water self-tests passed.")
