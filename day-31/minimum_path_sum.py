"""Day 31: Minimum path sum in a grid (dynamic programming).

Given an m x n grid of non-negative numbers, find a path from the
top-left corner to the bottom-right corner that minimizes the sum of
all numbers along the path. You may only move right or down.

Idea: dp[j] holds the cheapest cost to reach the current row's column
j. Scanning row by row, the cost to enter a cell is its own value plus
the cheaper of the cell above (dp[j] before update) and the cell to
the left (dp[j - 1] after update). One row of state is enough, so the
extra space is O(n) for O(m * n) time.
"""


def min_path_sum(grid: list[list[int]]) -> int:
    if not grid or not grid[0]:
        return 0
    cols = len(grid[0])
    dp = [0] * cols
    for i, row in enumerate(grid):
        for j, value in enumerate(row):
            if i == 0 and j == 0:
                dp[j] = value
            elif i == 0:
                dp[j] = dp[j - 1] + value
            elif j == 0:
                dp[j] = dp[j] + value
            else:
                dp[j] = min(dp[j], dp[j - 1]) + value
    return dp[-1]


if __name__ == "__main__":
    assert min_path_sum([[1, 3, 1], [1, 5, 1], [4, 2, 1]]) == 7
    assert min_path_sum([[1, 2, 3], [4, 5, 6]]) == 12
    assert min_path_sum([[5]]) == 5
    assert min_path_sum([[1, 2], [1, 1]]) == 3
    assert min_path_sum([]) == 0
    print("All tests passed.")
