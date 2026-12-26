"""Day 26: 0/1 knapsack (dynamic programming).

You have a knapsack that can carry at most `capacity` weight and a list
of items, each with a weight and a value. Each item can be taken at most
once (that is the "0/1" part). The goal is to pick a subset whose total
weight fits the capacity and whose total value is as large as possible.

The trick is a table: `dp[w]` is the best value achievable with capacity
`w` using the items seen so far. For each item we update the table
backwards, from high capacity down to the item's weight, so the item is
only counted once:

    dp[w] = max(dp[w], dp[w - weight] + value)

Going backwards matters: a forward pass would let the same item be
"used" again in the same round, which would turn this into the
unbounded knapsack instead. One row of `capacity + 1` numbers is enough,
so the space is O(capacity) and the time is O(items x capacity).

`knapsack_max_value` returns just the best value. `knapsack_items`
rebuilds one optimal choice by walking the items backwards and checking
which ones actually improved the table.
"""


def knapsack_max_value(weights, values, capacity):
    """Return the maximum total value that fits in `capacity`."""
    if capacity < 0:
        raise ValueError("capacity must be non-negative")
    if len(weights) != len(values):
        raise ValueError("weights and values must have the same length")
    for w in weights:
        if w < 0:
            raise ValueError("weights must be non-negative")
    dp = [0] * (capacity + 1)
    for weight, value in zip(weights, values):
        for w in range(capacity, weight - 1, -1):
            dp[w] = max(dp[w], dp[w - weight] + value)
    return dp[capacity]


def knapsack_items(weights, values, capacity):
    """Return one optimal subset of item indices (in original order)."""
    if capacity < 0:
        raise ValueError("capacity must be non-negative")
    if len(weights) != len(values):
        raise ValueError("weights and values must have the same length")
    # Keep a snapshot of the table after each item, so we can trace back
    # which items were taken.
    tables = [[0] * (capacity + 1)]
    for weight, value in zip(weights, values):
        prev = tables[-1]
        row = prev[:]
        for w in range(capacity, weight - 1, -1):
            row[w] = max(row[w], prev[w - weight] + value)
        tables.append(row)
    chosen = []
    w = capacity
    for i in range(len(weights) - 1, -1, -1):
        if tables[i + 1][w] != tables[i][w]:
            chosen.append(i)
            w -= weights[i]
    return chosen[::-1]


def _test_classic_example():
    # The textbook case: weights [1, 3, 4, 5], values [1, 4, 5, 7],
    # capacity 7. Best is items 1 and 2 (3 + 4 = 7 weight, 4 + 5 = 9).
    weights = [1, 3, 4, 5]
    values = [1, 4, 5, 7]
    assert knapsack_max_value(weights, values, 7) == 9
    assert knapsack_items(weights, values, 7) == [1, 2]


def _test_edge_cases():
    assert knapsack_max_value([], [], 10) == 0
    assert knapsack_items([], [], 10) == []
    # Nothing fits.
    assert knapsack_max_value([5, 6], [10, 20], 4) == 0
    assert knapsack_items([5, 6], [10, 20], 4) == []
    # Zero capacity holds nothing.
    assert knapsack_max_value([1], [99], 0) == 0
    # A zero-weight item is always free value.
    assert knapsack_max_value([0, 2], [5, 3], 2) == 8
    assert knapsack_items([0, 2], [5, 3], 2) == [0, 1]
    # Take everything when it all fits.
    assert knapsack_max_value([1, 2, 3], [6, 10, 12], 6) == 28
    assert knapsack_items([1, 2, 3], [6, 10, 12], 6) == [0, 1, 2]


def _test_reconstruction_is_consistent():
    weights = [2, 3, 4, 5, 9]
    values = [3, 4, 5, 8, 10]
    for capacity in range(0, 16):
        chosen = knapsack_items(weights, values, capacity)
        total_weight = sum(weights[i] for i in chosen)
        total_value = sum(values[i] for i in chosen)
        assert total_weight <= capacity
        assert total_value == knapsack_max_value(weights, values, capacity)
        assert chosen == sorted(set(chosen))  # each item at most once


def _test_invalid_input():
    try:
        knapsack_max_value([1], [1], -1)
    except ValueError:
        pass
    else:
        raise AssertionError("negative capacity should raise ValueError")
    try:
        knapsack_max_value([1, 2], [1], 5)
    except ValueError:
        pass
    else:
        raise AssertionError("mismatched lengths should raise ValueError")


if __name__ == "__main__":
    _test_classic_example()
    _test_edge_cases()
    _test_reconstruction_is_consistent()
    _test_invalid_input()
    print("All knapsack self-tests passed.")
