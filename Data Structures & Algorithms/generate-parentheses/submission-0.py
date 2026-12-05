class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        
        par_str = []
        counts = defaultdict(int)

        def genParan(res):

            if counts["("] >= n and counts[")"] >= n and res[-1] == ")":
                par_str.append("".join(res[:]))
                return
            elif counts[")"] > counts["("]:
                return

            for paran in ["(",")"]:

                if counts[paran] < n:
                    counts[paran] += 1
                    res.append(paran)
                    genParan(res)
                    counts[paran] -= 1
                    res.pop()            
            return 

        counts["("] = 1
        genParan(["("])
        return par_str
        



