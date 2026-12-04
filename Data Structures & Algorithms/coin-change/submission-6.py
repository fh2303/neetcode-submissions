class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        # if amount == 0:
        #     return 0
        dp = [0]+[amount+1]*(amount+1)
        
        for i in range(1, amount+1):
            for j in range(len(coins)):
                if coins[j]<=i:
                    c = coins[j]
                    dp[i]=min(dp[i-c]+1, dp[i])

        if(dp[amount]>amount):
            return -1
        return dp[amount]
