class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        arr = [x for x in range(1,n+1)]
        combs = []

        def genCombinations(i,res):
            if len(res) == k:
                combs.append(res[:])
                return
            if i >= len(arr):
                return
            print(i)
            res.append(arr[i])
            genCombinations(i+1,res)
            res.pop()
            genCombinations(i+1,res)
            return
        genCombinations(0,[])
        return combs




            