"""Day 7: 括号匹配 (valid parentheses).

Check whether a string of brackets is properly balanced, using a
stack: every opening bracket is pushed, every closing bracket must
match the top of the stack. Pure stack work: no imports needed.
"""

PAIRS = {")": "(", "]": "[", "}": "{"}


def is_valid(s):
    """Return True if every bracket in s opens and closes in the
    right order; other characters are ignored."""
    stack = []
    for ch in s:
        if ch in "([{":
            stack.append(ch)
        elif ch in PAIRS:
            if not stack or stack.pop() != PAIRS[ch]:
                return False
    return not stack


if __name__ == "__main__":
    assert is_valid("") is True  # empty string is balanced
    assert is_valid("()") is True
    assert is_valid("()[]{}") is True
    assert is_valid("{[()]}") is True  # nested, different types
    assert is_valid("(]") is False  # wrong closing type
    assert is_valid("([)]") is False  # crossed, not nested
    assert is_valid("(") is False  # unclosed
    assert is_valid(")") is False  # unopened
    assert is_valid("((()))") is True
    assert is_valid("a(b)c") is True  # other characters ignored
    assert is_valid("([") is False
    print("All tests passed.")
    for sample in ["()[]{}", "{[()]}", "([)]", "((()))"]:
        print("sample:", sample, "->", is_valid(sample))
