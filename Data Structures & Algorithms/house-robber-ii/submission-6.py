class Solution:
    def rob(self, nums: List[int]) -> int:

        if len(nums) <= 2:
            return max(nums)

        dp = [-1]*len(nums)

        def rob_houses(arr):

            dp[0] = arr[0]
            dp[1] = max(arr[0],arr[1])

            for i in range(2,len(arr)):
                dp[i] = max(dp[i-1],dp[i-2]+arr[i])

            return dp[len(arr)-1]

        return max(rob_houses(nums[:(len(nums))-1]),rob_houses(nums[1:]))
     
        
        