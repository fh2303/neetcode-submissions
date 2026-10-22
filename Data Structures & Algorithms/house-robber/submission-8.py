class Solution:
    def rob(self, nums: List[int]) -> int:
        rob1 = 0
        rob2 = 0

        for i in range(len(nums)):
            currMax = max(rob1, nums[i]+rob2)
            rob2 = rob1
            rob1 = currMax
        
        return rob1
        