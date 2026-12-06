"""Day 6: 字典统计 (frequency counting).

Count how often each character appears in a string, and find the
most common ones. Pure dict work: no imports needed.
"""


def count_chars(text):
    """Return a dict mapping each character to its count."""
    counts = {}
    for ch in text:
        counts[ch] = counts.get(ch, 0) + 1
    return counts


def most_common(text, n=3):
    """Return the n most common characters as (char, count) pairs,
    most frequent first; ties broken by first appearance."""
    counts = count_chars(text)
    first_seen = {}
    for i, ch in enumerate(text):
        if ch not in first_seen:
            first_seen[ch] = i
    return sorted(counts.items(), key=lambda kv: (-kv[1], first_seen[kv[0]]))[:n]


if __name__ == "__main__":
    assert count_chars("") == {}
    assert count_chars("aaa") == {"a": 3}
    assert count_chars("abca") == {"a": 2, "b": 1, "c": 1}
    assert count_chars("aA") == {"a": 1, "A": 1}  # case-sensitive
    assert most_common("banana") == [("a", 3), ("n", 2), ("b", 1)]
    assert most_common("banana", 1) == [("a", 3)]
    assert most_common("") == []
    # the original string is not modified
    s = "hello"
    count_chars(s)
    assert s == "hello"
    print("All tests passed.")
    sample = "mississippi"
    print("sample:", sample)
    print("count_chars:", count_chars(sample))
    print("most_common:", most_common(sample))
