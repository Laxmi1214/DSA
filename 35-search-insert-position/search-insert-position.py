class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        
        if target > nums[-1]:
            return len(nums)
        
        low, high = 0, len(nums) - 1
        while low <= high:
            mid = low + (high - low) // 2
            if target == nums[mid]:
                return mid
            elif target > nums[mid]:
                low = mid + 1
            else:
                high = mid - 1
        return low