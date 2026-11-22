class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        longest = ""
        
        if(n==1):
            return s

        for i in range(n):
            left = i-1
            right = i+1
            while(left >= 0 and right < n):
                if(s[left]==s[right]):
                    if(len(s[left:right+1]) > len(longest)):
                        longest = s[left:right+1]
                    left-=1
                    right+=1
                else:
                    break
            left = i
            right = i+1
            while(left >= 0 and right < n):
                if(s[left]==s[right]):
                    if(len(s[left:right+1]) > len(longest)):
                        longest = s[left:right+1]
                    left-=1
                    right+=1
                else:
                    if(len(s[left]) > len(longest)):
                        longest=s[left]
                    break    
        return longest