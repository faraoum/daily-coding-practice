"""Day 9: 反转链表 (reverse linked list).

Given the head of a singly linked list, reverse it and return the
new head. Iterative version walks the list once, flipping each
node's next pointer to the node before it; recursive version does
the same from the tail back. No imports needed.
"""


class ListNode:
    """A node in a singly linked list."""

    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def from_list(values):
    """Build a linked list from a Python list; empty list -> None."""
    head = None
    for val in reversed(values):
        head = ListNode(val, head)
    return head


def to_list(head):
    """Collect a linked list back into a Python list."""
    values = []
    while head is not None:
        values.append(head.val)
        head = head.next
    return values


def reverse_list(head):
    """Reverse the list iteratively; return the new head."""
    prev = None
    curr = head
    while curr is not None:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt
    return prev


def reverse_list_recursive(head):
    """Reverse the list recursively; return the new head."""
    if head is None or head.next is None:
        return head
    new_head = reverse_list_recursive(head.next)
    head.next.next = head
    head.next = None
    return new_head


if __name__ == "__main__":
    assert to_list(reverse_list(from_list([]))) == []
    assert to_list(reverse_list(from_list([1]))) == [1]  # single node
    assert to_list(reverse_list(from_list([1, 2]))) == [2, 1]
    assert to_list(reverse_list(from_list([1, 2, 3, 4, 5]))) == [5, 4, 3, 2, 1]
    assert to_list(reverse_list(from_list([1, 1, 2]))) == [2, 1, 1]  # duplicates
    assert to_list(reverse_list_recursive(from_list([]))) == []
    assert to_list(reverse_list_recursive(from_list([1]))) == [1]
    assert to_list(reverse_list_recursive(from_list([1, 2, 3]))) == [3, 2, 1]
    # reversing twice restores the original order
    assert to_list(reverse_list(reverse_list(from_list([1, 2, 3])))) == [1, 2, 3]
    print("All tests passed.")
    for sample in [[1, 2, 3, 4, 5], [1], []]:
        print("sample:", sample, "->", to_list(reverse_list(from_list(sample))))
