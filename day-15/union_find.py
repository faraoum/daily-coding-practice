"""Day 15: Union-Find (disjoint set union).

Union-Find keeps track of which elements belong to the same group.
``find`` returns a group's representative and ``union`` merges two groups.
Path compression plus union by size make both operations almost constant
time in practice.
"""


class UnionFind:
    """Disjoint sets over the integers ``0`` through ``n - 1``."""

    def __init__(self, n: int) -> None:
        if n < 0:
            raise ValueError("n must be non-negative")
        self.parent = list(range(n))
        self.size = [1] * n
        self.groups = n

    def _check(self, item: int) -> None:
        if not 0 <= item < len(self.parent):
            raise IndexError(f"item out of range: {item}")

    def find(self, item: int) -> int:
        """Return the representative of ``item``'s group.

        The walk to the root also compresses the path, so later lookups
        for the same items are shorter.
        """
        self._check(item)
        root = item
        while self.parent[root] != root:
            root = self.parent[root]
        while self.parent[item] != root:
            self.parent[item], item = root, self.parent[item]
        return root

    def union(self, left: int, right: int) -> bool:
        """Merge the groups containing ``left`` and ``right``.

        Returns ``True`` when two different groups were merged and
        ``False`` when they were already in the same group.
        """
        left_root = self.find(left)
        right_root = self.find(right)
        if left_root == right_root:
            return False

        # Attach the smaller tree below the larger one.
        if self.size[left_root] < self.size[right_root]:
            left_root, right_root = right_root, left_root
        self.parent[right_root] = left_root
        self.size[left_root] += self.size[right_root]
        self.groups -= 1
        return True

    def connected(self, left: int, right: int) -> bool:
        """Return whether ``left`` and ``right`` are in the same group."""
        return self.find(left) == self.find(right)


if __name__ == "__main__":
    sets = UnionFind(7)
    assert sets.groups == 7
    assert not sets.connected(0, 1)

    assert sets.union(0, 1)
    assert sets.union(1, 2)
    assert sets.union(3, 4)
    assert sets.connected(0, 2)
    assert not sets.connected(2, 3)
    assert sets.groups == 4

    # Repeating a union inside one group changes nothing.
    assert not sets.union(0, 2)
    assert sets.groups == 4

    assert sets.union(2, 4)
    assert sets.connected(0, 4)
    assert sets.groups == 3

    # A singleton stays separate until it is explicitly merged.
    assert not sets.connected(0, 6)
    assert sets.union(5, 6)
    assert sets.groups == 2

    print("groups:", sets.groups)
    print("0 connected to 4:", sets.connected(0, 4))
    print("all tests passed")
