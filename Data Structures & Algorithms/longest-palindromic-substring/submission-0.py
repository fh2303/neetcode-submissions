class Solution:
    def longestPalindrome(self, s: str) -> str:
        start = 0
        end = 0

        for i in range(len(s)):
            left, right = i,i
            while left >= 0 and right < len(s) and s[left] == s[right]:
                if(right-left+1 > end):
                    end = right-left+1
                    start = left
                left-=1
                right+=1

            left, right = i, i+1
            while left >= 0 and right < len(s) and s[left] == s[right]:
                if(right-left+1 > end):
                    start = left
                    end = right-left+1
                left-=1
                right+=1

        return s[start:start+end]
