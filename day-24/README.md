# Day 24: Edit Distance

Compute the Levenshtein distance between two strings: the minimum
number of single-character insertions, deletions, or substitutions
needed to turn one into the other.

Approach: classic dynamic programming where `dp[i][j]` is the distance
between the first `i` characters of `a` and the first `j` characters of
`b`. Each cell takes the cheapest of delete, insert, and
match/substitute. Only the previous row is kept, so extra space is
O(min(len(a), len(b))) and time is O(len(a) * len(b)).

## Run

```bash
python3 day-24/edit_distance.py
```
