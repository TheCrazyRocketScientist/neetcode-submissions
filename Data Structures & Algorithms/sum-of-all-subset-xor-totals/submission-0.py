class Solution:
    def subsetXORSum(self, nums: List[int]) -> int:

        def genSubsets(i,curr_total):

            include_total = nums[i] ^ curr_total
            exclude_total = curr_total


            if i == len(nums)-1:
                return include_total+exclude_total

            return genSubsets(i+1,include_total)+genSubsets(i+1,exclude_total)

        return genSubsets(0,0)