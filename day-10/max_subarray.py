"""Day 10: maximum subarray sum (Kadane's algorithm).

Given a list of integers (may contain negatives), find the contiguous
subarray with the largest sum and return its sum plus its start/end indices.
"""


def max_subarray(nums):
    """Return (max_sum, start, end) for the maximum-sum contiguous subarray.

    Kadane's algorithm: one pass, O(n) time, O(1) extra space.
    Works when all numbers are negative (returns the least negative one).
    """
    if not nums:
        raise ValueError("nums must not be empty")

    best_sum = nums[0]
    best_start = best_end = 0
    cur_sum = nums[0]
    cur_start = 0

    for i in range(1, len(nums)):
        if cur_sum < 0:
            cur_sum = nums[i]
            cur_start = i
        else:
            cur_sum += nums[i]

        if cur_sum > best_sum:
            best_sum = cur_sum
            best_start, best_end = cur_start, i

    return best_sum, best_start, best_end


if __name__ == "__main__":
    # Mixed numbers: best is [4, -1, 2, 1] = 6
    assert max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == (6, 3, 6)
    # All negative: pick the single largest element
    assert max_subarray([-3, -1, -4]) == (-1, 1, 1)
    # Single element
    assert max_subarray([5]) == (5, 0, 0)
    # All positive: whole array
    assert max_subarray([1, 2, 3]) == (6, 0, 2)
    # Best subarray at the end
    assert max_subarray([-5, -1, 2, 3]) == (5, 2, 3)
    # Zeros mixed in: best is [0, 2] starting at index 2
    assert max_subarray([0, -1, 0, 2, -1]) == (2, 2, 3)
    # All zeros
    assert max_subarray([0, 0, 0]) == (0, 0, 0)

    print("All tests passed.")
    print(max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]))
