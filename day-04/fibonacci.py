"""Day 4: 斐波那契数列（Fibonacci）

求第 n 个斐波那契数，定义：F(0) = 0，F(1) = 1，
F(n) = F(n-1) + F(n-2)（n >= 2）。
提供两种做法：
1. fib_iterative：迭代版，时间复杂度 O(n)，空间 O(1)。
2. fib_memoized：递归 + 记忆化，时间复杂度 O(n)，空间 O(n)。
"""


def fib_iterative(n):
    """迭代求第 n 个斐波那契数。"""
    if n < 0:
        raise ValueError("n must be non-negative")
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def fib_memoized(n, _memo=None):
    """递归 + 记忆化求第 n 个斐波那契数。"""
    if n < 0:
        raise ValueError("n must be non-negative")
    if _memo is None:
        _memo = {0: 0, 1: 1}
    if n not in _memo:
        _memo[n] = fib_memoized(n - 1, _memo) + fib_memoized(n - 2, _memo)
    return _memo[n]


def fib_sequence(n):
    """返回前 n 个斐波那契数（从 F(0) 开始）。"""
    if n < 0:
        raise ValueError("n must be non-negative")
    return [fib_iterative(i) for i in range(n)]


if __name__ == "__main__":
    # 两种做法结果一致
    for n in (0, 1, 2, 3, 5, 10, 20, 30):
        assert fib_iterative(n) == fib_memoized(n), n

    # 已知值
    assert fib_iterative(0) == 0
    assert fib_iterative(1) == 1
    assert fib_iterative(2) == 1
    assert fib_iterative(10) == 55
    assert fib_iterative(20) == 6765
    assert fib_iterative(30) == 832040
    assert fib_memoized(30) == 832040

    # 序列
    assert fib_sequence(8) == [0, 1, 1, 2, 3, 5, 8, 13]
    assert fib_sequence(0) == []

    # 负数应报错
    for fn in (fib_iterative, fib_memoized, fib_sequence):
        try:
            fn(-1)
        except ValueError:
            pass
        else:
            raise AssertionError(fn.__name__ + " should reject -1")

    print("fib_iterative(10) =", fib_iterative(10))
    print("fib_iterative(30) =", fib_iterative(30))
    print("fib_sequence(8) =", fib_sequence(8))
    print("All tests passed.")
