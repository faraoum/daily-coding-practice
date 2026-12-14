"""Day 14: Breadth-first search (BFS) on a graph.

BFS explores neighbours level by level using a queue, so the first time
it reaches a node is via a shortest path (in edges) from the start.
"""

from collections import deque


def bfs_order(graph: dict[str, list[str]], start: str) -> list[str]:
    """Return nodes in the order BFS first visits them from ``start``."""
    if start not in graph:
        return []
    visited = {start}
    order: list[str] = []
    queue: deque[str] = deque([start])
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbour in graph.get(node, []):
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(neighbour)
    return order


def shortest_path(graph: dict[str, list[str]], start: str, goal: str) -> list[str]:
    """Return a shortest path (fewest edges) from ``start`` to ``goal``.

    Returns an empty list when ``goal`` is unreachable.
    """
    if start == goal:
        return [start]
    parent: dict[str, str | None] = {start: None}
    queue: deque[str] = deque([start])
    while queue:
        node = queue.popleft()
        for neighbour in graph.get(node, []):
            if neighbour in parent:
                continue
            parent[neighbour] = node
            if neighbour == goal:
                path = [goal]
                while parent[path[-1]] is not None:
                    path.append(parent[path[-1]])  # type: ignore[arg-type]
                return list(reversed(path))
            queue.append(neighbour)
    return []


if __name__ == "__main__":
    graph = {
        "A": ["B", "C"],
        "B": ["A", "D", "E"],
        "C": ["A", "F"],
        "D": ["B"],
        "E": ["B", "F"],
        "F": ["C", "E"],
        "G": [],  # isolated node
    }

    assert bfs_order(graph, "A") == ["A", "B", "C", "D", "E", "F"]
    assert bfs_order(graph, "G") == ["G"]
    assert bfs_order(graph, "Z") == []

    assert shortest_path(graph, "A", "F") == ["A", "C", "F"]
    assert shortest_path(graph, "A", "A") == ["A"]
    assert shortest_path(graph, "A", "G") == []

    print("bfs_order A:", bfs_order(graph, "A"))
    print("shortest A->F:", shortest_path(graph, "A", "F"))
    print("all tests passed")
