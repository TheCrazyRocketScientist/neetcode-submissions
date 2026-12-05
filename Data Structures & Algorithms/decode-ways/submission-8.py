class Solution:
    def numDecodings(self, s: str) -> int:

        dp = [-1]*len(s)
        
        def genCombs(i):

            if i == len(s):
                return 1
            if s[i] == '0':
                return 0

            if dp[i] != -1:
                return dp[i]

            res = genCombs(i+1)

            if i+1 < len(s):
                if int(s[i:i+2]) <= 26:
                    res += genCombs(i+2)
            
            dp[i] = res
            return dp[i]
        
        return genCombs(0)