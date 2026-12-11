"""Day 11: longest substring without repeating characters.

Given a string, find the length of the longest substring that contains
no repeating character, and return one such substring.

Approach: sliding window with a hash set.
- `right` scans the string once, `left` marks the window start.
- Keep the characters of s[left:right] in a set.
- When s[right] is already in the set, move `left` forward (dropping
  characters) until the duplicate is gone, then add s[right].
- Track the longest window seen. Time O(n), extra space O(min(n, alphabet)).
"""


def longest_substring(s: str) -> tuple[int, str]:
    """Return (length, substring) of the longest repeat-free substring."""
    seen: set[str] = set()
    left = 0
    best_start = 0
    best_len = 0
    for right, ch in enumerate(s):
        while ch in seen:
            seen.discard(s[left])
            left += 1
        seen.add(ch)
        if right - left + 1 > best_len:
            best_len = right - left + 1
            best_start = left
    return best_len, s[best_start:best_start + best_len]


def _brute_force(s: str) -> int:
    """O(n^2) reference implementation, used only by the self-test."""
    best = 0
    for i in range(len(s)):
        seen: set[str] = set()
        for j in range(i, len(s)):
            if s[j] in seen:
                break
            seen.add(s[j])
            best = max(best, j - i + 1)
    return best


if __name__ == "__main__":
    assert longest_substring("abcabcbb") == (3, "abc")
    assert longest_substring("bbbbb") == (1, "b")
    assert longest_substring("pwwkew") == (3, "wke")
    assert longest_substring("") == (0, "")
    assert longest_substring("abcdef") == (6, "abcdef")
    assert longest_substring("abba") == (2, "ab")
    assert longest_substring("dvdf") == (3, "vdf")
    assert longest_substring("aab") == (2, "ab")

    # Cross-check against brute force on random strings.
    import random
    import string

    random.seed(11)
    for _ in range(500):
        n = random.randint(0, 20)
        s = "".join(random.choice(string.ascii_lowercase[:5]) for _ in range(n))
        length, sub = longest_substring(s)
        assert length == _brute_force(s), (s, length, _brute_force(s))
        assert len(set(sub)) == len(sub) and sub in s

    print("All self-tests passed.")
    print(longest_substring("abcabcbb"))  # (3, 'abc')
    print(longest_substring("pwwkew"))    # (3, 'wke')
