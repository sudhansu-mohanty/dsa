# 347 - Top K Frequent Elements

**Date:** 2026-12-23
**Difficulty:** Medium
**Topic:** Arrays & Hashing

---

## Approach
1. Count frequencies using a dictionary
2. Sort the dictionary by frequency (descending)
3. Return the first `k` keys

---

## Final Solution

```python
class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        counter = {}
        for x in nums:
            counter[x] = counter.get(x, 0)+1
        sorted_counter = dict(
            sorted(counter.items(), key=lambda item: item[1], reverse=True))
        return list(sorted_counter.keys())[:k]
```

---

## Bugs Fixed During Session
- `dict_keys` does not support slicing — needed to wrap in `list()` first
- Slice was `[0:k-1]` (off by one) → corrected to `[:k]`

---

## Complexity
- Not discussed this session (deferred by user)
