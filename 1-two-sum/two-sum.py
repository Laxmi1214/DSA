class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:

        hashmap = {}

        for i in range(len(nums)):
            seen = target - nums[i]
            if seen in hashmap:
                return hashmap[seen], i
            hashmap[nums[i]] = i
        return []