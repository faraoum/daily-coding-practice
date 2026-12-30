"""Day 30: Trapping rain water (two pointers).

Given non-negative heights of bars, compute how much water can be
trapped between them after raining.

Idea: water above a bar is limited by the lower of the tallest bar
on its left and on its right. With two pointers moving inward, the
side with the smaller running maximum is already decided: its water
level cannot be raised by anything on the other side, so we can
settle that bar and advance that pointer. O(n) time, O(1) space.
"""


def trap(height: list[int]) -> int:
    left, right = 0, len(height) - 1
    left_max = right_max = 0
    water = 0
    while left < right:
        if height[left] < height[right]:
            left_max = max(left_max, height[left])
            water += left_max - height[left]
            left += 1
        else:
            right_max = max(right_max, height[right])
            water += right_max - height[right]
            right -= 1
    return water


if __name__ == "__main__":
    assert trap([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]) == 6
    assert trap([4, 2, 0, 3, 2, 5]) == 9
    assert trap([]) == 0
    assert trap([1]) == 0
    assert trap([3, 3, 3]) == 0
    assert trap([5, 0, 5]) == 5
    print("All tests passed.")
