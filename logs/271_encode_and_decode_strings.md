# 271 - Encode and Decode Strings

**Date:** 2026-12-24
**Difficulty:** Medium
**Topic:** Arrays & Hashing
**Pattern:** Two Pointers

---

## Problem
Design an algorithm to encode a list of strings into a single string, and decode it back to the original list. The encoded string must be transmittable and decodable regardless of special characters inside the strings.

---

## Key Insight
Using a simple delimiter like `,` or `|` fails because those characters may appear inside the strings. Instead, prefix each word with its length and a delimiter: `{length}*{word}`. The decoder uses the length to slice exactly the right number of characters, so the delimiter inside a word is never confused with the structural delimiter.

---

## Approach
**Encode:** For each word, prepend `str(len(word)) + "*"` then the word itself. Accumulate into a result string.

**Decode:** Use two pointers `i` and `j`. `i` marks the start of the current length prefix. `j` scans forward until it hits `*`. Extract the length from `s[i:j]`, slice `length` characters after `*`, append to result list, advance `i` to the next prefix.

---

## Final Solution

```python
class Solution:

    def encode(self, strs: list[str]) -> str:
        final_string = ""
        for word in strs:
            length = len(word)
            # Delimiter = *
            final_string += str(length)+"*"+word
        return final_string

    def decode(self, s: str) -> list[str]:
        final_list = []
        i = 0
        while i < len(s):
            j = i
            while s[j] != "*":
                j += 1
            length = int(s[i:j])
            word = s[j+1: j+1+length]
            final_list.append(word)
            i = j+1+length
        return final_list
```

---

## Complexity
- **Time:** O(n) — each character visited once
- **Space:** O(n) — output list

---

## Session Notes
- User initially tried removing special characters — correctly identified this loses information
- Tried storing only the first word's length — guided to store length per word
- Decode idea was "char before `*`" — edge case caught: multi-digit lengths break this
- Switched to two-pointer approach: `i` anchors, `j` scans ahead
- Pattern identified: Two Pointers
