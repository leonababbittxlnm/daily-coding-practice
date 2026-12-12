"""Day 12: merge sort (归并排序).

Merge sort splits a list in half, sorts each half recursively, and merges
the two sorted halves back together. It runs in O(n log n) time and is a
stable sort: equal elements keep their original relative order.
"""


def merge_sort(items):
    """Return a new list with the elements of *items* in ascending order."""
    if len(items) <= 1:
        return list(items)
    mid = len(items) // 2
    left = merge_sort(items[:mid])
    right = merge_sort(items[mid:])
    return _merge(left, right)


def _merge(left, right):
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


if __name__ == "__main__":
    assert merge_sort([]) == []
    assert merge_sort([1]) == [1]
    assert merge_sort([3, 1, 2]) == [1, 2, 3]
    assert merge_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]
    assert merge_sort([2, 2, 1, 3, 1]) == [1, 1, 2, 2, 3]
    assert merge_sort([-3, 0, -1, 2]) == [-3, -1, 0, 2]
    assert merge_sort([1, 2, 3]) == [1, 2, 3]  # already sorted
    assert merge_sort(["banana", "apple", "cherry"]) == [
        "apple",
        "banana",
        "cherry",
    ]
    # Stability: equal keys keep their original order.
    pairs = [(2, "a"), (1, "b"), (2, "c"), (1, "d")]
    assert merge_sort(pairs) == [(1, "b"), (1, "d"), (2, "a"), (2, "c")]
    print("All merge sort tests passed.")
    print(merge_sort([38, 27, 43, 3, 9, 82, 10]))
