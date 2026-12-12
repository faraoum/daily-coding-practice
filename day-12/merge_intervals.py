"""Day 12: merge intervals.

Given a list of intervals [start, end], merge all overlapping or
touching intervals and return the result sorted by start.

Approach: sort by start, then sweep once.
- Keep the merged list; its last interval is the one being extended.
- If the next interval starts after the last merged end, it begins a
  new merged interval.
- Otherwise it overlaps or touches, so extend the last end to the
  larger of the two ends.
Time O(n log n) for the sort, extra space O(n) for the result.
The input list is not modified.
"""


def merge_intervals(intervals: list[list[int]]) -> list[list[int]]:
    """Return the merged intervals, sorted by start."""
    merged: list[list[int]] = []
    for start, end in sorted(intervals, key=lambda iv: iv[0]):
        if merged and start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged


def _brute_force(intervals: list[list[int]]) -> list[list[int]]:
    """Reference implementation, used only by the self-test.

    Repeatedly merge any pair of overlapping or touching intervals
    until no pair merges, then sort by start. O(n^3), but obviously
    correct and independent of the sort-and-sweep approach.
    """
    result = [list(iv) for iv in intervals]
    changed = True
    while changed:
        changed = False
        for i in range(len(result)):
            for j in range(i + 1, len(result)):
                a, b = result[i], result[j]
                if a[0] <= b[1] and b[0] <= a[1]:  # overlap or touch
                    result[i] = [min(a[0], b[0]), max(a[1], b[1])]
                    del result[j]
                    changed = True
                    break
            if changed:
                break
    return sorted(result, key=lambda iv: iv[0])


if __name__ == "__main__":
    assert merge_intervals([[1, 3], [2, 6], [8, 10], [15, 18]]) == [[1, 6], [8, 10], [15, 18]]
    assert merge_intervals([[1, 4], [4, 5]]) == [[1, 5]]          # touching merges
    assert merge_intervals([]) == []
    assert merge_intervals([[5, 5]]) == [[5, 5]]
    assert merge_intervals([[1, 10], [2, 3], [4, 5]]) == [[1, 10]]  # nested
    assert merge_intervals([[8, 10], [1, 3], [2, 6]]) == [[1, 6], [8, 10]]  # unsorted
    assert merge_intervals([[1, 2], [3, 4], [5, 6]]) == [[1, 2], [3, 4], [5, 6]]
    assert merge_intervals([[1, 4], [0, 2], [3, 5]]) == [[0, 5]]

    original = [[2, 6], [1, 3]]
    merge_intervals(original)
    assert original == [[2, 6], [1, 3]]  # input untouched

    # Cross-check against the pairwise-merge reference on random input.
    import random

    random.seed(12)
    for _ in range(500):
        intervals = []
        for _ in range(random.randint(0, 8)):
            start = random.randint(0, 15)
            intervals.append([start, start + random.randint(0, 6)])
        assert merge_intervals(intervals) == _brute_force(intervals), intervals

    print("All self-tests passed.")
    print(merge_intervals([[1, 3], [2, 6], [8, 10], [15, 18]]))  # [[1, 6], [8, 10], [15, 18]]
    print(merge_intervals([[1, 4], [4, 5]]))                      # [[1, 5]]
