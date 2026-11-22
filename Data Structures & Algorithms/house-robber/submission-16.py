class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 1:
            return nums[0]
        if n == 2:
            return max(nums[0], nums[1])

        first = nums[0]
        second = max(nums[0], nums[1])

        for i in range(n-2):
            maxCost = max(first + nums[i+2], second)
            first = second
            second = maxCost
        
        return max(first, second)