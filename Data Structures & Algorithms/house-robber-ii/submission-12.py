class Solution:
    def rob(self, nums: List[int]) -> int:
        # if len(nums)==1:
        #     return nums[0]

        first = 0
        second = 0
        maxCost = 0
        maxCost2 = 0

        for i in range(len(nums)-1):
            maxCost = max(first, second + nums[i])
            second = first
            first = maxCost

        first = 0
        second = 0
        for i in range(1, len(nums)):
            maxCost2 = max(first, second + nums[i])
            second = first
            first = maxCost2

        return max(nums[0], maxCost, maxCost2)