class Solution:
    def letterCombinations(self, digits: str) -> List[str]:

        combs = []

        def get_limits(num):
            if num < 7:
                return ((num-2)*3,(num-1)*3)
            elif num == 7:
                return (15,19)
            elif num == 8:
                return (19,22)
            else:
                return (22,26)
        
        def gen_combs(i,digits,res):

            if i >= len(digits):
                combs.append("".join(res))
                return
            start,end = get_limits(int(digits[i]))
            for j in range(start,end):
                res.append(chr(j+97))
                gen_combs(i+1,digits,res)
                res.pop()
        if digits != "":
            gen_combs(0,digits,[])
            return combs
        else:
            return []