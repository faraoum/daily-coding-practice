# Day 4：斐波那契数列（Fibonacci）

求第 n 个斐波那契数，定义：F(0) = 0，F(1) = 1，F(n) = F(n-1) + F(n-2)（n >= 2）。

## 做法

- `fib_iterative(n)`：迭代版，每次只保留前两个数，时间复杂度 O(n)，空间 O(1)。
- `fib_memoized(n)`：递归 + 记忆化，把算过的值存下来不再重复算，时间复杂度 O(n)，空间 O(n)。
- `fib_sequence(n)`：返回前 n 个斐波那契数（从 F(0) 开始）。

n 为负数时三种做法都抛 `ValueError`。

## 运行

```bash
python3 day-04/fibonacci.py
```

内置少量 `assert` 自测（两种做法结果一致、已知值 F(10)=55、F(30)=832040、前 8 项序列、负数报错），通过后打印结果。
