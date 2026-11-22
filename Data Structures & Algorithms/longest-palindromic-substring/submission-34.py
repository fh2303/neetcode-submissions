class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        start = 0
        end = 0

        for i in range(n):
            left, right = i, i
            while((left >= 0 and right < n) and s[left]==s[right]):
                if(right-left+1 >= end):
                    start = left
                    end = right-left+1
                left-=1
                right+=1

            left, right = i, i+1
            while((left >= 0 and right < n) and s[left]==s[right]):
                if(right-left+1 >= end):
                    start = left
                    end = right-left+1
                left-=1
                right+=1
        return s[start:start+end]