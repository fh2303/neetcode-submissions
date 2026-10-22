class Solution:
    def rob(self, nums: List[int]) -> int:
        rob1 = 0
        rob2 = 0
        rob3 = 0
        rob4 = 0

        if len(nums)==1:
            return nums[0]

        for i in range(len(nums)-1):
            firstMax = max(rob1, nums[i]+rob2)
            rob2 = rob1
            rob1 = firstMax
        firstMax = rob1
        
        for i in range(1, len(nums), 1):
            secondMax = max(rob3, nums[i]+rob4)
            rob4 = rob3
            rob3 = secondMax
        secondMax = rob3

        return max(firstMax, secondMax)




            