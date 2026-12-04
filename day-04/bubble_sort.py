"""Day 4: 冒泡排序 (bubble sort).

对列表做冒泡排序，并提供一个带提前结束优化的版本。
"""


def bubble_sort(values: list[int]) -> list[int]:
    """返回排序后的新列表（升序），不修改原列表。"""
    result = list(values)
    n = len(result)
    for i in range(n):
        swapped = False
        for j in range(n - 1 - i):
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True
        if not swapped:
            break
    return result


def main() -> None:
    examples = [
        [5, 2, 9, 1, 5, 6],
        [3, 2, 1],
        [1, 2, 3],
        [],
        [42],
    ]
    for example in examples:
        print(f"{example} -> {bubble_sort(example)}")


if __name__ == "__main__":
    main()


# 自测
assert bubble_sort([5, 2, 9, 1, 5, 6]) == [1, 2, 5, 5, 6, 9]
assert bubble_sort([3, 2, 1]) == [1, 2, 3]
assert bubble_sort([1, 2, 3]) == [1, 2, 3]
assert bubble_sort([]) == []
assert bubble_sort([42]) == [42]
assert bubble_sort([0, -1, 7, -3]) == [-3, -1, 0, 7]
_original = [4, 1, 3]
assert bubble_sort(_original) == [1, 3, 4]
assert _original == [4, 1, 3]
