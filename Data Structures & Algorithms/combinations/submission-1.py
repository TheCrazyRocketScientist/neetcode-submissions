class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        combs = []

        def genCombinations(i,res):
            if len(res) == k:
                combs.append(res[:])
                return
            for j in range(i,n+1):
                res.append(j)
                genCombinations(j+1,res)
                res.pop()
            
        genCombinations(1,[])
        return combs