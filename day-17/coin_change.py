"""Day 17: Coin change (dynamic programming).

Given coin denominations and a target amount, find the fewest coins
needed to make up the amount. Each denomination can be reused any
number of times. Return -1 when the amount cannot be formed.
"""


def coin_change(coins: list[int], amount: int) -> int:
    """Return the minimum number of coins summing to ``amount``.

    Bottom-up DP: dp[x] is the fewest coins needed for amount x.
    dp[0] = 0, and dp[x] = 1 + min(dp[x - coin]) over usable coins.
    Unreachable amounts keep the sentinel value amount + 1.
    Time O(amount * len(coins)), space O(amount).
    """
    if amount < 0:
        return -1
    unreachable = amount + 1
    dp = [unreachable] * (amount + 1)
    dp[0] = 0
    for x in range(1, amount + 1):
        for coin in coins:
            if coin <= x and dp[x - coin] + 1 < dp[x]:
                dp[x] = dp[x - coin] + 1
    return dp[amount] if dp[amount] != unreachable else -1


if __name__ == "__main__":
    assert coin_change([1, 2, 5], 11) == 3      # 5 + 5 + 1
    assert coin_change([2], 3) == -1            # cannot form 3
    assert coin_change([1], 0) == 0             # no coins needed
    assert coin_change([1, 3, 4], 6) == 2       # 3 + 3 beats greedy 4+1+1
    assert coin_change([186, 419, 83, 408], 6249) == 20
    print("coin_change: all tests passed")
