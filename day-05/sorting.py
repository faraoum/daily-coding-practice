"""Day 5: 排序（sorting）

实现两种排序做法，都返回新的已排序列表，不修改原列表：
1. bubble_sort：冒泡排序，时间复杂度 O(n^2)，已排好时可提前结束。
2. merge_sort：归并排序，时间复杂度 O(n log n)。
"""


def bubble_sort(values):
    """冒泡排序：反复比较相邻元素，把大的往后换。"""
    result = list(values)
    n = len(result)
    for end in range(n - 1, 0, -1):
        swapped = False
        for i in range(end):
            if result[i] > result[i + 1]:
                result[i], result[i + 1] = result[i + 1], result[i]
                swapped = True
        if not swapped:
            break
    return result


def merge_sort(values):
    """归并排序：分半、分别排好、再合并。"""
    if len(values) <= 1:
        return list(values)
    mid = len(values) // 2
    left = merge_sort(values[:mid])
    right = merge_sort(values[mid:])
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


def main():
    sample = [5, 2, 9, 1, 7, 3]
    print("original:", sample)
    print("bubble_sort:", bubble_sort(sample))
    print("merge_sort:", merge_sort(sample))


if __name__ == "__main__":
    # 两种做法结果一致，且等于内置排序
    cases = [
        [],
        [1],
        [3, 1, 2],
        [5, 5, 5],
        [9, 8, 7, 6, 5],
        [1, 2, 3, 4, 5],
        [-3, 0, -1, 5, 2],
        [5, 2, 9, 1, 7, 3],
        [10, -1, 3, 3, 0, 8, -5],
    ]
    for case in cases:
        assert bubble_sort(case) == sorted(case), case
        assert merge_sort(case) == sorted(case), case
        assert bubble_sort(case) == merge_sort(case), case

    # 不修改原列表
    original = [3, 1, 2]
    bubble_sort(original)
    merge_sort(original)
    assert original == [3, 1, 2]

    print("All tests passed.")
    main()
