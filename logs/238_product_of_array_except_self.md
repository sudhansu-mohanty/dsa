# 238 - Product of Array Except Self

**Date:** 2026-12-25
**Difficulty:** Medium
**Topic:** Arrays & Hashing

---

## Problem
Given an integer array `nums`, return an array where each element is the product of all other elements. Must run in O(n) without division.

---

## Approach
Prefix + Suffix product arrays:
- `prefix[i]` = product of all elements to the left of i
- `suffix[i]` = product of all elements to the right of i
- `result[i] = prefix[i] * suffix[i]`

---

## Final Solution

```python
class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        prefix = [1] * len(nums)
        suffix = [1] * len(nums)
        result = []
        length = len(nums)
        for i in range(1, length):
            prefix[i] = prefix[i-1]*nums[i-1]
        for i in range(length-2, -1, -1):
            suffix[i] = suffix[i+1]*nums[i+1]
        for i in range(length):
            result.append(prefix[i]*suffix[i])
        return result
```

---

## Complexity
- **Time:** O(n)
- **Space:** O(n) — prefix and suffix arrays

---

## Key Insights
- Division approach is intuitive but disallowed
- prefix[0] = 1 and suffix[n-1] = 1 (identity — nothing to left/right)
- Suffix loop must use `range(length-2, -1, -1)` to include index 0
