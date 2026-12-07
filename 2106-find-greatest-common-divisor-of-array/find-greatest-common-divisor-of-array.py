class Solution:
    def findGCD(self, nums: list[int]) -> int:
        
        def gcd(a, b):
            while b != 0:
                a, b = b, a % b
            return a

        nums.sort()
        min_val = nums[0]
        max_val = nums[-1]
        
        return gcd(min_val, max_val)

