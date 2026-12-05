class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:

        combinations = []
        nums.sort()

        def genSolutions(i,res,curr_sum):
            if i < len(nums):
                if curr_sum == target:
                    return combinations.append(res[:])
                elif curr_sum < target:
                    if curr_sum + nums[i] > target:
                        return
                    res.append(nums[i])
                    genSolutions(i,res,curr_sum + nums[i])
                    res.pop()
                    genSolutions(i+1,res,curr_sum)
                else:
                    return
            else:
                return
        genSolutions(0,[],0)
        return combinations