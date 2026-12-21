"""Day 21: Topological sort (Kahn's algorithm).

Given a directed graph as an adjacency dict {node: [neighbours]},
return an ordering of the nodes such that every edge u -> v has
u before v. Return an empty list if the graph contains a cycle.
"""

from collections import deque


def topological_sort(graph):
    indegree = {node: 0 for node in graph}
    for node, neighbours in graph.items():
        for nxt in neighbours:
            if nxt not in indegree:
                indegree[nxt] = 0
            indegree[nxt] += 1

    queue = deque(node for node, deg in indegree.items() if deg == 0)
    order = []
    while queue:
        node = queue.popleft()
        order.append(node)
        for nxt in graph.get(node, []):
            indegree[nxt] -= 1
            if indegree[nxt] == 0:
                queue.append(nxt)

    return order if len(order) == len(indegree) else []


if __name__ == "__main__":
    # Course prerequisites: take a course only after its prerequisites.
    graph = {
        "math": ["physics", "cs"],
        "physics": ["engineering"],
        "cs": ["engineering"],
        "engineering": [],
        "english": [],
    }
    order = topological_sort(graph)
    pos = {node: i for i, node in enumerate(order)}
    assert len(order) == 5
    for u, neighbours in graph.items():
        for v in neighbours:
            assert pos[u] < pos[v]

    assert topological_sort({}) == []
    assert topological_sort({"a": []}) == ["a"]
    assert topological_sort({"a": ["b"], "b": ["a"]}) == []  # cycle
    assert topological_sort({"a": ["b"]}) == ["a", "b"]  # neighbour-only node

    print("topological_sort:", order)
    print("All tests passed.")
