class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        n = len(nums)
        arr = []

        for i, a in enumerate(nums):
            if i > 0 and a == nums[i - 1]:
                continue
            
            l = i+1
            r = n - 1
            
            while l < r:
                triple = a + nums[l] + nums[r]
                if triple > 0:
                    r -= 1
                elif triple < 0:
                    l += 1
                else:
                    arr.append([a, nums[l], nums[r]])
                    # [-2, -2, 0, 0, 2, 2] - update left (-2)
                    l += 1
                    while l < r and nums[l] == nums[l - 1]:
                        l += 1
                    
        return arr

