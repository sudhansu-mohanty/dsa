# 242 - Valid Anagram

**Topic:** Arrays & Hashing
**Difficulty:** Easy
**Date:** 2026-12-20

---

## Problem
Given two strings `s` and `t`, return `true` if `t` is an anagram of `s`, and `false` otherwise.

---

## Session Log

**Q: What does it mean for two strings to be anagrams?**
> User: s and t are anagrams if they have the same letters, the same number of letters, and both words make valid sense.
> Correction: words don't need to make real sense — just same characters, same frequency.

**Q: What data structure to count character frequencies?**
> User: a dictionary — keep count of each letter for each word, then compare them at the end.

**Q: What's an early exit condition before building the dictionaries?**
> User: if the lengths are not the same, they can't be anagrams.

**First attempt:**
```python
for x in s:
    s_letters[x] += 1
```
> Got a KeyError — trying to increment a key that doesn't exist yet. Fix: use `.get(x, 0)` to default to 0 on first visit.

**Issue on t loop:**
> Used `+=` instead of `=` on line 11. `t_letters[y] += t_letters.get(y, 0)+1` double-counts. Fixed to `t_letters[y] = t_letters.get(y, 0)+1`.

**Final comparison:**
> Initially used `len(s_letters) == len(t_letters)` — wrong, only checks number of unique characters not their counts. "rat" vs "car" both have 3 unique chars so it returned True incorrectly.
> Fixed to `s_letters == t_letters` — Python compares dictionaries by keys and values directly.

**Complexity:**
- Time: O(n) — one pass through each string
- Space: O(1) — dictionaries are bounded by 26 characters max, constant regardless of input size

---

## Final Solution

```python
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_letters = {}
        t_letters = {}
        if len(s) != len(t):
            return False
        else:
            for x in s:
                s_letters[x] = s_letters.get(x, 0)+1
            for y in t:
                t_letters[y] = t_letters.get(y, 0)+1
        if s_letters == t_letters:
            return True
        else:
            return False
```
**Q: What does it mean for two strings to be anagrams?**
> User: s and t are anagrams if they have the same letters and the number of letters and both words make valid sense
> Correction: words don't need to make real sense — just same characters, same frequency.

**Q: What data structure to count character frequencies?**
> User: a dictionary — keep count of each letter for each word, then compare them at the end.

**Q: What's an early exit condition before even building the dictionaries?**
> User: if the lengths are not the same, they can't be anagrams.

