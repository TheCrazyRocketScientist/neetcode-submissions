class Solution:
    def climbStairs(self, n: int) -> int:
        dp = [0]*(n+1)

        def climb(steps):
            
            if steps > n:
                return 0

            if dp[steps]:
                return dp[steps]

            if steps == n:
                dp[n] = 1
                return dp[n]

            dp[steps] = climb(steps+1)+climb(steps+2)
            return dp[steps]
        
        return climb(0)
        