"""Day 23: 0/1 knapsack.

Given item weights and values and a knapsack capacity, return the
maximum total value obtainable by picking each item at most once
without exceeding the capacity.

Method: dynamic programming with a one-dimensional table.
``dp[c]`` is the best value achievable with capacity ``c`` using the
items processed so far. For each item, update capacities from high to
low so the same item is never counted twice in one round:
``dp[c] = max(dp[c], dp[c - weight] + value)``.

Time complexity O(n * capacity), space O(capacity).
"""


def knapsack(weights, values, capacity):
    dp = [0] * (capacity + 1)
    for weight, value in zip(weights, values):
        for c in range(capacity, weight - 1, -1):
            candidate = dp[c - weight] + value
            if candidate > dp[c]:
                dp[c] = candidate
    return dp[capacity]


if __name__ == "__main__":
    assert knapsack([], [], 10) == 0
    assert knapsack([1, 3, 4, 5], [1, 4, 5, 7], 7) == 9  # weights 3 + 4
    assert knapsack([2, 3, 4, 5], [3, 4, 5, 6], 5) == 7  # weights 2 + 3
    assert knapsack([5], [10], 4) == 0  # item does not fit
    assert knapsack([5], [10], 5) == 10
    assert knapsack([1, 2, 3], [6, 10, 12], 5) == 22  # weights 2 + 3
    assert knapsack([1, 1, 1], [5, 5, 5], 2) == 10  # each item at most once

    print("knapsack([1, 3, 4, 5], [1, 4, 5, 7], 7):",
          knapsack([1, 3, 4, 5], [1, 4, 5, 7], 7))
    print("All tests passed.")
