class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:

        memo = {}

        def gen_lic(i,prev):

            if i == len(nums):
                return 0
            
            if (i,prev) in memo:
                return memo[(i,prev)]
            
            res = gen_lic(i+1,prev)

            if prev == -1 or nums[i] > nums[prev]:
                res = max(res,1+gen_lic(i+1,i))
                
            memo[(i,prev)] = res
            return res
            
        return gen_lic(0,-1)

        