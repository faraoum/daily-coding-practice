# Day 3：二分查找（Binary Search）

在已排序列表中查找目标值，返回其下标；不存在时返回 -1。

## 做法

- `binary_search(arr, target)`：迭代版，每次取中点比较，舍弃一半区间，时间复杂度 O(log n)，空间 O(1)。
- `binary_search_recursive(arr, target)`：递归版，同样是 O(log n)，写法更直观。

前提：输入列表必须已按升序排序，否则结果不正确。

## 运行

```bash
python3 day-03/binary_search.py
```

内置少量 `assert` 自测（命中首尾、未命中、空列表、单元素），通过后打印结果。
