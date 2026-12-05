class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        combinations = []
        candidates.sort()

        def genSolutions(i,curr_sum,res):
            if i < len(candidates):
                if curr_sum == target:
                    combinations.append(res[:])
                    return
                elif curr_sum < target:
                    res.append(candidates[i])
                    genSolutions(i+1,curr_sum+candidates[i],res)
                    res.pop()
                    while i != len(candidates)-1 and candidates[i] == candidates[i+1]:
                        i += 1
                    genSolutions(i+1,curr_sum,res)
            else:
                return
        genSolutions(-1,0,[])
        return combinations
        