def selection_sort(items):
    """Return a new list with the items in ascending order.

    Selection sort: repeatedly find the smallest remaining element and
    move it to the end of the sorted prefix. Time complexity O(n^2);
    it is simple and in-place in spirit, but not stable.
    """
    result = list(items)
    n = len(result)
    for i in range(n):
        min_index = i
        for j in range(i + 1, n):
            if result[j] < result[min_index]:
                min_index = j
        result[i], result[min_index] = result[min_index], result[i]
    return result


def _run_self_tests():
    assert selection_sort([]) == []
    assert selection_sort([1]) == [1]
    assert selection_sort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]
    assert selection_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]
    assert selection_sort([3, 1, 4, 1, 5, 9, 2, 6]) == [1, 1, 2, 3, 4, 5, 6, 9]
    assert selection_sort([-3, -1, -7, 0, 2]) == [-7, -3, -1, 0, 2]
    assert selection_sort(["pear", "apple", "fig"]) == ["apple", "fig", "pear"]
    original = [4, 2, 3, 1]
    sorted_copy = selection_sort(original)
    assert sorted_copy == [1, 2, 3, 4]
    assert original == [4, 2, 3, 1], "input list must not be modified"
    print("All selection sort self-tests passed.")


if __name__ == "__main__":
    _run_self_tests()
