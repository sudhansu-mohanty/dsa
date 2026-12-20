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


sol = Solution()
print(sol.isAnagram("anagram", "nagaram"))  # True
print(sol.isAnagram("rat", "car"))          # False
