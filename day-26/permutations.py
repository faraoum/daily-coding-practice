"""Day 26: All permutations via backtracking.

Generate every ordering of a list of distinct values by choosing one
unused element at a time, recursing, then undoing the choice.
"""


def permutations(items: list) -> list[list]:
    """Return all permutations of `items` (assumed distinct)."""
    result: list[list] = []
    used = [False] * len(items)
    path: list = []

    def backtrack() -> None:
        if len(path) == len(items):
            result.append(list(path))
            return
        for i, value in enumerate(items):
            if used[i]:
                continue
            used[i] = True
            path.append(value)
            backtrack()
            path.pop()
            used[i] = False

    backtrack()
    return result


if __name__ == "__main__":
    assert permutations([]) == [[]]
    assert permutations([1]) == [[1]]
    assert permutations([1, 2]) == [[1, 2], [2, 1]]
    perms = permutations([1, 2, 3])
    assert len(perms) == 6
    assert [3, 1, 2] in perms
    assert len({tuple(p) for p in perms}) == 6  # all distinct
    assert len(permutations([1, 2, 3, 4])) == 24
    print("permutations([1, 2, 3]) =", permutations([1, 2, 3]))
    print("all tests passed")
