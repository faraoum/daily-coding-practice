"""Day 28: 前缀和 + 哈希表 —— 和为 K 的子数组个数。

给定整数数组 nums 和整数 k，统计和恰好为 k 的连续子数组个数。

思路：设前缀和 prefix[i] = nums[0] + ... + nums[i-1]（prefix[0] = 0）。
子数组 nums[j:i] 的和为 prefix[i] - prefix[j]，等于 k 当且仅当
prefix[j] = prefix[i] - k。遍历时用哈希表记录已出现的前缀和次数，
每到一个位置，先查表中有多少个 prefix[i] - k，累加到答案，
再把当前前缀和计入表。一次遍历，时间 O(n)，空间 O(n)。
"""


def subarray_sum(nums: list[int], k: int) -> int:
    count = 0
    prefix = 0
    seen: dict[int, int] = {0: 1}  # 空前缀，前缀和 0 出现 1 次
    for x in nums:
        prefix += x
        count += seen.get(prefix - k, 0)
        seen[prefix] = seen.get(prefix, 0) + 1
    return count


if __name__ == "__main__":
    assert subarray_sum([1, 1, 1], 2) == 2
    assert subarray_sum([1, 2, 3], 3) == 2
    assert subarray_sum([1, -1, 0], 0) == 3
    assert subarray_sum([], 0) == 0
    assert subarray_sum([3, 4, 7, 2, -3, 1, 4, 2], 7) == 4
    print("all tests passed")
