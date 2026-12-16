"""Day 16: Top K largest elements with a min-heap.

Keep a min-heap of size k holding the k largest values seen so far.
The heap root is the smallest among them, i.e. the current k-th largest.
Each new value only enters the heap if it beats that root, giving
O(n log k) time and O(k) extra space instead of sorting everything.
"""

import heapq


def top_k_largest(nums: list[int], k: int) -> list[int]:
    """Return the k largest values in nums, sorted descending."""
    if k <= 0:
        return []
    heap: list[int] = []
    for num in nums:
        if len(heap) < k:
            heapq.heappush(heap, num)
        elif num > heap[0]:
            heapq.heapreplace(heap, num)
    return sorted(heap, reverse=True)


def kth_largest(nums: list[int], k: int) -> int:
    """Return the k-th largest value (1-based)."""
    if not 1 <= k <= len(nums):
        raise ValueError("k out of range")
    return top_k_largest(nums, k)[-1]


if __name__ == "__main__":
    assert top_k_largest([3, 2, 1, 5, 6, 4], 2) == [6, 5]
    assert top_k_largest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4) == [6, 5, 5, 4]
    assert top_k_largest([1], 1) == [1]
    assert top_k_largest([7, 7, 7], 2) == [7, 7]
    assert top_k_largest([5, 4, 3], 0) == []
    assert top_k_largest([], 3) == []
    assert kth_largest([3, 2, 1, 5, 6, 4], 2) == 5
    assert kth_largest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4) == 4
    print("All tests passed.")
    print(top_k_largest([3, 2, 1, 5, 6, 4], 3))
