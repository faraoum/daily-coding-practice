# Day 31: Minimum Path Sum

## Problem

Given an `m x n` grid of non-negative numbers, find a path from the
top-left corner to the bottom-right corner that minimizes the sum of
all numbers along the path. You may only move right or down.

## Approach

Dynamic programming with a single row of state. `dp[j]` holds the
cheapest cost to reach the current row's column `j`. Scanning row by
row, the cost to enter a cell is its own value plus the cheaper of:

- the cell above it (`dp[j]` before it is updated), and
- the cell to its left (`dp[j - 1]` after it is updated).

The first row can only be reached from the left, and the first column
only from above, so those are handled as special cases.

- Time: `O(m * n)`
- Extra space: `O(n)`

## Run

```bash
python3 day-31/minimum_path_sum.py
```
