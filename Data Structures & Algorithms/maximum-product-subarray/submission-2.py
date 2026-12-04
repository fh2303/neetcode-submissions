class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        n = len(nums)
        big, small, maximum = nums[0], nums[0], nums[0]
        for i in range(1, n):
            new = nums[i]
            temp = big
            big = max(new, new*big, new*small)
            small = min(new, new*temp, new*small)
            if(big>maximum):
                maximum=big
        return maximum

