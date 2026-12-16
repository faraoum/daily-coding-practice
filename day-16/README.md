# Day 16: Top K Largest (Min-Heap)

Find the k largest values in a list without sorting the whole list.

## Approach

- Keep a min-heap of size `k` holding the k largest values seen so far.
- The heap root is the smallest of them, i.e. the current k-th largest.
- A new value enters the heap only if it is larger than the root
  (`heapq.heapreplace` swaps it in one step).
- Time O(n log k), extra space O(k).

`kth_largest(nums, k)` reuses the same idea and returns the last
element of the top-k list.

## Run

```bash
python3 day-16/top_k_heap.py
```
