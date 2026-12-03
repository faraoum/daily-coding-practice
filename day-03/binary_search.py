"""Day 3: 二分查找（binary search）

在已排序列表中查找目标值，返回其下标；不存在时返回 -1。
提供两种做法：
1. binary_search：迭代版，时间复杂度 O(log n)，空间 O(1)。
2. binary_search_recursive：递归版，时间复杂度 O(log n)。
"""


def binary_search(arr, target):
    """迭代二分查找，返回目标下标，不存在返回 -1。"""
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        if arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


def binary_search_recursive(arr, target, left=0, right=None):
    """递归二分查找，返回目标下标，不存在返回 -1。"""
    if right is None:
        right = len(arr) - 1
    if left > right:
        return -1
    mid = (left + right) // 2
    if arr[mid] == target:
        return mid
    if arr[mid] < target:
        return binary_search_recursive(arr, target, mid + 1, right)
    return binary_search_recursive(arr, target, left, mid - 1)


if __name__ == "__main__":
    nums = [1, 3, 5, 7, 9, 11, 13, 15]

    # 迭代版自测
    assert binary_search(nums, 7) == 3
    assert binary_search(nums, 1) == 0
    assert binary_search(nums, 15) == 7
    assert binary_search(nums, 8) == -1
    assert binary_search(nums, 0) == -1
    assert binary_search([], 5) == -1
    assert binary_search([42], 42) == 0
    assert binary_search([42], 7) == -1

    # 递归版自测
    assert binary_search_recursive(nums, 7) == 3
    assert binary_search_recursive(nums, 1) == 0
    assert binary_search_recursive(nums, 15) == 7
    assert binary_search_recursive(nums, 8) == -1
    assert binary_search_recursive([], 5) == -1

    print("binary_search([1, 3, 5, 7, 9, 11, 13, 15], 7) =", binary_search(nums, 7))
    print("binary_search(nums, 8) =", binary_search(nums, 8))
    print("All tests passed.")
