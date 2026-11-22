class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        longest = 0
        start = 0
        end = 0
        
        if(n==1):
            return s

        for i in range(n):
            left = i-1
            right = i+1
            while((left >= 0 and right < n) and s[left]==s[right]):
                if(right-left+1 >= longest):
                    longest = right-left+1
                    start = left
                    end = right
                left-=1
                right+=1
            left = i
            right = i+1
            while((left >= 0 and right < n) and s[left]==s[right]):
                if(right-left+1 >= longest):
                    longest = right-left+1
                    start = left
                    end = right
                left-=1
                right+=1
        return s[start:end+1]