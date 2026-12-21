"""Day 21: insertion sort (插入排序).

把列表分成已排序和未排序两部分: 每次取未排序部分的第一个元素,
把它插入到已排序部分的正确位置. 对小规模或近乎有序的数据很高效,
且是稳定排序. 时间复杂度: 最坏/平均 O(n^2), 最好(已排序) O(n).
"""


def insertion_sort(items):
    """Return a new list with the elements of *items* in ascending order."""
    result = list(items)
    for i in range(1, len(result)):
        current = result[i]
        j = i - 1
        while j >= 0 and result[j] > current:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = current
    return result


def _self_test():
    assert insertion_sort([]) == []
    assert insertion_sort([1]) == [1]
    assert insertion_sort([3, 1, 2]) == [1, 2, 3]
    assert insertion_sort([1, 2, 3, 4]) == [1, 2, 3, 4]
    assert insertion_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]
    assert insertion_sort([3, 1, 4, 1, 5, 9, 2, 6]) == [1, 1, 2, 3, 4, 5, 6, 9]
    assert insertion_sort([-3, 0, -1, 2]) == [-3, -1, 0, 2]
    assert insertion_sort(["pear", "apple", "fig"]) == ["apple", "fig", "pear"]
    # The input list must not be modified.
    original = [4, 2, 3, 1]
    assert insertion_sort(original) == [1, 2, 3, 4]
    assert original == [4, 2, 3, 1]
    # Already-sorted input is the best case: a single pass, no moves.
    assert insertion_sort(list(range(10))) == list(range(10))
    print("All insertion sort self-tests passed.")


if __name__ == "__main__":
    _self_test()
