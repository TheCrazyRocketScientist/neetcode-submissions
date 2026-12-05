class Solution:
    def longestPalindrome(self, s: str) -> str:

        if not s:
            return ""

        self.longest = ""

        def expand(l,r):
            while l >= 0 and r < len(s) and s[l] == s[r]:
                if (r-l+1) > len(self.longest):
                    self.longest = s[l:r+1]
                r += 1
                l -= 1
            
        for i in range(len(s)):
            expand(i,i)
            expand(i,i+1)
        
        return self.longest

 