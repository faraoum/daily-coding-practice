"""Day 8: 两数之和 (two sum).

Given a list of integers and a target, return the indices of the two
numbers that add up to the target. Each input has exactly one answer
and the same element may not be used twice.

One pass with a hash map: for each number, look up target - num in
the map of numbers seen so far; if found, the pair is done, otherwise
record the current number and its index.
"""


def two_sum(nums, target):
    """Return [i, j] such that nums[i] + nums[j] == target, i != j."""
    seen = {}
    for i, num in enumerate(nums):
        need = target - num
        if need in seen:
            return [seen[need], i]
        seen[num] = i
    raise ValueError("no two numbers add up to the target")


if __name__ == "__main__":
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]
    assert two_sum([3, 2, 4], 6) == [1, 2]
    assert two_sum([3, 3], 6) == [0, 1]
    assert two_sum([-1, -2, -3, -4, -5], -8) == [2, 4]  # negatives
    assert two_sum([0, 4, 3, 0], 0) == [0, 3]  # zero pair
    assert two_sum([1, 2, 3, 4, 5], 9) == [3, 4]  # answer at the end
    try:
        two_sum([1, 2, 3], 10)
    except ValueError:
        pass
    else:
        raise AssertionError("expected ValueError when no pair exists")
    print("All tests passed.")
    for nums, target in [([2, 7, 11, 15], 9), ([3, 2, 4], 6)]:
        print("nums:", nums, "target:", target, "->", two_sum(nums, target))
