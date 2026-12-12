class Solution:
    def recursion(self, nums, ans, ds, freq):
        if len(ds) == len(nums):
            ans.append(ds.copy())
            return ans

        for i in range(len(nums)):
            if not freq[i]:
                freq[i] = True
                ds.append(nums[i])

                self.recursion(nums, ans, ds, freq)

                ds.pop()
                freq[i] = False

    def permute(self, nums: list[int]) -> list[list[int]]:
        ans = []
        ds = []
        freq = [False] * len(nums)

        self.recursion(nums, ans, ds, freq)
        return ans
