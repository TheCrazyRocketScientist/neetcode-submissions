class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []
        def genSubsets(i,subset):

            if i >= len(nums):
                res.append(subset)
                return
            
            include = subset + [nums[i]]
            genSubsets(i+1,subset)
            genSubsets(i+1,include)
            return
        subset = []
        genSubsets(0,subset)
        return res