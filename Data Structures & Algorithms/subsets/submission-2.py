class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []
        subsets = []
        def genSubsets(i,subset):

            if i >= len(nums):
                res.append(subset[:])
                return
            
            subset.append(nums[i])
            genSubsets(i+1,subset)
            subset.pop()
            genSubsets(i+1,subset)
            return
        genSubsets(0,subsets)
        return res