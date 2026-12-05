class Solution:
    def makesquare(self, matchsticks: List[int]) -> bool:

        m_sum = 0

        for m in matchsticks:
            m_sum += m

        side = m_sum/4

        if m_sum%4 != 0:
            return False
        elif max(matchsticks) > (side):
            return False

        matchsticks.sort(reverse = True)

        def genCombs(res,index,side):

            if index == len(matchsticks):
                return True
            
            for i in range(4):
                if res[i] == side:
                    continue
                
                curr_sum = res[i]+matchsticks[index]
                if curr_sum > side:
                    continue
                else:
                    res[i] += matchsticks[index]
                
                if genCombs(res,index+1,side):
                    return True
                else:
                    res[i] -= matchsticks[index]

            return False
        
        res = [0]*4
        return genCombs(res,0,side)
            

            
            
