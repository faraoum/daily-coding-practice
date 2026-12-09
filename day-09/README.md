# Day 9：反转链表（reverse linked list）

给定单链表的头节点，反转链表并返回新的头节点。

## 做法

- `ListNode`：单链表节点，`val` + `next`。
- `from_list` / `to_list`：列表与链表互转的辅助函数，方便测试。
- `reverse_list(head)`：迭代版，一次遍历，逐个把 `next` 指向上一个节点，时间 O(n)，额外空间 O(1)。
- `reverse_list_recursive(head)`：递归版，从尾部往回翻转指针。

## 运行方法

```bash
python3 day-09/reverse_linked_list.py
```

内置少量 `assert` 自测（空链表、单节点、两个节点、多个节点、重复值、递归版、反转两次还原），通过后打印示例结果。
