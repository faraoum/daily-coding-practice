"""Day 29: Number of Islands (grid DFS).

Given a grid of '1' (land) and '0' (water), count the islands.
An island is formed by connecting adjacent lands horizontally or
vertically. Diagonal connections do not count.
"""


def num_islands(grid: list[list[str]]) -> int:
    if not grid or not grid[0]:
        return 0

    rows, cols = len(grid), len(grid[0])
    visited: set[tuple[int, int]] = set()
    count = 0

    def dfs(r: int, c: int) -> None:
        stack = [(r, c)]
        visited.add((r, c))
        while stack:
            cr, cc = stack.pop()
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = cr + dr, cc + dc
                if (
                    0 <= nr < rows
                    and 0 <= nc < cols
                    and grid[nr][nc] == "1"
                    and (nr, nc) not in visited
                ):
                    visited.add((nr, nc))
                    stack.append((nr, nc))

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "1" and (r, c) not in visited:
                count += 1
                dfs(r, c)
    return count


if __name__ == "__main__":
    assert num_islands([]) == 0
    assert num_islands([["0", "0"], ["0", "0"]]) == 0
    assert num_islands([["1"]]) == 1
    assert num_islands(
        [
            ["1", "1", "0", "0", "0"],
            ["1", "1", "0", "0", "0"],
            ["0", "0", "1", "0", "0"],
            ["0", "0", "0", "1", "1"],
        ]
    ) == 3
    # Diagonal lands are separate islands.
    assert num_islands([["1", "0"], ["0", "1"]]) == 2
    print("Day 29 number_of_islands: all tests passed")
