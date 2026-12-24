"""Day 24: heap sort.

Heap sort turns the list into a max-heap (every parent >= its children),
then repeatedly moves the largest element to the end of the list and
re-heapifies the remaining part. No extra list is needed, so it sorts in
place in O(n log n) time.

`_sift_down(heap, root, end)` pushes the element at `root` down until
the heap property holds again below `end`. `heap_sort` first builds the
heap bottom-up (cheaper than inserting one by one), then extracts the
maximum `n - 1` times. The input list is sorted in place and returned.

Heap sort completes the classic sorting set in this repo so far: bubble,
merge, quick, insertion and selection sort. Unlike quick sort it is not
faster on average, but its worst case stays O(n log n); unlike merge
sort it needs no extra memory. It is not stable: equal elements may
change relative order.
"""


def _sift_down(heap, root, end):
    """Restore the max-heap property in heap[root:end] (end exclusive)."""
    while True:
        largest = root
        left = 2 * root + 1
        right = left + 1
        if left < end and heap[left] > heap[largest]:
            largest = left
        if right < end and heap[right] > heap[largest]:
            largest = right
        if largest == root:
            return
        heap[root], heap[largest] = heap[largest], heap[root]
        root = largest


def heap_sort(items):
    """Sort `items` in place (ascending) and return the same list."""
    n = len(items)
    # Build the max-heap bottom-up: sift down every parent, last first.
    for root in range(n // 2 - 1, -1, -1):
        _sift_down(items, root, n)
    # Extract the maximum to the end, one by one, shrinking the heap.
    for end in range(n - 1, 0, -1):
        items[0], items[end] = items[end], items[0]
        _sift_down(items, 0, end)
    return items


if __name__ == "__main__":
    assert heap_sort([]) == []
    assert heap_sort([1]) == [1]
    assert heap_sort([3, 1, 2]) == [1, 2, 3]
    assert heap_sort([5, 2, 9, 1, 7, 6, 3]) == [1, 2, 3, 5, 6, 7, 9]
    assert heap_sort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]
    assert heap_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]
    assert heap_sort([4, 2, 4, 1, 2]) == [1, 2, 2, 4, 4]
    assert heap_sort([-3, 0, -1, 5, 2]) == [-3, -1, 0, 2, 5]
    assert heap_sort(["pear", "apple", "fig", "banana"]) == [
        "apple",
        "banana",
        "fig",
        "pear",
    ]

    # Same list object is sorted in place and returned.
    data = [8, 3, 6]
    assert heap_sort(data) is data and data == [3, 6, 8]

    # Larger random-ish input matches the built-in sort.
    import random

    random.seed(24)
    big = [random.randint(-100, 100) for _ in range(200)]
    assert heap_sort(big) == sorted(big)

    print("All heap sort self-tests passed.")
