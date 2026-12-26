# Day 26: Permutations (Backtracking)

Generate all permutations (orderings) of a list of distinct values.

Approach: backtracking. Keep a `path` of chosen elements and a `used`
flag per index. At each step, try every unused element: mark it used,
append it to the path, recurse, then undo both changes. When the path
is as long as the input, record a copy. There are n! permutations, so
time is O(n * n!) including the copying, and extra space is O(n)
besides the output.

## Run

```bash
python3 day-26/permutations.py
```
