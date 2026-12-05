class Solution:
    def subsetXORSum(self, nums: List[int]) -> int:
        
        def getTotal(i,curr_sum):
            if i >= len(nums):
                return curr_sum
            return getTotal(i+1,nums[i]^curr_sum)+getTotal(i+1,curr_sum)
        return getTotal(0,0)
