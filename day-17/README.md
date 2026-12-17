# Day 17: Coin Change (Dynamic Programming)

Given coin denominations and a target amount, find the fewest coins
needed to make up the amount (each denomination reusable), or -1 if
the amount cannot be formed.

## Approach

- Bottom-up DP: `dp[x]` is the fewest coins needed for amount `x`.
- `dp[0] = 0`; for `x >= 1`, `dp[x] = 1 + min(dp[x - coin])` over all
  coins not larger than `x`.
- Unreachable amounts keep the sentinel `amount + 1`, which maps to -1.
- Unlike the greedy choice, DP stays optimal for denominations such
  as `[1, 3, 4]` with amount 6 (3 + 3 instead of 4 + 1 + 1).
- Time O(amount * len(coins)), space O(amount).

## Run

```bash
python3 day-17/coin_change.py
```
