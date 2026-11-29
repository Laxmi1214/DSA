class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        
        hashmap = {}

        for i, num in enumerate(nums):

            seen = target - num

            if seen in hashmap:
                return hashmap[seen], i

            hashmap[num] = i
        return []
