class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        combinations = []
        candidates.sort()

        def genSolutions(i,curr_sum,res):
                if curr_sum == target:
                    combinations.append(res[:])
                    return
                if i >= len(candidates) or curr_sum > target:
                    return
                if curr_sum + candidates[i] > target:
                    return
                res.append(candidates[i])
                genSolutions(i+1,curr_sum+candidates[i],res)
                res.pop()
                while i+1 != len(candidates) and candidates[i] == candidates[i+1]:
                    i += 1
                genSolutions(i+1,curr_sum,res)
        genSolutions(0,0,[])
        return combinations
        