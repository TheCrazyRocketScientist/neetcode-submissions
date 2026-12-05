class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:

        candidates.sort()
        combs = []

        def genCombs(i,res,curr_sum):
            
            if curr_sum == target:
                combs.append(res[:])
                return

            if i >= len(candidates):
                return
            
            prev = None

            for j in range(i,len(candidates)):

                if candidates[j] != prev:

                    if curr_sum + candidates[j] > target:
                        break

                    curr_sum += candidates[j]
                    res.append(candidates[j])

                    genCombs(j+1,res,curr_sum)

                    res.pop()
                    curr_sum -= candidates[j]


                prev = candidates[j]

            return

        genCombs(0,[],0)
        return combs



            
        