class Solution:
    def climbStairs(self, n: int) -> int:
        prev = 1
        curr = 1
        
        for i in range(n-1):
            nex = prev + curr
            prev = curr
            curr = nex
        
        return curr