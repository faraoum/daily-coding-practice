# Day 28: 前缀和 + 哈希表（和为 K 的子数组）

统计整数数组中和恰好为 `k` 的连续子数组个数。

## 做法

设前缀和 `prefix[i]` 为前 `i` 个元素之和（`prefix[0] = 0`）。
子数组 `nums[j:i]` 的和为 `prefix[i] - prefix[j]`，等于 `k`
当且仅当 `prefix[j] = prefix[i] - k`。

遍历数组维护当前前缀和，用哈希表记录已出现过的前缀和及其次数：
每到一个位置，先把表中 `prefix - k` 的次数累加到答案，
再把当前前缀和计入表。初始表中放入 `{0: 1}` 表示空前缀，
这样从下标 0 开始的子数组也能被统计到。

时间复杂度 O(n)，空间复杂度 O(n)。

## 运行

```bash
python3 day-28/subarray_sum_equals_k.py
```

输出 `all tests passed` 表示自测通过。
