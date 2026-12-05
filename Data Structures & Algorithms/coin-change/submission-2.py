class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:

        coins.sort(reverse=True)
        memo = {0:0}

        def genCombs(rem):

            if rem < 0:
                return float('inf')
            if rem == 0:
                return 0
            
            if rem in memo:
                return memo[rem]
            
            res = float('inf')
            for c in coins:
                res = min(res,1+genCombs(rem-c))

            memo[rem] = res

            return res
        
        ans = genCombs(amount)
        return ans if ans != float('inf') else -1