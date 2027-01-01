"""Day 32: 最大子数组和 (maximum subarray, Kadane 算法).

给定一个整数数组, 找出其中和最大的连续子数组, 返回这个最大和.

做法: 从左到右扫一遍, 维护以当前位置结尾的最大子数组和.
要么把当前数接在前面的子数组后面, 要么从当前数重新开始, 取
两者中较大的那个; 全局答案就是过程中出现过的最大值.

这个思路的关键是只看"以当前位置结尾": 任何一个最优子数组,
它的右端点必然是某个位置, 而以该位置结尾的最优解只依赖于
前一个位置的最优解, 所以一遍扫描就能得到全局最优.

`max_subarray` 不修改输入, 返回最大子数组和. 数组全是负数时
答案就是其中最大的那个数 (最少取一个元素).
"""

from typing import List


def max_subarray(nums: List[int]) -> int:
    """返回最大子数组和 (O(n) 时间, O(1) 额外空间)."""
    if not nums:
        raise ValueError("nums must not be empty")
    best = current = nums[0]
    for x in nums[1:]:
        current = max(x, current + x)
        best = max(best, current)
    return best


def _brute_force(nums: List[int]) -> int:
    """暴力对照: 枚举所有连续子数组, 取最大的和."""
    best = nums[0]
    for i in range(len(nums)):
        total = 0
        for j in range(i, len(nums)):
            total += nums[j]
            best = max(best, total)
    return best


def _self_tests() -> None:
    assert max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6  # 经典例子
    assert max_subarray([1]) == 1
    assert max_subarray([5, 4, -1, 7, 8]) == 23
    assert max_subarray([-1]) == -1
    assert max_subarray([-2, -3, -1, -5]) == -1  # 全是负数, 取最大的那个
    assert max_subarray([1, 2, 3, 4, 5]) == 15  # 全正数, 全取
    assert max_subarray([-2, 1]) == 1
    assert max_subarray([1, -2, 3, -2, 5]) == 6
    assert max_subarray([0, 0, 0]) == 0
    assert max_subarray([-1, 0, -2]) == 0
    # 空数组应报错
    try:
        max_subarray([])
    except ValueError:
        pass
    else:
        raise AssertionError("empty input should raise ValueError")
    # 输入不被修改
    original = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
    max_subarray(original)
    assert original == [-2, 1, -3, 4, -1, 2, 1, -5, 4]

    # 随机交叉验证: 200 组随机数组, 与枚举所有子数组的暴力法对照
    import random

    random.seed(32)
    for _ in range(200):
        nums = [random.randint(-9, 9) for _ in range(random.randint(1, 12))]
        assert max_subarray(nums) == _brute_force(nums), nums


if __name__ == "__main__":
    _self_tests()
    print("All maximum-subarray self-tests passed.")
