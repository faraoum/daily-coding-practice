"""Day 24: Edit distance (Levenshtein distance).

Minimum number of single-character insertions, deletions, or
substitutions needed to turn one string into another, solved with
dynamic programming using a single rolling row.
"""


def edit_distance(a: str, b: str) -> int:
    """Return the Levenshtein distance between strings a and b."""
    # Keep b the shorter string so the rolling row stays small.
    if len(b) > len(a):
        a, b = b, a
    # prev[j] = distance between a[:i] and b[:j] for the previous i.
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, start=1):
        cur = [i]
        for j, cb in enumerate(b, start=1):
            cost = 0 if ca == cb else 1
            cur.append(min(
                prev[j] + 1,        # delete ca
                cur[j - 1] + 1,     # insert cb
                prev[j - 1] + cost,  # match or substitute
            ))
        prev = cur
    return prev[-1]


if __name__ == "__main__":
    assert edit_distance("", "") == 0
    assert edit_distance("abc", "abc") == 0
    assert edit_distance("", "abc") == 3
    assert edit_distance("abc", "") == 3
    assert edit_distance("kitten", "sitting") == 3
    assert edit_distance("flaw", "lawn") == 2
    assert edit_distance("intention", "execution") == 5
    assert edit_distance("horse", "ros") == 3
    print("edit_distance('kitten', 'sitting') =", edit_distance("kitten", "sitting"))
    print("all tests passed")
