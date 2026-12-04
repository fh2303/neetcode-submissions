class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        maximum = nums[0]
        dp = [nums[0]]+[0]*len(nums)
        for i in range(1, len(nums)):
            dp[i] = max(nums[i]+dp[i-1], nums[i])
            maximum = max(dp[i], maximum)
        return maximum