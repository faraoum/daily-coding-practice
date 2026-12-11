# Day 11：最长无重复字符子串（longest substring without repeating characters）

给定一个字符串，找出其中不含重复字符的最长子串，返回它的长度和这个子串。

## 做法

- `longest_substring(s)`：滑动窗口 + 哈希集合，一次遍历，时间 O(n)，额外空间 O(min(n, 字符集大小))。
  - `right` 从左向右扫，`left` 是窗口左端；集合里保存当前窗口 `s[left:right]` 的字符。
  - 遇到 `s[right]` 已在集合里，就把 `left` 右移、逐个踢出字符，直到重复消失，再把 `s[right]` 加进来。
  - 每次记录见过的最长窗口及其起点。

## 运行方法

```bash
python3 day-11/longest_substring.py
```

内置少量 `assert` 自测（全重复、空串、全不重复、重复在中间、经典用例），还用暴力法随机抽查了 500 组短串，都通过后打印示例结果。
