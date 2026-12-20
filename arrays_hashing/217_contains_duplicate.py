class Solution:
    def containsDuplicate(self, nums):
        seen = set()
        for x in nums:
            if x in seen:
                return True
            seen.add(x)
        return False


sol = Solution()
print(sol.containsDuplicate([1, 2, 3, 1]))                    # True
print(sol.containsDuplicate([1, 2, 3, 4]))                    # False
print(sol.containsDuplicate([1, 1, 1, 3, 3, 4, 3, 2, 4, 2]))  # True
