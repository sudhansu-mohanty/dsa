class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        counter = {}
        for x in nums:
            counter[x] = counter.get(x, 0)+1  # remember this pls
        sorted_counter = dict(
            sorted(counter.items(), key=lambda item: item[1], reverse=True))
        return list(sorted_counter.keys())[0:k]


print(Solution().topKFrequent([1, 1, 1, 2, 2, 3], 2))  # expected [1,2]
print(Solution().topKFrequent([1], 1))             # expected [1]
