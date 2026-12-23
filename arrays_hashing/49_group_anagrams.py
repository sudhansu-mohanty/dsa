from typing import List
from collections import defaultdict


class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = defaultdict(list)
        for word in strs:
            count = {}
            for letter in word:
                count[letter] = count.get(letter, 0)+1
            count = tuple(sorted(count.items()))
            groups[count].append(word)
        return list(groups.values())
