# Day 15: Union-Find（并查集）

## 做法

并查集维护若干互不相交的集合，适合回答“两个元素是否已经连通”以及
动态合并连通分量的问题。

- `find(item)`：沿父指针找到集合代表，并做路径压缩，让后续查找更短。
- `union(left, right)`：按集合大小合并两个集合；已经同组时返回 `False`。
- `connected(left, right)`：比较两个元素的代表是否相同。
- `groups`：当前集合数量。

路径压缩与按大小合并一起使用时，每次操作摊还接近常数时间。

## 运行

```bash
python3 day-15/union_find.py
```

脚本内含少量 `assert` 自测，全部通过时会打印集合数量、连通结果和
`all tests passed`。
