class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:

        dp = [0]*len(cost)
        
        def climb(step):

            if step >= len(cost):
                return 0

            if dp[step]:
                return dp[step]

            step_1 = climb(step+1)
            step_2 = climb(step+2)

            dp[step] = cost[step]+min(step_1,step_2)
            return dp[step]

        return min(climb(0),climb(1))
            
            
            
