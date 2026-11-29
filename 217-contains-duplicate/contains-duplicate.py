class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        
        sett = set(nums)

        if len(sett) != len(nums):
            return True
        else:
            return False

