class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        if(len(cost)==2):
            return min(cost[0], cost[1])

        n = len(cost)
        first = cost[n-1]
        second = cost[n-2]

        for i in range(n-3, -1, -1):
            minCost = cost[i] + min(first, second)
            first = second
            second = minCost

        return min(first, second)