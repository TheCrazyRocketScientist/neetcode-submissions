class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        subsets = [[]]
        def genSubsets(i,res):
            if i >= len(nums):
                return
            prev = None
            for j in range(i,len(nums)):
                if nums[j] != prev:
                    res.append(nums[j]) 
                    genSubsets(j+1,res)
                    subsets.append(res[:])
                    res.pop()
                prev = nums[j]
            return
        genSubsets(0,[])
        return subsets
