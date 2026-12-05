class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        
        par_str = []

        def genParan(res,open_count,close_count):

            if len(res) >= 2*n and res[-1] == ")":
                par_str.append("".join(res[:]))
                return
            elif close_count > open_count:
                return

            if open_count < n:
                open_count += 1
                res.append("(")
                genParan(res,open_count,close_count)
                open_count -= 1
                res.pop()   

            if close_count < n:
                close_count += 1
                res.append(")")
                genParan(res,open_count,close_count)
                close_count -= 1
                res.pop()   

            return 

        genParan(["("],1,0)
        return par_str
        



