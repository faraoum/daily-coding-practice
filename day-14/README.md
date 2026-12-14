# Day 14: Breadth-First Search (BFS)

## 做法

用队列（`collections.deque`）做图的广度优先搜索：从起点出发，先访问所有
相邻节点，再访问相邻节点的相邻节点，逐层向外扩展。用一个 `visited` 集合
记录已入队节点，避免重复访问。

- `bfs_order(graph, start)`：返回 BFS 首次访问各节点的顺序。
- `shortest_path(graph, start, goal)`：记录每个节点的前驱（parent），
  找到目标后沿前驱回溯，得到边数最少的一条路径；不可达时返回空列表。

时间复杂度 O(V + E)，空间复杂度 O(V)。

## 运行

```bash
python3 day-14/bfs_graph.py
```

脚本内含少量 `assert` 自测，全部通过时会打印访问顺序、最短路径和
`all tests passed`。
