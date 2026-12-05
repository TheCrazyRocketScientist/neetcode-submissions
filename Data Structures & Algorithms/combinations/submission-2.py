class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        combs = []

        def genCombinations(i,res):
            if len(res) == k:
                combs.append(res[:])
                return
            
            need = k-len(res)
            upper_bound = n-need+1

            for j in range(i,upper_bound+1):
                res.append(j)
                genCombinations(j+1,res)
                res.pop()
            
        genCombinations(1,[])
        return combs