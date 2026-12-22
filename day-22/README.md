# Day 22: 最长递增子序列

给定一个数字列表，返回最长严格递增子序列的长度（子序列不要求连续）。

做法：耐心排序（patience sorting）。维护数组 `tails`，其中 `tails[i]`
表示目前见过的、长度为 `i + 1` 的递增子序列所能取得的最小末尾值。
对每个数字用二分查找（`bisect_left`）找到它在 `tails` 中的位置并
替换该槽位；若它比所有槽位都大，则追加到末尾，表示最长长度加一。
`tails` 本身不一定是一个子序列，但它的长度就是答案。

时间复杂度 O(n log n)，空间复杂度 O(n)。

运行：

```bash
python3 day-22/longest_increasing_subsequence.py
```
