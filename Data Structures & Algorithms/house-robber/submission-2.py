class Solution:
    def rob(self, nums: List[int]) -> int:

        dp = [-1]*len(nums)
        
        def rob_house(house):

            if house >= len(nums):
                return 0
            
            if dp[house] != -1:
                return dp[house]
            
            dp[house] =  max(rob_house(house+1),nums[house]+rob_house(house+2))
            return dp[house]
        
        return rob_house(0)