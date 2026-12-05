class Solution:
    def rob(self, nums: List[int]) -> int:

        if len(nums) <= 2:
            return max(nums)

        houses_1 = nums[:(len(nums))-1]
        houses_2 = nums[1:]

        print(houses_1)
        print(houses_2)

        dp = [-1]*len(houses_1)
        
        def rob_house(house,arr):
            if house >= len(arr):
                return 0
            
            if dp[house] != -1:
                return dp[house]

            dp[house] = max(rob_house(house+1,arr),arr[house]+rob_house(house+2,arr))
            return dp[house]
        
        res1 = rob_house(0,houses_1)
        dp = [-1]*len(houses_2)
        res2 = rob_house(0,houses_2)

        return max(res1,res2)
     
        
        