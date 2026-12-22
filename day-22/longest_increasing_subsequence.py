"""Day 22: Longest increasing subsequence (LIS).

Given a list of numbers, return the length of the longest strictly
increasing subsequence (not necessarily contiguous).

Method: patience sorting. ``tails[i]`` is the smallest possible last
value of an increasing subsequence of length ``i + 1`` seen so far.
For each number, binary-search where it belongs in ``tails`` and
replace that slot (or append if it extends every subsequence).
``tails`` itself is not necessarily a subsequence, but its length is
the LIS length.

Time complexity O(n log n), space O(n).
"""

from bisect import bisect_left


def length_of_lis(nums):
    tails = []
    for x in nums:
        i = bisect_left(tails, x)
        if i == len(tails):
            tails.append(x)
        else:
            tails[i] = x
    return len(tails)


if __name__ == "__main__":
    assert length_of_lis([]) == 0
    assert length_of_lis([7]) == 1
    assert length_of_lis([10, 9, 2, 5, 3, 7, 101, 18]) == 4  # 2, 3, 7, 101
    assert length_of_lis([0, 1, 0, 3, 2, 3]) == 4  # 0, 1, 2, 3
    assert length_of_lis([7, 7, 7, 7]) == 1  # strictly increasing
    assert length_of_lis([5, 4, 3, 2, 1]) == 1
    assert length_of_lis([1, 2, 3, 4, 5]) == 5

    print("length_of_lis([10, 9, 2, 5, 3, 7, 101, 18]):",
          length_of_lis([10, 9, 2, 5, 3, 7, 101, 18]))
    print("All tests passed.")
