class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        n = len(s)
        dp = [True] + [False]*(n+1)

        for i in range(n+1):
            for j in range(len(wordDict)):
                word=wordDict[j]
                if(len(word)<=i and (s[i-len(word):i]==word) and dp[i-len(word)]==True):
                    dp[i]=True
        
        return dp[n]