"""Day 17: quick sort.

Quicksort picks a pivot, partitions the list into elements smaller than
the pivot and elements greater than or equal to it, then recursively sorts
both sides. Average time complexity is O(n log n); worst case O(n^2) when
the pivot is always the smallest/largest element (e.g. an already sorted
list with a first-element pivot), which the middle-element pivot used
here avoids for sorted input.
"""


def quick_sort(items):
    """Return a new list with the elements of *items* in ascending order."""
    if len(items) <= 1:
        return list(items)
    pivot = items[len(items) // 2]
    smaller = [x for x in items if x < pivot]
    equal = [x for x in items if x == pivot]
    greater = [x for x in items if x > pivot]
    return quick_sort(smaller) + equal + quick_sort(greater)


def _self_test():
    assert quick_sort([]) == []
    assert quick_sort([1]) == [1]
    assert quick_sort([3, 1, 2]) == [1, 2, 3]
    assert quick_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]
    assert quick_sort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]
    assert quick_sort([3, 3, 1, 2, 3]) == [1, 2, 3, 3, 3]
    assert quick_sort([0, -1, 5, -3, 2]) == [-3, -1, 0, 2, 5]
    assert quick_sort(["pear", "apple", "fig"]) == ["apple", "fig", "pear"]
    # The input list is left untouched.
    data = [4, 2, 3]
    assert quick_sort(data) == [2, 3, 4]
    assert data == [4, 2, 3]
    print("All quick sort self-tests passed.")


if __name__ == "__main__":
    _self_test()
