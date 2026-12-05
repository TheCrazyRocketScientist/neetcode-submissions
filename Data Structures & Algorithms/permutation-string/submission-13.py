
class Solution:

    def checkInclusion(self, s1: str, s2: str) -> bool:

        ls = list(s1)
        ls.sort()

        for i in range(len(s2) - len(s1) +1):
            j = i + len(s1)
            t = []
            print(s2[i:j])
            for c in range(i,j):
                if s2[c] not in s1:
                    break
                else:
                    t.append(s2[c])
            t.sort()
            if(ls == t):
                return True
        
        return False
                
