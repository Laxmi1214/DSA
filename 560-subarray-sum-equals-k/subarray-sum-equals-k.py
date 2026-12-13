class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        hashmap = {}
        hashmap[0] = 1
        count = 0
        preSum = 0
       
        for i in range(len(nums)):
            preSum += nums[i]
            remove = preSum - k
            count += hashmap.get(remove, 0)
            hashmap[preSum] = hashmap.get(preSum, 0) + 1
 
        return count