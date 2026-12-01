# Day 1: palindrome check

## 做法

判断一个字符串是否为回文，忽略大小写和非字母数字字符：

1. 转小写。
2. 用正则去掉所有非字母数字字符。
3. 把清理后的字符串和它的反转比较，相等就是回文。

核心函数是 `palindrome_check.py` 里的 `is_palindrome(text)`。

## 运行方法

```bash
python3 day-01/palindrome_check.py
```

运行后会先执行少量 `assert` 自测，通过后打印几个示例的判断结果。

## 自测覆盖

- `racecar`、`RaceCar` 为回文
- `A man, a plan, a canal: Panama` 为回文
- `hello`、`12345`、`ab` 不是回文
- 空串和单字符为回文
- `12321` 为回文
