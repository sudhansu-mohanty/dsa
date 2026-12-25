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


sol = Solution()
print(sol.productExceptSelf([1, 2, 3, 4]))   # expected: [24, 12, 8, 6]
print(sol.productExceptSelf([-1, 1, 0, -3, 3]))  # expected: [0, 0, 9, 0, 0]
